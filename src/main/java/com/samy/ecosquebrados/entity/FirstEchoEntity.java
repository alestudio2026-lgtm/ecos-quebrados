package com.samy.ecosquebrados.entity;

import com.samy.ecosquebrados.registry.ModEntities;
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
import net.minecraft.world.entity.ai.control.FlyingMoveControl;
import net.minecraft.world.entity.ai.goal.LookAtPlayerGoal;
import net.minecraft.world.entity.ai.goal.target.HurtByTargetGoal;
import net.minecraft.world.entity.ai.goal.target.NearestAttackableTargetGoal;
import net.minecraft.world.entity.ai.navigation.FlyingPathNavigation;
import net.minecraft.world.entity.ai.navigation.PathNavigation;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

/** JEFE FINAL - El Primer Eco: la Umbra misma. Flota, dispara orbes, invoca sombras y libera pulsos de eco. */
public class FirstEchoEntity extends BossBase {
    private int orbCooldown = 40;
    private int summonCooldown = 200;
    private int pulseCooldown = 160;

    public FirstEchoEntity(EntityType<? extends Monster> type, Level level) {
        super(type, level, BossEvent.BossBarColor.PINK);
        this.moveControl = new FlyingMoveControl(this, 20, true);
        this.setNoGravity(true);
    }

    public static AttributeSupplier.Builder createAttributes() {
        return Monster.createMonsterAttributes().add(Attributes.MAX_HEALTH, 650.0).add(Attributes.ATTACK_DAMAGE, 14.0)
                .add(Attributes.MOVEMENT_SPEED, 0.3).add(Attributes.FLYING_SPEED, 0.5).add(Attributes.ARMOR, 16.0)
                .add(Attributes.ARMOR_TOUGHNESS, 6.0).add(Attributes.FOLLOW_RANGE, 64.0).add(Attributes.KNOCKBACK_RESISTANCE, 1.0);
    }

    @Override
    protected PathNavigation createNavigation(Level level) {
        return new FlyingPathNavigation(this, level);
    }

    @Override
    protected String[] extraActions() {
        return new String[]{"cast", "summon", "pulse"};
    }

    @Override
    protected float[] phaseThresholds() {
        return new float[]{0.66f, 0.33f};
    }

    @Override
    protected String bossKey() {
        return "echo";
    }

    @Override
    public boolean fireImmune() {
        return true;
    }

    @Override
    protected void registerGoals() {
        this.goalSelector.addGoal(6, new LookAtPlayerGoal(this, Player.class, 32.0f));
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
        say("phase" + newPhase);
        playAction("pulse");
        playSound(SoundEvents.WARDEN_ROAR, 2.0f, 0.6f);
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        ServerLevel level = (ServerLevel) level();
        LivingEntity target = getTarget();
        if (orbCooldown > 0) orbCooldown--;
        if (summonCooldown > 0) summonCooldown--;
        if (pulseCooldown > 0) pulseCooldown--;
        if (tickCount % 3 == 0) level.sendParticles(ParticleTypes.REVERSE_PORTAL, getX(), getY() + 1.5, getZ(), 4, 0.8, 1.0, 0.8, 0.02);
        if (target == null) {
            setDeltaMovement(getDeltaMovement().scale(0.8));
            return;
        }
        // flotar alrededor del objetivo, a cierta altura
        double t = tickCount * 0.03;
        Vec3 goal = target.position().add(Math.cos(t) * 8, 5 + Math.sin(t * 2) * 1.5, Math.sin(t) * 8);
        Vec3 dv = goal.subtract(position()).scale(0.05);
        setDeltaMovement(getDeltaMovement().scale(0.7).add(dv.x, dv.y, dv.z));
        getLookControl().setLookAt(target, 30f, 30f);

        if (orbCooldown == 0 && hasLineOfSight(target)) {
            int n = phase;
            for (int i = 0; i < n; i++) {
                EclipseHeraldEntity.shootAt(level, this, target, ModEntities.SHADOW_ORB.get(), 9.0f, 0.9f + i * 0.15f);
            }
            playAction("cast");
            playSound(SoundEvents.WARDEN_SONIC_CHARGE, 1.0f, 1.4f);
            orbCooldown = 45 - phase * 8;
        }
        if (phase >= 2 && summonCooldown == 0) {
            for (int i = 0; i < 3; i++) {
                ShadowWandererEntity s = ModEntities.SHADOW_WANDERER.get().create(level);
                if (s != null) {
                    s.moveTo(target.getX() + random.nextInt(9) - 4, target.getY(), target.getZ() + random.nextInt(9) - 4, 0, 0);
                    s.finalizeSpawn(level, level.getCurrentDifficultyAt(blockPosition()), MobSpawnType.MOB_SUMMONED, null);
                    s.setTarget(target);
                    level.addFreshEntity(s);
                }
            }
            playAction("summon");
            summonCooldown = 300;
        }
        if (phase >= 3 && pulseCooldown == 0) {
            level.sendParticles(ParticleTypes.SONIC_BOOM, getX(), getY() + 1.5, getZ(), 1, 0, 0, 0, 0);
            level.sendParticles(ParticleTypes.SCULK_SOUL, getX(), getY() + 1, getZ(), 60, 6, 2, 6, 0.05);
            for (LivingEntity e : level.getEntitiesOfClass(LivingEntity.class, getBoundingBox().inflate(14), e -> e instanceof Player)) {
                Vec3 pull = position().subtract(e.position()).normalize().scale(0.9);
                e.push(pull.x, 0.3, pull.z);
                e.hurtMarked = true;
                e.hurt(damageSources().indirectMagic(this, this), 8.0f);
                e.addEffect(new MobEffectInstance(MobEffects.DARKNESS, 100, 0), this);
            }
            playAction("pulse");
            playSound(SoundEvents.WARDEN_SONIC_BOOM, 2.0f, 0.7f);
            pulseCooldown = 180;
        }
    }

    @Override
    public void travel(Vec3 input) {
        move(net.minecraft.world.entity.MoverType.SELF, getDeltaMovement());
    }

    @Override
    protected SoundEvent getAmbientSound() {
        return SoundEvents.WARDEN_AMBIENT;
    }

    @Override
    protected SoundEvent getHurtSound(DamageSource source) {
        return SoundEvents.WARDEN_HURT;
    }

    @Override
    protected SoundEvent getDeathSound() {
        return SoundEvents.WARDEN_DEATH;
    }

    @Override
    protected float getSoundVolume() {
        return 2.0f;
    }
}
