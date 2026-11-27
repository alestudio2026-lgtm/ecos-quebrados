package com.samy.ecosquebrados.worldgen;

import com.samy.ecosquebrados.registry.ModBlocks;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.levelgen.Noises;
import net.minecraft.world.level.levelgen.SurfaceRules;

public class ModSurfaceRules {
    public static SurfaceRules.RuleSource makeRules() {
        SurfaceRules.RuleSource grass = SurfaceRules.state(Blocks.GRASS_BLOCK.defaultBlockState());
        SurfaceRules.RuleSource ashenSoil = SurfaceRules.state(ModBlocks.ASHEN_SOIL.get().defaultBlockState());
        SurfaceRules.RuleSource coarse = SurfaceRules.state(Blocks.COARSE_DIRT.defaultBlockState());
        SurfaceRules.RuleSource gravel = SurfaceRules.state(Blocks.GRAVEL.defaultBlockState());

        SurfaceRules.ConditionSource aboveWater = SurfaceRules.waterBlockCheck(-1, 0);

        SurfaceRules.RuleSource forestSurface = SurfaceRules.ifTrue(SurfaceRules.ON_FLOOR, SurfaceRules.ifTrue(aboveWater,
                SurfaceRules.sequence(
                        SurfaceRules.ifTrue(SurfaceRules.noiseCondition(Noises.SURFACE, 0.15), ashenSoil),
                        SurfaceRules.ifTrue(SurfaceRules.noiseCondition(Noises.SURFACE, -0.1), coarse),
                        grass)));

        SurfaceRules.RuleSource moorSurface = SurfaceRules.ifTrue(SurfaceRules.ON_FLOOR, SurfaceRules.ifTrue(aboveWater,
                SurfaceRules.sequence(
                        SurfaceRules.ifTrue(SurfaceRules.noiseCondition(Noises.SURFACE, 0.35), gravel),
                        SurfaceRules.ifTrue(SurfaceRules.noiseCondition(Noises.SURFACE, 0.2), coarse),
                        grass)));

        return SurfaceRules.sequence(
                SurfaceRules.ifTrue(SurfaceRules.isBiome(ModBiomes.WITHERED_FOREST), forestSurface),
                SurfaceRules.ifTrue(SurfaceRules.isBiome(ModBiomes.FALLEN_MOOR), moorSurface));
    }
}
