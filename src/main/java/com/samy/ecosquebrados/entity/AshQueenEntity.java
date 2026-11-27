package com.samy.ecosquebrados.entity;

import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.BossEvent;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.MobSpawnType;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.BaseFireBlock;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;

/** JEFE 2 - La Reina Ceniza: se teletransporta, lanza ceniza ardiente e invoca a sus caballeros. */
public class AshQueenEntity extends BossBase {
    private int boltCooldown = 40;
    private int teleportCooldown = 120;
    private int summonCooldown = 200;
    private int ringCooldown = 300;

    public AshQueenEntity(EntityType<? extends Monster> type, Level level) {
        super(type, level, BossEvent.BossBarColor.RED);
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 420.0).add(Attributes.ATTACK_DAMAGE, 12.0)
                .add(Attributes.MOVEMENT_SPEED, 0.28).add(Attributes.ARMOR, 10.0).add(Attributes.FOLLOW_RANGE, 48.0)
                .add(Attributes.KNOCKBACK_RESISTANCE, 0.9);
    }

    @Override
    protected String[] extraActions() {
        return new String[]{"cast", "summon", "teleport"};
    }

    @Override
    protected float[] phaseThresholds() {
        return new float[]{0.5f};
    }

    @Override
    protected String bossKey() {
        return "queen";
    }

    @Override
    public boolean fireImmune() {
        return true;
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(0, new FloatGoal(this));
        this.goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.0, true));
        this.goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 24.0f));
        this.targetSelector.addGoal(1, new HurtByTargetGoal(this));
        this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, false));
    }

    @Override
    public void setTarget(LivingEntity target) {
        if (getTarget() == null && target != null && !level().isClientSide) say("aggro");
        super.setTarget(target);
    }

    @Override
    protected void onPhaseChange(int newPhase) {
        say("phase2");
        playSound(SoundEvents.BLAZE_AMBIENT, 2.0f, 0.5f);
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        ServerLevel level = (ServerLevel) level();
        LivingEntity target = getTarget();
        boolean enraged = phase >= 2;
        if (boltCooldown > 0) boltCooldown--;
        if (teleportCooldown > 0) teleportCooldown--;
        if (summonCooldown > 0) summonCooldown--;
        if (ringCooldown > 0) ringCooldown--;
        if (tickCount % 4 == 0) level.sendParticles(ParticleTypes.WHITE_ASH, getX(), getY() + 1.5, getZ(), 6, 0.6, 1.0, 0.6, 0.01);
        if (target == null) return;

        if (boltCooldown == 0 && hasLineOfSight(target)) {
            int n = enraged ? 5 : 3;
            for (int i = 0; i < n; i++) {
                MagicBoltEntity bolt = new MagicBoltEntity(ModEntities.ASH_BOLT.get(), this, level, 8.0f);
                bolt.setPos(getX(), getEyeY(), getZ());
                Vec3 d = target.getEyePosition().subtract(bolt.position());
                double angle = Math.toRadians((i - (n - 1) / 2.0) * 10);
                double cos = Math.cos(angle), sin = Math.sin(angle);
                bolt.shoot(d.x * cos - d.z * sin, d.y, d.x * sin + d.z * cos, 1.2f, 0.5f);
                level.addFreshEntity(bolt);
            }
            playAction("cast");
            playSound(SoundEvents.BLAZE_SHOOT, 1.5f, 0.7f);
            boltCooldown = enraged ? 35 : 55;
        }
        if (teleportCooldown == 0) {
            for (int tries = 0; tries < 10; tries++) {
                double a = random.nextDouble() * Math.PI * 2;
                double r = 5 + random.nextDouble() * 4;
                BlockPos bp = BlockPos.containing(target.getX() + Math.cos(a) * r, target.getY() + 2, target.getZ() + Math.sin(a) * r);
                while (bp.getY() > level.getMinBuildHeight() && level.getBlockState(bp.below()).isAir()) bp = bp.below();
                if (level.getBlockState(bp).isAir() && level.getBlockState(bp.above()).isAir() && !level.getBlockState(bp.below()).isAir()) {
                    level.sendParticles(ParticleTypes.LARGE_SMOKE, getX(), getY() + 1, getZ(), 30, 0.5, 1.0, 0.5, 0.05);
                    teleportTo(bp.getX() + 0.5, bp.getY(), bp.getZ() + 0.5);
                    level.sendParticles(ParticleTypes.FLAME, getX(), getY() + 1, getZ(), 30, 0.5, 1.0, 0.5, 0.05);
                    playSound(SoundEvents.ENDERMAN_TELEPORT, 1.2f, 0.6f);
                    playAction("teleport");
                    break;
                }
            }
            teleportCooldown = enraged ? 90 : 140;
        }
        if (summonCooldown == 0) {
            int near = level.getEntitiesOfClass(HollowKnightEntity.class, getBoundingBox().inflate(20)).size();
            if (near < (enraged ? 5 : 3)) {
                for (int i = 0; i < 2; i++) {
                    HollowKnightEntity k = ModEntities.HOLLOW_KNIGHT.get().create(level);
                    if (k != null) {
                        k.moveTo(getX() + random.nextInt(7) - 3, getY(), getZ() + random.nextInt(7) - 3, 0, 0);
                        k.finalizeSpawn(level, level.getCurrentDifficultyAt(blockPosition()), MobSpawnType.MOB_SUMMONED, null);
                        k.setTarget(target);
                        level.addFreshEntity(k);
                        level.sendParticles(ParticleTypes.WHITE_ASH, k.getX(), k.getY() + 1, k.getZ(), 40, 0.4, 1.0, 0.4, 0.05);
                    }
                }
                say("summon");
                playAction("summon");
            }
            summonCooldown = enraged ? 260 : 360;
        }
        if (enraged && ringCooldown == 0) {
            for (int i = 0; i < 16; i++) {
                double a = i * Math.PI / 8;
                BlockPos bp = BlockPos.containing(getX() + Math.cos(a) * 4, getY(), getZ() + Math.sin(a) * 4);
                if (level.getBlockState(bp).isAir() && BaseFireBlock.canBePlacedAt(level, bp, net.minecraft.core.Direction.UP)) {
                    level.setBlockAndUpdate(bp, Blocks.FIRE.defaultBlockState());
                }
            }
            playSound(SoundEvents.FIRECHARGE_USE, 1.5f, 0.6f);
            ringCooldown = 300;
        }
    }

    @Override
    protected SoundEvent getAmbientSound() {
        return SoundEvents.BLAZE_AMBIENT;
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource source) {
        return SoundEvents.WITCH_HURT;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return SoundEvents.WITHER_DEATH;
    }
}
