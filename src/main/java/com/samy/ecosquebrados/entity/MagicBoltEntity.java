package com.samy.ecosquebrados.entity;

import com.samy.ecosquebrados.registry.ModEntities;
import com.samy.ecosquebrados.registry.ModItems;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.projectile.ThrowableItemProjectile;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.EntityHitResult;
import net.minecraft.world.phys.HitResult;

/** Proyectil magico sin gravedad. Tres variantes: Lumen (jugador/Coloso), Ceniza (Reina) y Sombra (Heraldo/Primer Eco). */
public class MagicBoltEntity extends ThrowableItemProjectile {
    private float damage = 6.0f;

    public MagicBoltEntity(EntityType<? extends MagicBoltEntity> type, Level level) {
        super(type, level);
    }

    public MagicBoltEntity(EntityType<? extends MagicBoltEntity> type, LivingEntity owner, Level level, float damage) {
        super(type, owner, level);
        this.damage = damage;
    }

    private int variant() {
        EntityType<?> t = getType();
        if (t == ModEntities.ASH_BOLT.get()) return 1;
        if (t == ModEntities.SHADOW_ORB.get()) return 2;
        return 0;
    }

    @Override
    protected Item getDefaultItem() {
        return switch (variant()) {
            case 1 -> ModItems.ASH_DUST.get();
            case 2 -> ModItems.SHADOW_ESSENCE.get();
            default -> ModItems.LUMEN_SHARD.get();
        };
    }

    @Override
    protected double getDefaultGravity() {
        return 0.0;
    }

    private ParticleOptions trail() {
        return switch (variant()) {
            case 1 -> ParticleTypes.FLAME;
            case 2 -> ParticleTypes.SQUID_INK;
            default -> ParticleTypes.END_ROD;
        };
    }

    @Override
    public void tick() {
        super.tick();
        if (level().isClientSide) {
            level().addParticle(trail(), getX(), getY() + 0.1, getZ(), 0, 0, 0);
        } else if (tickCount > 100) {
            discard();
        }
    }

    @Override
    protected void onHitEntity(EntityHitResult hit) {
        super.onHitEntity(hit);
        Entity target = hit.getEntity();
        Entity owner = getOwner();
        if (owner != null && target == owner) return;
        target.hurt(damageSources().indirectMagic(this, owner), damage);
        if (target instanceof LivingEntity l) {
            switch (variant()) {
                case 1 -> l.igniteForSeconds(4);
                case 2 -> l.addEffect(new MobEffectInstance(MobEffects.DARKNESS, 60, 0), this);
                default -> l.addEffect(new MobEffectInstance(MobEffects.GLOWING, 100, 0), this);
            }
        }
    }

    @Override
    protected void onHit(HitResult result) {
        super.onHit(result);
        if (!level().isClientSide) {
            ((ServerLevel) level()).sendParticles(trail(), getX(), getY(), getZ(), 12, 0.2, 0.2, 0.2, 0.05);
            discard();
        }
    }
}
