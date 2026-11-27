package com.samy.ecosquebrados;

import net.neoforged.neoforge.common.ModConfigSpec;

public class Config {
    private static final ModConfigSpec.Builder BUILDER = new ModConfigSpec.Builder();

    public static final ModConfigSpec.IntValue BIOME_WEIGHT = BUILDER
            .comment("Peso de la region de biomas de Ecos Quebrados en el Overworld (mayor = mas frecuente)")
            .defineInRange("biomeRegionWeight", 4, 1, 20);

    public static final ModConfigSpec.DoubleValue SILVER_BONUS_DAMAGE = BUILDER
            .comment("Multiplicador de dano de las armas de plata contra criaturas corruptas")
            .defineInRange("silverBonusMultiplier", 1.5, 1.0, 5.0);

    public static final ModConfigSpec.BooleanValue CORRUPTION_SPREADS = BUILDER
            .comment("Si el Lumen corrupto extiende la corrupcion a la piedra cercana (lento y limitado)")
            .define("corruptionSpreads", true);

    public static final ModConfigSpec.DoubleValue ECLIPSE_CHANCE = BUILDER
            .comment("Probabilidad de que una noche sea una Noche del Eclipse (0 = nunca)")
            .defineInRange("eclipseChance", 0.10, 0.0, 1.0);

    public static final ModConfigSpec.IntValue ECLIPSE_MIN_DAY = BUILDER
            .comment("Dia minimo del mundo a partir del cual pueden ocurrir eclipses")
            .defineInRange("eclipseMinDay", 5, 0, 1000);

    public static final ModConfigSpec SPEC = BUILDER.build();
}
