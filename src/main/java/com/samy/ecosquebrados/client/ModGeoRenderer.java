package com.samy.ecosquebrados.client;

import com.mojang.blaze3d.vertex.PoseStack;
import com.samy.ecosquebrados.EcosQuebrados;
import net.minecraft.client.renderer.MultiBufferSource;
import net.minecraft.client.renderer.entity.EntityRendererProvider;
import net.minecraft.world.entity.LivingEntity;
import software.bernie.geckolib.animatable.GeoEntity;
import software.bernie.geckolib.model.DefaultedEntityGeoModel;
import software.bernie.geckolib.renderer.GeoEntityRenderer;
import software.bernie.geckolib.renderer.layer.AutoGlowingGeoLayer;

/** Renderer generico de GeckoLib para los mobs del mod (con soporte de crias). */
public class ModGeoRenderer<T extends LivingEntity & GeoEntity> extends GeoEntityRenderer<T> {
    public ModGeoRenderer(EntityRendererProvider.Context ctx, String name, float shadow) {
        this(ctx, name, shadow, false);
    }

    public ModGeoRenderer(EntityRendererProvider.Context ctx, String name, float shadow, boolean glows) {
        super(ctx, new DefaultedEntityGeoModel<>(EcosQuebrados.id(name), true));
        this.shadowRadius = shadow;
        if (glows) {
            addRenderLayer(new AutoGlowingGeoLayer<>(this));
        }
    }

    @Override
    public void render(T entity, float yaw, float partialTick, PoseStack poseStack, MultiBufferSource buffer, int packedLight) {
        if (entity.isBaby()) {
            poseStack.pushPose();
            poseStack.scale(0.55f, 0.55f, 0.55f);
            super.render(entity, yaw, partialTick, poseStack, buffer, packedLight);
            poseStack.popPose();
        } else {
            super.render(entity, yaw, partialTick, poseStack, buffer, packedLight);
        }
    }
}
