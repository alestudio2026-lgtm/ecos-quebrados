package com.samy.ecosquebrados.worldgen;

import com.mojang.datafixers.util.Pair;
import net.minecraft.core.Registry;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.world.level.biome.Biome;
import net.minecraft.world.level.biome.Biomes;
import net.minecraft.world.level.biome.Climate;
import terrablender.api.Region;
import terrablender.api.RegionType;

import java.util.function.Consumer;

/** Region de TerraBlender: donde aparecen los biomas de Ecos Quebrados en el Overworld. */
public class ModRegion extends Region {
    public ModRegion(ResourceLocation name, int weight) {
        super(name, RegionType.OVERWORLD, weight);
    }

    @Override
    public void addBiomes(Registry<Biome> registry, Consumer<Pair<Climate.ParameterPoint, ResourceKey<Biome>>> mapper) {
        this.addModifiedVanillaOverworldBiomes(mapper, builder -> {
            builder.replaceBiome(Biomes.DARK_FOREST, ModBiomes.WITHERED_FOREST);
            builder.replaceBiome(Biomes.FOREST, ModBiomes.WITHERED_FOREST);
            builder.replaceBiome(Biomes.OLD_GROWTH_SPRUCE_TAIGA, ModBiomes.WITHERED_FOREST);
            builder.replaceBiome(Biomes.PLAINS, ModBiomes.FALLEN_MOOR);
            builder.replaceBiome(Biomes.WINDSWEPT_HILLS, ModBiomes.FALLEN_MOOR);
            builder.replaceBiome(Biomes.DRIPSTONE_CAVES, ModBiomes.CRYSTAL_HOLLOWS);
            builder.replaceBiome(Biomes.LUSH_CAVES, ModBiomes.CRYSTAL_HOLLOWS);
        });
    }
}
