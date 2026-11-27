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
        ticks = 200;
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
