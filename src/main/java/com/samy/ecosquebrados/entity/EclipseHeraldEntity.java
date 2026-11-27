package com.samy.ecosquebrados.entity;

import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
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
import net.minecraft.world.phys.Vec3;

/** Heraldo del Eclipse: hechicero que invoca sombras y lanza orbes oscuros. */
public class EclipseHeraldEntity extends AnimatedMonster {
    private int castCooldown = 40;
    private int summonCooldown = 100;

    public EclipseHeraldEntity(EntityType<? extends Monster> type, Level level) {
        super(type, level);
        this.xpReward = 25;
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 60.0).add(Attributes.ATTACK_DAMAGE, 5.0)
                .add(Attributes.MOVEMENT_SPEED, 0.27).add(Attributes.ARMOR, 4.0).add(Attributes.FOLLOW_RANGE, 40.0);
    }

    @Override
    protected String[] extraActions() {
        return new String[]{"cast", "summon"};
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(0, new FloatGoal(this));
        this.goalSelector.addGoal(2, new AvoidEntityGoal<>(this, Player.class, 6.0f, 1.0, 1.2));
        this.goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.8));
        this.goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 16.0f));
        this.targetSelector.addGoal(1, new HurtByTargetGoal(this));
        this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        ServerLevel level = (ServerLevel) level();
        LivingEntity target = getTarget();
        if (castCooldown > 0) castCooldown--;
        if (summonCooldown > 0) summonCooldown--;
        if (target == null) return;
        getLookControl().setLookAt(target, 30f, 30f);
        if (castCooldown == 0 && hasLineOfSight(target) && distanceToSqr(target) < 600) {
            shootAt(level, this, target, ModEntities.SHADOW_ORB.get(), 6.0f, 1.0f);
            playAction("cast");
            playSound(SoundEvents.EVOKER_CAST_SPELL, 1.0f, 0.8f);
            castCooldown = 50;
        }
        if (summonCooldown == 0) {
            int near = level.getEntitiesOfClass(ShadowWandererEntity.class, getBoundingBox().inflate(16)).size();
            if (near < 4) {
                for (int i = 0; i < 2; i++) {
                    ShadowWandererEntity s = ModEntities.SHADOW_WANDERER.get().create(level);
                    if (s != null) {
                        s.moveTo(getX() + random.nextInt(5) - 2, getY(), getZ() + random.nextInt(5) - 2, 0, 0);
                        s.finalizeSpawn(level, level.getCurrentDifficultyAt(blockPosition()), MobSpawnType.MOB_SUMMONED, null);
                        s.setTarget(target);
                        level.addFreshEntity(s);
                        level.sendParticles(ParticleTypes.SQUID_INK, s.getX(), s.getY() + 1, s.getZ(), 25, 0.3, 0.6, 0.3, 0.03);
                    }
                }
                playAction("summon");
                playSound(SoundEvents.EVOKER_PREPARE_SUMMON, 1.0f, 0.7f);
            }
            summonCooldown = 260;
        }
    }

    /** Dispara un proyectil magico desde un mob hacia el objetivo. */
    public static void shootAt(ServerLevel level, LivingEntity from, LivingEntity target, EntityType<MagicBoltEntity> type, float damage, float speed) {
        MagicBoltEntity bolt = new MagicBoltEntity(type, from, level, damage);
        bolt.setPos(from.getX(), from.getEyeY() - 0.2, from.getZ());
        Vec3 d = target.getEyePosition().subtract(bolt.position());
        bolt.shoot(d.x, d.y, d.z, speed, 1.0f);
        level.addFreshEntity(bolt);
    }

    @Override
    protected SoundEvent getAmbientSound() {
        return SoundEvents.EVOKER_AMBIENT;
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource source) {
        return SoundEvents.EVOKER_HURT;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return SoundEvents.EVOKER_DEATH;
    }
}
