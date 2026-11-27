package com.samy.ecosquebrados.world;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.registry.ModBlocks;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.Registries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.ResourceKey;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import net.minecraft.world.level.portal.DimensionTransition;
import net.minecraft.world.phys.Vec3;

/** Viajes al Velo Quebrado y construccion del Altar de la Ultima Vigilia. */
public class VeilHelper {
    public static final ResourceKey<Level> VEIL = ResourceKey.create(Registries.DIMENSION, EcosQuebrados.id("veil"));

    public static void enterVeil(ServerPlayer player) {
        ServerLevel veil = player.server.getLevel(VEIL);
        if (veil == null) return;
        BlockPos center = new BlockPos(0, 0, 0);
        veil.getChunk(center);
        int y = veil.getHeight(Heightmap.Types.MOTION_BLOCKING, 0, 0);
        if (y <= veil.getMinBuildHeight() + 1) y = 70;
        BlockPos altar = new BlockPos(0, y, 0);
        buildLastVigil(veil, altar);
        player.changeDimension(new DimensionTransition(veil, new Vec3(0.5, altar.getY() + 1, 6.5), Vec3.ZERO, 180f, 0f,
                DimensionTransition.PLAY_PORTAL_SOUND));
        player.sendSystemMessage(Component.translatable("message.ecosquebrados.enter_veil").withStyle(ChatFormatting.DARK_PURPLE, ChatFormatting.ITALIC));
    }

    public static void returnHome(ServerPlayer player) {
        ServerLevel target = player.server.getLevel(player.getRespawnDimension());
        BlockPos pos = player.getRespawnPosition();
        if (target == null || pos == null) {
            target = player.server.overworld();
            pos = target.getSharedSpawnPos();
        }
        int y = target.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, pos.getX(), pos.getZ());
        player.changeDimension(new DimensionTransition(target, new Vec3(pos.getX() + 0.5, Math.max(y, pos.getY()) + 0.1, pos.getZ() + 0.5),
                Vec3.ZERO, player.getYRot(), player.getXRot(), DimensionTransition.PLAY_PORTAL_SOUND));
    }

    /** Plataforma circular con el Pedestal de Invocacion para el jefe final. Solo se construye una vez. */
    private static void buildLastVigil(ServerLevel level, BlockPos center) {
        if (level.getBlockState(center).is(ModBlocks.SUMMONING_PEDESTAL.get())) return;
        BlockState floor = ModBlocks.VEIL_STONE_BRICKS.get().defaultBlockState();
        BlockState ring = ModBlocks.CHISELED_SHADOW_SLATE.get().defaultBlockState();
        for (int x = -9; x <= 9; x++) {
            for (int z = -9; z <= 9; z++) {
                double d = Math.sqrt(x * x + z * z);
                if (d > 9.3) continue;
                BlockPos p = center.offset(x, -1, z);
                level.setBlockAndUpdate(p, d > 8.3 ? ring : floor);
                for (int dy = 0; dy < 6; dy++) {
                    BlockPos a = center.offset(x, dy, z);
                    if (!level.getBlockState(a).isAir()) level.setBlockAndUpdate(a, Blocks.AIR.defaultBlockState());
                }
                for (int dy = 2; dy < 8; dy++) {
                    BlockPos b = center.offset(x, -dy, z);
                    if (level.getBlockState(b).isAir() && d < 9.3 - dy) level.setBlockAndUpdate(b, ModBlocks.VEIL_STONE.get().defaultBlockState());
                }
            }
        }
        for (int i = 0; i < 6; i++) {
            double a = i * Math.PI / 3;
            BlockPos p = center.offset((int) Math.round(Math.cos(a) * 7), 0, (int) Math.round(Math.sin(a) * 7));
            level.setBlockAndUpdate(p, ModBlocks.SHADOW_SLATE_PILLAR.get().defaultBlockState());
            level.setBlockAndUpdate(p.above(), ModBlocks.SHADOW_SLATE_PILLAR.get().defaultBlockState());
            level.setBlockAndUpdate(p.above(2), ModBlocks.BRAZIER.get().defaultBlockState());
        }
        level.setBlockAndUpdate(center, ModBlocks.SUMMONING_PEDESTAL.get().defaultBlockState());
    }
}
