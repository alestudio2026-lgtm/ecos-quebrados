package com.samy.ecosquebrados.registry;

import net.minecraft.tags.BlockTags;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.crafting.Ingredient;
import net.neoforged.neoforge.common.SimpleTier;

public class ModTiers {
    /** Plata Lunar: un poco mejor que el hierro, muy encantable y letal contra lo corrupto. */
    public static final Tier SILVER = new SimpleTier(BlockTags.INCORRECT_FOR_IRON_TOOL,
            420, 7.0f, 2.5f, 22, () -> Ingredient.of(ModItems.SILVER_INGOT.get()));
}
