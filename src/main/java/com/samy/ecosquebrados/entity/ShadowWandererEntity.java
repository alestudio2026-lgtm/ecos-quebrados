package com.samy.ecosquebrados.entity;

import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LightLayer;
import net.minecraft.world.phys.Vec3;

/** Sombra Errante: se desvanece y reaparece detras de ti. Teme a la luz. */
public class ShadowWandererEntity extends AnimatedMonster {
    private int blinkCooldown = 80;

    public ShadowWandererEntity(EntityType<? extends Monster> type, Level level) {
        super(type, level);
        this.xpReward = 9;
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 22.0).add(Attributes.ATTACK_DAMAGE, 5.0)
                .add(Attributes.MOVEMENT_SPEED, 0.28).add(Attributes.FOLLOW_RANGE, 32.0);
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(0, new FloatGoal(this));
        this.goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.15, false));
        this.goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.8));
        this.goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 10.0f));
        this.targetSelector.addGoal(1, new HurtByTargetGoal(this));
        this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        ServerLevel level = (ServerLevel) level();
        if (blinkCooldown > 0) blinkCooldown--;
        LivingEntity target = getTarget();
        if (target != null && blinkCooldown == 0 && distanceToSqr(target) < 400) {
            Vec3 behind = target.position().subtract(target.getLookAngle().multiply(2.5, 0, 2.5));
            BlockPos bp = BlockPos.containing(behind);
            if (level.getBlockState(bp).isAir() && level.getBlockState(bp.above()).isAir() && !level.getBlockState(bp.below()).isAir()) {
                level.sendParticles(ParticleTypes.SQUID_INK, getX(), getY() + 1, getZ(), 20, 0.3, 0.6, 0.3, 0.02);
                teleportTo(behind.x, bp.getY(), behind.z);
                level.sendParticles(ParticleTypes.SQUID_INK, getX(), getY() + 1, getZ(), 20, 0.3, 0.6, 0.3, 0.02);
                playSound(SoundEvents.ENDERMAN_TELEPORT, 0.6f, 0.5f);
                blinkCooldown = 120 + random.nextInt(60);
            }
        }
        if (tickCount % 60 == 0) {
            if (random.nextFloat() < 0.4f) addEffect(new MobEffectInstance(MobEffects.INVISIBILITY, 40, 0, false, false));
            int light = level.getBrightness(LightLayer.BLOCK, blockPosition());
            if (light >= 12) {
                hurt(damageSources().magic(), 2.0f);
                level.sendParticles(ParticleTypes.SMOKE, getX(), getY() + 1, getZ(), 10, 0.3, 0.5, 0.3, 0.02);
            }
        }
    }

    @Override
    public boolean doHurtTarget(net.minecraft.world.entity.Entity target) {
        boolean hit = super.doHurtTarget(target);
        if (hit && target instanceof LivingEntity l) {
            l.addEffect(new MobEffectInstance(MobEffects.DARKNESS, 60, 0), this);
        }
        return hit;
    }

    @Override
    protected SoundEvent getAmbientSound() {
        return SoundEvents.SOUL_ESCAPE.value();
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource source) {
        return SoundEvents.PHANTOM_HURT;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return SoundEvents.PHANTOM_DEATH;
    }
}
