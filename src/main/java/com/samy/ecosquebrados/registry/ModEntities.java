package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.entity.*;
import net.minecraft.core.registries.Registries;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredRegister;

public class ModEntities {
    public static final DeferredRegister<EntityType<?>> ENTITIES = DeferredRegister.create(Registries.ENTITY_TYPE, EcosQuebrados.MODID);

    // Fase 1
    public static final DeferredHolder<EntityType<?>, EntityType<RavenEntity>> RAVEN = reg("raven", RavenEntity::new, MobCategory.CREATURE, 0.5f, 0.7f, 10);
    public static final DeferredHolder<EntityType<?>, EntityType<AshenDeerEntity>> ASHEN_DEER = reg("ashen_deer", AshenDeerEntity::new, MobCategory.CREATURE, 0.9f, 1.6f, 10);
    public static final DeferredHolder<EntityType<?>, EntityType<WitheredEntity>> WITHERED = reg("withered", WitheredEntity::new, MobCategory.MONSTER, 0.6f, 1.95f, 8);
    // Fase 2
    public static final DeferredHolder<EntityType<?>, EntityType<CrystalFoxEntity>> CRYSTAL_FOX = reg("crystal_fox", CrystalFoxEntity::new, MobCategory.CREATURE, 0.6f, 0.7f, 10);
    public static final DeferredHolder<EntityType<?>, EntityType<CrystalStalkerEntity>> CRYSTAL_STALKER = reg("crystal_stalker", CrystalStalkerEntity::new, MobCategory.MONSTER, 1.1f, 1.2f, 8);
    public static final DeferredHolder<EntityType<?>, EntityType<QuartzSpiderEntity>> QUARTZ_SPIDER = reg("quartz_spider", QuartzSpiderEntity::new, MobCategory.MONSTER, 1.2f, 0.8f, 8);
    // Fase 3
    public static final DeferredHolder<EntityType<?>, EntityType<HollowKnightEntity>> HOLLOW_KNIGHT = reg("hollow_knight", HollowKnightEntity::new, MobCategory.MONSTER, 0.7f, 2.1f, 8);
    public static final DeferredHolder<EntityType<?>, EntityType<GargoyleEntity>> GARGOYLE = reg("gargoyle", GargoyleEntity::new, MobCategory.MONSTER, 0.9f, 1.6f, 8);
    public static final DeferredHolder<EntityType<?>, EntityType<ShadowWandererEntity>> SHADOW_WANDERER = reg("shadow_wanderer", ShadowWandererEntity::new, MobCategory.MONSTER, 0.6f, 1.9f, 8);
    public static final DeferredHolder<EntityType<?>, EntityType<EclipseHeraldEntity>> ECLIPSE_HERALD = reg("eclipse_herald", EclipseHeraldEntity::new, MobCategory.MONSTER, 0.7f, 2.2f, 10);
    public static final DeferredHolder<EntityType<?>, EntityType<FracturedColossusEntity>> FRACTURED_COLOSSUS = reg("fractured_colossus", FracturedColossusEntity::new, MobCategory.MONSTER, 2.2f, 5.0f, 12);
    public static final DeferredHolder<EntityType<?>, EntityType<SilverGolemEntity>> SILVER_GOLEM = reg("silver_golem", SilverGolemEntity::new, MobCategory.MISC, 1.2f, 2.4f, 10);
    public static final DeferredHolder<EntityType<?>, EntityType<WispEntity>> WISP = reg("wisp", WispEntity::new, MobCategory.MISC, 0.4f, 0.5f, 10);
    public static final DeferredHolder<EntityType<?>, EntityType<HermitEntity>> HERMIT = reg("hermit", HermitEntity::new, MobCategory.CREATURE, 0.6f, 1.95f, 10);
    // Fase 4
    public static final DeferredHolder<EntityType<?>, EntityType<AshQueenEntity>> ASH_QUEEN = reg("ash_queen", AshQueenEntity::new, MobCategory.MONSTER, 0.9f, 2.8f, 12);
    public static final DeferredHolder<EntityType<?>, EntityType<FirstEchoEntity>> FIRST_ECHO = reg("first_echo", FirstEchoEntity::new, MobCategory.MONSTER, 2.4f, 3.8f, 16);
    // Proyectiles
    public static final DeferredHolder<EntityType<?>, EntityType<MagicBoltEntity>> LUMEN_BOLT = bolt("lumen_bolt");
    public static final DeferredHolder<EntityType<?>, EntityType<MagicBoltEntity>> ASH_BOLT = bolt("ash_bolt");
    public static final DeferredHolder<EntityType<?>, EntityType<MagicBoltEntity>> SHADOW_ORB = bolt("shadow_orb");

    private static <T extends Entity> DeferredHolder<EntityType<?>, EntityType<T>> reg(String name, EntityType.EntityFactory<T> factory,
                                                                                      MobCategory cat, float w, float h, int range) {
        return ENTITIES.register(name, () -> EntityType.Builder.of(factory, cat).sized(w, h).clientTrackingRange(range).build(name));
    }

    private static DeferredHolder<EntityType<?>, EntityType<MagicBoltEntity>> bolt(String name) {
        return ENTITIES.register(name, () -> EntityType.Builder.<MagicBoltEntity>of(MagicBoltEntity::new, MobCategory.MISC)
                .sized(0.35f, 0.35f).clientTrackingRange(6).updateInterval(5).build(name));
    }
}
