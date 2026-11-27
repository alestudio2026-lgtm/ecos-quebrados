package com.samy.ecosquebrados.entity;

import net.minecraft.core.particles.DustParticleOptions;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.damagesource.DamageSource;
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
import net.minecraft.world.phys.Vec3;
import org.joml.Vector3f;

/** Acechador de Cristal: cuadrupedo de cristal corrupto que embiste a su presa. */
public class CrystalStalkerEntity extends AnimatedMonster {
    private int chargeCooldown = 60;
    private int chargeTicks = 0;

    public CrystalStalkerEntity(EntityType<? extends Monster> type, Level level) {
        super(type, level);
        this.xpReward = 10;
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 30.0).add(Attributes.ATTACK_DAMAGE, 6.0)
                .add(Attributes.MOVEMENT_SPEED, 0.3).add(Attributes.ARMOR, 6.0).add(Attributes.FOLLOW_RANGE, 28.0)
                .add(Attributes.KNOCKBACK_RESISTANCE, 0.5);
    }

    @Override
    protected String[] extraActions() {
        return new String[]{"charge"};
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(0, new FloatGoal(this));
        this.goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.1, true));
        this.goalSelector.addGoal(5, new WaterAvoidingRandomStrollGoal(this, 0.8));
        this.goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 10.0f));
        this.goalSelector.addGoal(7, new RandomLookAroundGoal(this));
        this.targetSelector.addGoal(1, new HurtByTargetGoal(this));
        this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        LivingEntity target = getTarget();
        if (chargeCooldown > 0) chargeCooldown--;
        if (chargeTicks > 0) {
            chargeTicks--;
            if (level() instanceof ServerLevel s) {
                s.sendParticles(new DustParticleOptions(new Vector3f(0.76f, 0.23f, 0.35f), 1.2f), getX(), getY() + 0.6, getZ(), 3, 0.3, 0.3, 0.3, 0);
            }
        }
        if (target != null && chargeCooldown == 0 && distanceToSqr(target) > 16 && distanceToSqr(target) < 144 && hasLineOfSight(target)) {
            Vec3 dir = target.position().subtract(position()).normalize();
            setDeltaMovement(dir.x * 1.3, 0.25, dir.z * 1.3);
            hasImpulse = true;
            chargeCooldown = 100;
            chargeTicks = 15;
            playAction("charge");
            playSound(SoundEvents.RAVAGER_ROAR, 0.6f, 1.6f);
        }
    }

    @Override
    protected SoundEvent getAmbientSound() {
        return SoundEvents.AMETHYST_BLOCK_RESONATE;
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource source) {
        return SoundEvents.AMETHYST_CLUSTER_HIT;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return SoundEvents.AMETHYST_CLUSTER_BREAK;
    }
}
