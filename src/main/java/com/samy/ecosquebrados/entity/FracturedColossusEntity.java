package com.samy.ecosquebrados.entity;

import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.core.particles.BlockParticleOption;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.BossEvent;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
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
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.phys.Vec3;

/** JEFE 1 - El Coloso Fracturado: golem gigante de cristal. Golpe sismico, rafaga de fragmentos y fase de furia. */
public class FracturedColossusEntity extends BossBase {
    private int slamCooldown = 100;
    private int volleyCooldown = 140;
    private int slamWindup = -1;

    public FracturedColossusEntity(EntityType<? extends Monster> type, Level level) {
        super(type, level, BossEvent.BossBarColor.PURPLE);
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 320.0).add(Attributes.ATTACK_DAMAGE, 14.0)
                .add(Attributes.MOVEMENT_SPEED, 0.22).add(Attributes.ARMOR, 14.0).add(Attributes.ARMOR_TOUGHNESS, 4.0)
                .add(Attributes.FOLLOW_RANGE, 48.0).add(Attributes.KNOCKBACK_RESISTANCE, 1.0).add(Attributes.ATTACK_KNOCKBACK, 2.0)
                .add(Attributes.STEP_HEIGHT, 1.5);
    }

    @Override
    protected String[] extraActions() {
        return new String[]{"slam", "volley", "roar"};
    }

    @Override
    protected float[] phaseThresholds() {
        return new float[]{0.5f};
    }

    @Override
    protected String bossKey() {
        return "colossus";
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
    protected void onPhaseChange(int newPhase) {
        say("phase2");
        playAction("roar");
        playSound(SoundEvents.RAVAGER_ROAR, 2.0f, 0.5f);
        addEffect(new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 200, 1));
        addEffect(new MobEffectInstance(MobEffects.MOVEMENT_SPEED, Integer.MAX_VALUE, 0, false, false));
        ServerLevel level = (ServerLevel) level();
        for (int i = 0; i < 3; i++) {
            CrystalStalkerEntity s = ModEntities.CRYSTAL_STALKER.get().create(level);
            if (s != null) {
                s.moveTo(getX() + random.nextInt(7) - 3, getY(), getZ() + random.nextInt(7) - 3, 0, 0);
                s.finalizeSpawn(level, level.getCurrentDifficultyAt(blockPosition()), MobSpawnType.MOB_SUMMONED, null);
                level.addFreshEntity(s);
            }
        }
    }

    @Override
    public void setTarget(LivingEntity target) {
        if (getTarget() == null && target != null && !level().isClientSide) say("aggro");
        super.setTarget(target);
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        ServerLevel level = (ServerLevel) level();
        LivingEntity target = getTarget();
        float speedMul = phase >= 2 ? 0.6f : 1.0f;
        if (slamCooldown > 0) slamCooldown--;
        if (volleyCooldown > 0) volleyCooldown--;
        if (slamWindup > 0) {
            slamWindup--;
            if (slamWindup == 0) doSlam(level);
        }
        if (target == null) return;
        double dist = distanceToSqr(target);
        if (slamCooldown == 0 && dist < 49) {
            slamWindup = 14;
            slamCooldown = (int) (120 * speedMul);
            playAction("slam");
        } else if (volleyCooldown == 0 && hasLineOfSight(target) && dist < 900) {
            int n = phase >= 2 ? 7 : 4;
            for (int i = 0; i < n; i++) {
                MagicBoltEntity bolt = new MagicBoltEntity(ModEntities.LUMEN_BOLT.get(), this, level, 7.0f);
                bolt.setPos(getX(), getY() + 4.0, getZ());
                Vec3 d = target.getEyePosition().subtract(bolt.position());
                bolt.shoot(d.x, d.y, d.z, 1.1f, 6.0f + i * 2);
                level.addFreshEntity(bolt);
            }
            playAction("volley");
            playSound(SoundEvents.AMETHYST_BLOCK_BREAK, 2.0f, 0.6f);
            volleyCooldown = (int) (160 * speedMul);
        }
    }

    private void doSlam(ServerLevel level) {
        playSound(SoundEvents.GENERIC_EXPLODE.value(), 1.5f, 0.6f);
        level.sendParticles(new BlockParticleOption(ParticleTypes.BLOCK, Blocks.DEEPSLATE.defaultBlockState()), getX(), getY() + 0.2, getZ(), 120, 3.5, 0.2, 3.5, 0.2);
        level.sendParticles(ParticleTypes.END_ROD, getX(), getY() + 0.5, getZ(), 40, 3.0, 0.5, 3.0, 0.1);
        for (LivingEntity e : level.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(6.0, 2.0, 6.0), e -> e != this && !(e instanceof CrystalStalkerEntity))) {
            double d = Math.max(1.0, Math.sqrt(e.distanceToSqr(this)));
            e.hurt(damageSources().mobAttack(this), (float) (16.0 / Math.sqrt(d)) + 4f);
            Vec3 push = e.position().subtract(position()).normalize().scale(1.2);
            e.push(push.x, 0.8, push.z);
            e.hurtMarked = true;
        }
    }

    @Override
    protected SoundEvent getAmbientSound() {
        return SoundEvents.AMETHYST_BLOCK_RESONATE;
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource source) {
        return SoundEvents.IRON_GOLEM_HURT;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return SoundEvents.IRON_GOLEM_DEATH;
    }

    @Override
    protected float getSoundVolume() {
        return 2.0f;
    }

    @Override
    public float getVoicePitch() {
        return 0.5f;
    }
}
