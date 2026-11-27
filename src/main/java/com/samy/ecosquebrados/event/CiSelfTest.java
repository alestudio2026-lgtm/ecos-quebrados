package com.samy.ecosquebrados.event;

import com.samy.ecosquebrados.EcosQuebrados;
import net.minecraft.commands.CommandSourceStack;
import net.minecraft.server.MinecraftServer;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.event.server.ServerStartedEvent;
import net.neoforged.neoforge.event.tick.ServerTickEvent;

import java.util.List;

/**
 * Autoprueba usada SOLO en GitHub Actions (propiedad -Decosquebrados.selftest=true).
 * Ejecuta comandos de validacion y apaga el servidor. En un juego normal no hace nada.
 */
@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.GAME)
public class CiSelfTest {
    private static final boolean ENABLED = Boolean.getBoolean("ecosquebrados.selftest");
    private static int ticks = -1;

    private static final List<String> COMMANDS = List.of(
            "locate biome ecosquebrados:withered_forest",
            "locate biome ecosquebrados:fallen_moor",
            "forceload add 0 0",
            "place feature ecosquebrados:ash_tree 0 ~ 0",
            "place feature ecosquebrados:ash_tree_dead 8 ~ 8",
            "place feature ecosquebrados:ash_tree_tall 16 ~ 0",
            "place feature ecosquebrados:withered_forest_trees 4 ~ 12",
            "place feature ecosquebrados:moor_boulder 12 ~ 12",
            "place feature ecosquebrados:patch_withered_grass 2 ~ 2",
            "place feature ecosquebrados:patch_echo_flower 2 ~ 2",
            "place feature ecosquebrados:patch_ash_berry_bush 2 ~ 2",
            "locate biome ecosquebrados:crystal_hollows",
            "locate structure ecosquebrados:watchtower",
            "locate structure ecosquebrados:lumen_shrine",
            "locate structure ecosquebrados:fallen_citadel",
            "place feature ecosquebrados:corrupted_stone_blob 0 40 0",
            "place feature ecosquebrados:patch_lumen_clusters 0 ~ 0",
            "place template ecosquebrados:watchtower 40 ~ 40",
            "place template ecosquebrados:lumen_shrine 60 ~ 40",
            "place template ecosquebrados:fallen_citadel 80 ~ 40",
            "summon ecosquebrados:crystal_fox 0 120 0",
            "summon ecosquebrados:crystal_stalker 0 120 0",
            "summon ecosquebrados:quartz_spider 0 120 0",
            "summon ecosquebrados:hollow_knight 0 120 0",
            "summon ecosquebrados:gargoyle 0 120 0",
            "summon ecosquebrados:shadow_wanderer 0 120 0",
            "summon ecosquebrados:eclipse_herald 0 120 0",
            "summon ecosquebrados:fractured_colossus 0 120 0",
            "summon ecosquebrados:silver_golem 0 120 0",
            "summon ecosquebrados:wisp 0 120 0",
            "summon ecosquebrados:hermit 0 120 0",
            "summon ecosquebrados:ash_queen 0 120 0",
            "summon ecosquebrados:first_echo 0 120 0",
            "summon ecosquebrados:lumen_bolt 0 120 0",
            "ecosquebrados eclipse start",
            "ecosquebrados eclipse stop",
            "execute in ecosquebrados:veil run forceload add 0 0",
            "execute in ecosquebrados:veil run place feature ecosquebrados:ore_eclipsium 0 40 0",
            "loot spawn 0 100 0 loot ecosquebrados:chests/watchtower",
            "loot spawn 0 100 0 loot ecosquebrados:chests/fallen_citadel",
            "loot spawn 0 100 0 loot ecosquebrados:entities/fractured_colossus",
            "loot spawn 0 100 0 loot ecosquebrados:entities/first_echo",
            "summon ecosquebrados:raven 0 120 0",
            "summon ecosquebrados:ashen_deer 2 120 2",
            "summon ecosquebrados:withered 4 120 4",
            "give @a ecosquebrados:silver_sword",
            "loot spawn 0 100 0 loot ecosquebrados:entities/withered",
            "loot spawn 0 100 0 loot ecosquebrados:entities/ashen_deer",
            "loot spawn 0 100 0 loot ecosquebrados:entities/raven",
            "loot spawn 0 100 0 loot ecosquebrados:blocks/ash_leaves",
            "loot spawn 0 100 0 loot ecosquebrados:blocks/silver_ore"
    );

    @SubscribeEvent
    public static void onStarted(ServerStartedEvent event) {
        if (!ENABLED) return;
        MinecraftServer server = event.getServer();
        CommandSourceStack src = server.createCommandSourceStack().withPermission(4);
        EcosQuebrados.LOGGER.info("[SELFTEST] Inicio. Recetas cargadas del mod: {}",
                server.getRecipeManager().getRecipes().stream().filter(r -> r.id().getNamespace().equals(EcosQuebrados.MODID)).count());
        for (String cmd : COMMANDS) {
            EcosQuebrados.LOGGER.info("[SELFTEST] > {}", cmd);
            try {
                server.getCommands().performPrefixedCommand(src, cmd);
            } catch (Exception e) {
                EcosQuebrados.LOGGER.error("[SELFTEST] FALLO en '{}'", cmd, e);
            }
        }
        ticks = 300;
    }

    @SubscribeEvent
    public static void onTick(ServerTickEvent.Post event) {
        if (!ENABLED || ticks < 0) return;
        if (--ticks == 0) {
            EcosQuebrados.LOGGER.info("[SELFTEST] Completado. Apagando servidor.");
            event.getServer().halt(false);
        }
    }
}
