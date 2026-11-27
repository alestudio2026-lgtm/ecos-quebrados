package com.samy.ecosquebrados.registry;

import net.minecraft.tags.BlockTags;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.crafting.Ingredient;
import net.neoforged.neoforge.common.SimpleTier;

public class ModTiers {
    /** Plata Lunar: un poco mejor que el hierro, muy encantable y letal contra lo corrupto. */
    public static final Tier SILVER = new SimpleTier(BlockTags.INCORRECT_FOR_IRON_TOOL,
            420, 7.0f, 2.5f, 22, () -> Ingredient.of(ModItems.SILVER_INGOT.get()));

    /** Lumen: cristal purificado, nivel diamante. */
    public static final Tier LUMEN = new SimpleTier(BlockTags.INCORRECT_FOR_DIAMOND_TOOL,
            1400, 8.5f, 3.0f, 18, () -> Ingredient.of(ModItems.LUMEN_SHARD.get()));

    /** Umbrio: acero de los Caballeros Huecos, entre diamante y netherita. */
    public static final Tier UMBRAL = new SimpleTier(BlockTags.INCORRECT_FOR_NETHERITE_TOOL,
            1850, 9.0f, 3.5f, 14, () -> Ingredient.of(ModItems.UMBRAL_INGOT.get()));

    /** Eclipsium: el mejor material, por encima de la netherita. */
    public static final Tier ECLIPSIUM = new SimpleTier(BlockTags.INCORRECT_FOR_NETHERITE_TOOL,
            2600, 10.5f, 5.0f, 20, () -> Ingredient.of(ModItems.ECLIPSIUM_INGOT.get()));
}
