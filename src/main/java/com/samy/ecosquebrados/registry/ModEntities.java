package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.entity.AshenDeerEntity;
import com.samy.ecosquebrados.entity.RavenEntity;
import com.samy.ecosquebrados.entity.WitheredEntity;
import net.minecraft.core.registries.Registries;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.MobCategory;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredRegister;

public class ModEntities {
    public static final DeferredRegister<EntityType<?>> ENTITIES = DeferredRegister.create(Registries.ENTITY_TYPE, EcosQuebrados.MODID);

    public static final DeferredHolder<EntityType<?>, EntityType<RavenEntity>> RAVEN = ENTITIES.register("raven",
            () -> EntityType.Builder.of(RavenEntity::new, MobCategory.CREATURE).sized(0.5f, 0.7f).clientTrackingRange(10).build("raven"));
    public static final DeferredHolder<EntityType<?>, EntityType<AshenDeerEntity>> ASHEN_DEER = ENTITIES.register("ashen_deer",
            () -> EntityType.Builder.of(AshenDeerEntity::new, MobCategory.CREATURE).sized(0.9f, 1.6f).clientTrackingRange(10).build("ashen_deer"));
    public static final DeferredHolder<EntityType<?>, EntityType<WitheredEntity>> WITHERED = ENTITIES.register("withered",
            () -> EntityType.Builder.of(WitheredEntity::new, MobCategory.MONSTER).sized(0.6f, 1.95f).clientTrackingRange(8).build("withered"));
}
