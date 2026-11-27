package com.samy.ecosquebrados.entity;

import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.level.Level;
import software.bernie.geckolib.animatable.GeoEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.PlayState;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.util.GeckoLibUtil;

/** Monstruo base con animaciones idle/walk y animaciones disparables (attack, cast, slam...). */
public abstract class AnimatedMonster extends Monster implements GeoEntity {
    protected static final RawAnimation IDLE = RawAnimation.begin().thenLoop("idle");
    protected static final RawAnimation WALK = RawAnimation.begin().thenLoop("walk");
    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    protected AnimatedMonster(EntityType<? extends Monster> type, Level level) {
        super(type, level);
    }

    /** Nombres de animaciones disparables (ademas de "attack"). */
    protected String[] extraActions() {
        return new String[0];
    }

    protected RawAnimation idleAnim() {
        return IDLE;
    }

    protected boolean canAnimateWalk() {
        return true;
    }

    @Override
    public boolean doHurtTarget(Entity target) {
        boolean hit = super.doHurtTarget(target);
        if (hit) this.triggerAnim("actions", "attack");
        return hit;
    }

    public void playAction(String name) {
        this.triggerAnim("actions", name);
    }

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "main", 5,
                state -> state.setAndContinue(state.isMoving() && canAnimateWalk() ? WALK : idleAnim())));
        AnimationController<AnimatedMonster> actions = new AnimationController<>(this, "actions", 2, state -> PlayState.STOP);
        actions.triggerableAnim("attack", RawAnimation.begin().thenPlay("attack"));
        for (String a : extraActions()) {
            actions.triggerableAnim(a, RawAnimation.begin().thenPlay(a));
        }
        controllers.add(actions);
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return cache;
    }
}
