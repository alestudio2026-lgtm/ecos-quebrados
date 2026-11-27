package com.samy.ecosquebrados.client;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.registry.ModEntities;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.EntityRenderersEvent;

@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.MOD, value = Dist.CLIENT)
public class ClientEvents {

    @SubscribeEvent
    public static void registerRenderers(EntityRenderersEvent.RegisterRenderers event) {
        event.registerEntityRenderer(ModEntities.RAVEN.get(), ctx -> new ModGeoRenderer<>(ctx, "raven", 0.3f));
        event.registerEntityRenderer(ModEntities.ASHEN_DEER.get(), ctx -> new ModGeoRenderer<>(ctx, "ashen_deer", 0.6f));
        event.registerEntityRenderer(ModEntities.WITHERED.get(), ctx -> new ModGeoRenderer<>(ctx, "withered", 0.5f, true));
    }
}
