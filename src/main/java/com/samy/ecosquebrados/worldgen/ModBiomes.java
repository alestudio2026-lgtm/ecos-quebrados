package com.samy.ecosquebrados.worldgen;

import com.samy.ecosquebrados.EcosQuebrados;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.world.level.biome.Biome;
import net.minecraft.world.level.levelgen.feature.ConfiguredFeature;

public class ModBiomes {
    public static final ResourceKey<Biome> WITHERED_FOREST = ResourceKey.create(Registries.BIOME, EcosQuebrados.id("withered_forest"));
    public static final ResourceKey<Biome> FALLEN_MOOR = ResourceKey.create(Registries.BIOME, EcosQuebrados.id("fallen_moor"));

    public static final ResourceKey<Biome> CRYSTAL_HOLLOWS = ResourceKey.create(Registries.BIOME, EcosQuebrados.id("crystal_hollows"));
    public static final ResourceKey<Biome> SHATTERED_VEIL = ResourceKey.create(Registries.BIOME, EcosQuebrados.id("shattered_veil"));

    public static final ResourceKey<ConfiguredFeature<?, ?>> ASH_TREE = ResourceKey.create(Registries.CONFIGURED_FEATURE, EcosQuebrados.id("ash_tree"));
}
