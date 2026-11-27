package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import net.minecraft.core.registries.Registries;
import net.minecraft.tags.TagKey;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.item.Item;
import net.minecraft.world.level.biome.Biome;
import net.minecraft.world.level.block.Block;

public class ModTags {
    public static final TagKey<Item> SILVER_WEAPONS = TagKey.create(Registries.ITEM, EcosQuebrados.id("silver_weapons"));
    public static final TagKey<Item> PURIFIERS = TagKey.create(Registries.ITEM, EcosQuebrados.id("purifiers"));
    public static final TagKey<Item> ASH_LOGS_ITEM = TagKey.create(Registries.ITEM, EcosQuebrados.id("ash_logs"));
    public static final TagKey<Block> ASH_LOGS = TagKey.create(Registries.BLOCK, EcosQuebrados.id("ash_logs"));
    public static final TagKey<EntityType<?>> CORRUPTED = TagKey.create(Registries.ENTITY_TYPE, EcosQuebrados.id("corrupted"));
    public static final TagKey<Biome> IS_WITHERED = TagKey.create(Registries.BIOME, EcosQuebrados.id("is_withered"));
}
