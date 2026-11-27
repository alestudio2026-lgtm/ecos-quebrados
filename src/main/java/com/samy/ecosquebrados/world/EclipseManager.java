package com.samy.ecosquebrados.world;

import com.mojang.brigadier.CommandDispatcher;
import com.samy.ecosquebrados.Config;
import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.network.EclipsePayload;
import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.ChatFormatting;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.commands.Commands;
import net.minecraft.core.BlockPos;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.MobSpawnType;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.levelgen.Heightmap;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.event.RegisterCommandsEvent;
import net.neoforged.neoforge.event.entity.player.PlayerEvent;
import net.neoforged.neoforge.event.tick.LevelTickEvent;
import net.neoforged.neoforge.network.PacketDistributor;

/**
 * La Noche del Eclipse: algunas noches la luna se tine de carmesi. Aparecen mas criaturas corruptas,
 * Sombras Errantes y, a veces, un Heraldo del Eclipse.
 */
@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.GAME)
public class EclipseManager {

    public static boolean isActive(ServerLevel level) {
        return EclipseData.get(level.getServer().overworld()).active;
    }

    public static void setActive(ServerLevel overworld, boolean on) {
        EclipseData d = EclipseData.get(overworld);
        if (d.active == on) return;
        d.active = on;
        d.setDirty();
        PacketDistributor.sendToAllPlayers(new EclipsePayload(on));
        Component msg = Component.translatable(on ? "message.ecosquebrados.eclipse_start" : "message.ecosquebrados.eclipse_end")
                .withStyle(on ? ChatFormatting.RED : ChatFormatting.GRAY, ChatFormatting.ITALIC);
        for (ServerPlayer p : overworld.getServer().getPlayerList().getPlayers()) {
            p.sendSystemMessage(msg);
            if (on) p.playNotifySound(SoundEvents.WITHER_SPAWN, SoundSource.AMBIENT, 0.5f, 0.5f);
        }
    }

    @SubscribeEvent
    public static void onLevelTick(LevelTickEvent.Post event) {
        if (!(event.getLevel() instanceof ServerLevel level) || level.dimension() != Level.OVERWORLD) return;
        long time = level.getDayTime() % 24000L;
        long day = level.getDayTime() / 24000L;
        EclipseData data = EclipseData.get(level);
        if (time == 13000 && data.lastRolledDay != day) {
            data.lastRolledDay = day;
            data.setDirty();
            if (day >= Config.ECLIPSE_MIN_DAY.get() && level.random.nextDouble() < Config.ECLIPSE_CHANCE.get()) {
                setActive(level, true);
            }
        }
        if (data.active && (time < 12500 || time >= 23500)) {
            setActive(level, false);
        }
        if (data.active && level.getGameTime() % 200 == 0) {
            for (ServerPlayer p : level.players()) {
                if (p.isSpectator() || p.isCreative()) continue;
                spawnNear(level, p, level.random.nextBoolean() ? ModEntities.WITHERED.get() : ModEntities.SHADOW_WANDERER.get(), 1 + level.random.nextInt(2));
                if (level.random.nextInt(12) == 0 && level.getEntitiesOfClass(com.samy.ecosquebrados.entity.EclipseHeraldEntity.class,
                        p.getBoundingBox().inflate(96)).isEmpty()) {
                    spawnNear(level, p, ModEntities.ECLIPSE_HERALD.get(), 1);
                }
            }
        }
    }

    private static void spawnNear(ServerLevel level, ServerPlayer p, EntityType<? extends Mob> type, int count) {
        for (int i = 0; i < count; i++) {
            double a = level.random.nextDouble() * Math.PI * 2;
            int r = 18 + level.random.nextInt(14);
            int x = (int) (p.getX() + Math.cos(a) * r), z = (int) (p.getZ() + Math.sin(a) * r);
            int y = level.getHeight(Heightmap.Types.MOTION_BLOCKING_NO_LEAVES, x, z);
            BlockPos pos = new BlockPos(x, y, z);
            if (!level.isLoaded(pos) || level.getMaxLocalRawBrightness(pos) > 8) continue;
            Mob mob = type.create(level);
            if (mob == null) continue;
            mob.moveTo(x + 0.5, y, z + 0.5, level.random.nextFloat() * 360, 0);
            if (!level.noCollision(mob)) continue;
            mob.finalizeSpawn(level, level.getCurrentDifficultyAt(pos), MobSpawnType.EVENT, null);
            level.addFreshEntity(mob);
        }
    }

    @SubscribeEvent
    public static void onLogin(PlayerEvent.PlayerLoggedInEvent event) {
        if (event.getEntity() instanceof ServerPlayer sp) {
            PacketDistributor.sendToPlayer(sp, new EclipsePayload(isActive(sp.serverLevel())));
        }
    }

    @SubscribeEvent
    public static void onCommands(RegisterCommandsEvent event) {
        CommandDispatcher<CommandSourceStack> d = event.getDispatcher();
        d.register(Commands.literal("ecosquebrados").requires(s -> s.hasPermission(2))
                .then(Commands.literal("eclipse")
                        .then(Commands.literal("start").executes(c -> {
                            setActive(c.getSource().getServer().overworld(), true);
                            return 1;
                        }))
                        .then(Commands.literal("stop").executes(c -> {
                            setActive(c.getSource().getServer().overworld(), false);
                            return 1;
                        }))));
    }
}
