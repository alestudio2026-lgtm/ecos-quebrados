package com.samy.ecosquebrados.client;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.network.EclipsePayload;
import net.minecraft.client.Minecraft;
import net.minecraft.world.level.Level;
import net.neoforged.api.distmarker.Dist;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.client.event.ViewportEvent;

/** Tinte carmesi en la niebla durante la Noche del Eclipse. */
@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.GAME, value = Dist.CLIENT)
public class ClientGameEvents {
    @SubscribeEvent
    public static void onFogColor(ViewportEvent.ComputeFogColor event) {
        Minecraft mc = Minecraft.getInstance();
        if (!EclipsePayload.clientActive || mc.level == null || mc.level.dimension() != Level.OVERWORLD) return;
        float t = 0.6f;
        event.setRed(event.getRed() * (1 - t) + 0.45f * t);
        event.setGreen(event.getGreen() * (1 - t) + 0.05f * t);
        event.setBlue(event.getBlue() * (1 - t) + 0.12f * t);
    }
}
