package com.samy.ecosquebrados.entity;

import net.minecraft.nbt.CompoundTag;
import net.minecraft.network.syncher.EntityDataAccessor;
import net.minecraft.network.syncher.EntityDataSerializers;
import net.minecraft.network.syncher.SynchedEntityData;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.ai.attributes.AttributeSupplier;
import net.minecraft.world.entity.ai.attributes.Attributes;
import net.minecraft.world.entity.ai.goal.*;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;
import software.bernie.geckolib.animation.RawAnimation;

/** Gargola: parece una estatua... hasta que te acercas. */
public class GargoyleEntity extends AnimatedMonster {
    private static final EntityDataAccessor<Boolean> DORMANT = SynchedEntityData.defineId(GargoyleEntity.class, EntityDataSerializers.BOOLEAN);
    private static final RawAnimation STATUE = RawAnimation.begin().thenLoop("statue");

    public GargoyleEntity(EntityType<? extends Monster> type, Level level) {
        super(type, level);
        this.xpReward = 12;
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 36.0).add(Attributes.ATTACK_DAMAGE, 6.0)
                .add(Attributes.MOVEMENT_SPEED, 0.3).add(Attributes.ARMOR, 12.0).add(Attributes.FOLLOW_RANGE, 24.0)
                .add(Attributes.KNOCKBACK_RESISTANCE, 0.8);
    }

    @Override
    protected void defineSynchedData(SynchedEntityData.Builder builder) {
        super.defineSynchedData(builder);
        builder.define(DORMANT, true);
    }

    public boolean isDormant() {
        return entityData.get(DORMANT);
    }

    public void setDormant(boolean d) {
        entityData.set(DORMANT, d);
    }

    @Override
    protected String[] extraActions() {
        return new String[]{"awaken"};
    }

    @Override
    protected RawAnimation idleAnim() {
        return isDormant() ? STATUE : IDLE;
    }

    @Override
    protected boolean canAnimateWalk() {
        return !isDormant();
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(0, new FloatGoal(this));
        this.goalSelector.addGoal(2, new MeleeAttackGoal(this, 1.2, true));
        this.goalSelector.addGoal(6, new WaterAvoidingRandomStrollGoal(this, 0.6));
        this.targetSelector.addGoal(1, new HurtByTargetGoal(this));
        this.targetSelector.addGoal(2, new NearestAttackableTargetGoal<>(this, Player.class, true));
    }

    @Override
    protected void customServerAiStep() {
        if (isDormant()) {
            setDeltaMovement(0, getDeltaMovement().y, 0);
            getNavigation().stop();
            setTarget(null);
            Player p = level().getNearestPlayer(this, 5.0);
            if (p != null && !p.isCreative() && !p.isSpectator()) {
                awaken();
                setTarget(p);
            }
            return;
        }
        super.customServerAiStep();
    }

    private void awaken() {
        setDormant(false);
        playAction("awaken");
        playSound(SoundEvents.GRINDSTONE_USE, 1.0f, 0.5f);
    }

    @Override
    public boolean isPushable() {
        return !isDormant() && super.isPushable();
    }

    @Override
    public void travel(Vec3 input) {
        if (isDormant()) {
            super.travel(Vec3.ZERO);
            return;
        }
        super.travel(input);
    }

    @Override
    public boolean hurt(DamageSource source, float amount) {
        if (isDormant() && !level().isClientSide) {
            awaken();
            amount *= 0.25f;
        }
        return super.hurt(source, amount);
    }

    @Override
    public boolean removeWhenFarAway(double dist) {
        return !isDormant() && super.removeWhenFarAway(dist);
    }

    @Override
    public void addAdditionalSaveData(CompoundTag tag) {
        super.addAdditionalSaveData(tag);
        tag.putBoolean("Dormant", isDormant());
    }

    @Override
    public void readAdditionalSaveData(CompoundTag tag) {
        super.readAdditionalSaveData(tag);
        if (tag.contains("Dormant")) setDormant(tag.getBoolean("Dormant"));
    }

    @Override
    protected SoundEvent getAmbientSound() {
        return isDormant() ? null : SoundEvents.DEEPSLATE_STEP;
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource source) {
        return SoundEvents.DEEPSLATE_HIT;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return SoundEvents.DEEPSLATE_BREAK;
    }
}
