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

    public static final ModConfigSpec SPEC = BUILDER.build();
}
