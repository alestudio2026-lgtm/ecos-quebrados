package com.samy.ecosquebrados.client;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.registry.ModEntities;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;
import net.minecraft.client.renderer.entity.ThrownItemRenderer;

@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public class ClientEvents {

    @SubscribeEvent
    public static void registerRenderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ModEntities.RAVEN.get(), ctx -> new ModGeoRenderer<>(ctx, "raven", 0.3f));
        event.registerEntityRenderer(ModEntities.ASHEN_DEER.get(), ctx -> new ModGeoRenderer<>(ctx, "ashen_deer", 0.6f));
        event.registerEntityRenderer(ModEntities.WITHERED.get(), ctx -> new ModGeoRenderer<>(ctx, "withered", 0.5f, true));
        event.registerEntityRenderer(ModEntities.CRYSTAL_FOX.get(), ctx -> new ModGeoRenderer<>(ctx, "crystal_fox", 0.4f, true));
        event.registerEntityRenderer(ModEntities.CRYSTAL_STALKER.get(), ctx -> new ModGeoRenderer<>(ctx, "crystal_stalker", 0.7f, true));
        event.registerEntityRenderer(ModEntities.QUARTZ_SPIDER.get(), ctx -> new ModGeoRenderer<>(ctx, "quartz_spider", 0.7f, true));
        event.registerEntityRenderer(ModEntities.HOLLOW_KNIGHT.get(), ctx -> new ModGeoRenderer<>(ctx, "hollow_knight", 0.5f, true));
        event.registerEntityRenderer(ModEntities.GARGOYLE.get(), ctx -> new ModGeoRenderer<>(ctx, "gargoyle", 0.6f, true));
        event.registerEntityRenderer(ModEntities.SHADOW_WANDERER.get(), ctx -> new ModGeoRenderer<>(ctx, "shadow_wanderer", 0.4f, true));
        event.registerEntityRenderer(ModEntities.ECLIPSE_HERALD.get(), ctx -> new ModGeoRenderer<>(ctx, "eclipse_herald", 0.5f, true));
        event.registerEntityRenderer(ModEntities.FRACTURED_COLOSSUS.get(), ctx -> new ModGeoRenderer<>(ctx, "fractured_colossus", 1.6f, true));
        event.registerEntityRenderer(ModEntities.SILVER_GOLEM.get(), ctx -> new ModGeoRenderer<>(ctx, "silver_golem", 0.8f, true));
        event.registerEntityRenderer(ModEntities.WISP.get(), ctx -> new ModGeoRenderer<>(ctx, "wisp", 0.0f, true));
        event.registerEntityRenderer(ModEntities.HERMIT.get(), ctx -> new ModGeoRenderer<>(ctx, "hermit", 0.5f, false));
        event.registerEntityRenderer(ModEntities.ASH_QUEEN.get(), ctx -> new ModGeoRenderer<>(ctx, "ash_queen", 0.7f, true));
        event.registerEntityRenderer(ModEntities.FIRST_ECHO.get(), ctx -> new ModGeoRenderer<>(ctx, "first_echo", 0.0f, true));
        event.registerEntityRenderer(ModEntities.LUMEN_BOLT.get(), ctx -> new ThrownItemRenderer<>(ctx, 1.2f, true));
        event.registerEntityRenderer(ModEntities.ASH_BOLT.get(), ctx -> new ThrownItemRenderer<>(ctx, 1.2f, true));
        event.registerEntityRenderer(ModEntities.SHADOW_ORB.get(), ctx -> new ThrownItemRenderer<>(ctx, 1.5f, true));
    }
}
