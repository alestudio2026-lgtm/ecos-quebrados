package com.samy.ecosquebrados.event;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.entity.*;
import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.world.entity.SpawnPlacementTypes;
import net.minecraft.world.entity.animal.Animal;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.level.levelgen.Heightmap;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.event.entity.EntityAttributeCreationEvent;
import net.neoforged.neoforge.event.entity.RegisterSpawnPlacementsEvent;

@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.MOD)
public class ModBusEvents {

    @SubscribeEvent
    public static void onPayloads(net.neoforged.neoforge.network.event.RegisterPayloadHandlersEvent event) {
        event.registrar("1").playToClient(com.samy.ecosquebrados.network.EclipsePayload.TYPE,
                com.samy.ecosquebrados.network.EclipsePayload.STREAM_CODEC,
                (payload, ctx) -> com.samy.ecosquebrados.network.EclipsePayload.clientActive = payload.active());
    }


    @SubscribeEvent
    public static void onAttributes(EntityAttributeCreationEvent event) {
        event.put(ModEntities.RAVEN.get(), RavenEntity.createAttributes().build());
        event.put(ModEntities.ASHEN_DEER.get(), AshenDeerEntity.createAttributes().build());
        event.put(ModEntities.WITHERED.get(), WitheredEntity.createAttributes().build());
        event.put(ModEntities.CRYSTAL_FOX.get(), CrystalFoxEntity.createAttributes().build());
        event.put(ModEntities.CRYSTAL_STALKER.get(), CrystalStalkerEntity.createAttributes().build());
        event.put(ModEntities.QUARTZ_SPIDER.get(), QuartzSpiderEntity.createAttributes().build());
        event.put(ModEntities.HOLLOW_KNIGHT.get(), HollowKnightEntity.createAttributes().build());
        event.put(ModEntities.GARGOYLE.get(), GargoyleEntity.createAttributes().build());
        event.put(ModEntities.SHADOW_WANDERER.get(), ShadowWandererEntity.createAttributes().build());
        event.put(ModEntities.ECLIPSE_HERALD.get(), EclipseHeraldEntity.createAttributes().build());
        event.put(ModEntities.FRACTURED_COLOSSUS.get(), FracturedColossusEntity.createAttributes().build());
        event.put(ModEntities.SILVER_GOLEM.get(), SilverGolemEntity.createAttributes().build());
        event.put(ModEntities.WISP.get(), WispEntity.createAttributes().build());
        event.put(ModEntities.HERMIT.get(), net.minecraft.world.entity.Mob.createMobAttributes().add(net.minecraft.world.entity.ai.attributes.Attributes.MOVEMENT_SPEED, 0.5).build());
        event.put(ModEntities.ASH_QUEEN.get(), AshQueenEntity.createAttributes().build());
        event.put(ModEntities.FIRST_ECHO.get(), FirstEchoEntity.createAttributes().build());
    }

    @SubscribeEvent
    public static void onSpawnPlacements(RegisterSpawnPlacementsEvent event) {
        event.register(ModEntities.RAVEN.get(), SpawnPlacementTypes.ON_GROUND, Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,
                Animal::checkAnimalSpawnRules, RegisterSpawnPlacementsEvent.Operation.REPLACE);
        event.register(ModEntities.ASHEN_DEER.get(), SpawnPlacementTypes.ON_GROUND, Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,
                Animal::checkAnimalSpawnRules, RegisterSpawnPlacementsEvent.Operation.REPLACE);
        event.register(ModEntities.WITHERED.get(), SpawnPlacementTypes.ON_GROUND, Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,
                Monster::checkMonsterSpawnRules, RegisterSpawnPlacementsEvent.Operation.REPLACE);
        event.register(ModEntities.CRYSTAL_FOX.get(), SpawnPlacementTypes.ON_GROUND, Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,
                (t, l, r, p, rand) -> l.getBlockState(p.below()).isSolid(), RegisterSpawnPlacementsEvent.Operation.REPLACE);
        for (var type : java.util.List.of(ModEntities.CRYSTAL_STALKER.get(), ModEntities.QUARTZ_SPIDER.get(), ModEntities.HOLLOW_KNIGHT.get(),
                ModEntities.GARGOYLE.get(), ModEntities.SHADOW_WANDERER.get(), ModEntities.ECLIPSE_HERALD.get())) {
            registerMonster(event, type);
        }
        event.register(ModEntities.HERMIT.get(), SpawnPlacementTypes.ON_GROUND, Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,
                net.minecraft.world.entity.Mob::checkMobSpawnRules, RegisterSpawnPlacementsEvent.Operation.REPLACE);
    }

    @SuppressWarnings("unchecked")
    private static <T extends Monster> void registerMonster(RegisterSpawnPlacementsEvent event, net.minecraft.world.entity.EntityType<?> type) {
        event.register((net.minecraft.world.entity.EntityType<T>) type, SpawnPlacementTypes.ON_GROUND, Heightmap.Types.MOTION_BLOCKING_NO_LEAVES,
                Monster::checkMonsterSpawnRules, RegisterSpawnPlacementsEvent.Operation.REPLACE);
    }
}
