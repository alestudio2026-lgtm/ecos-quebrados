package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.item.DrinkItem;
import com.samy.ecosquebrados.item.*;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.food.FoodProperties;
import net.minecraft.world.item.*;
import net.neoforged.neoforge.common.DeferredSpawnEggItem;
import net.neoforged.neoforge.registries.DeferredItem;
import net.neoforged.neoforge.registries.DeferredRegister;

public class ModItems {
    public static final DeferredRegister.Items ITEMS = DeferredRegister.createItems(EcosQuebrados.MODID);

    // ===================== MATERIALES =====================
    public static final DeferredItem<Item> RAW_SILVER = ITEMS.registerSimpleItem("raw_silver");
    public static final DeferredItem<Item> SILVER_INGOT = ITEMS.registerSimpleItem("silver_ingot");
    public static final DeferredItem<Item> SILVER_NUGGET = ITEMS.registerSimpleItem("silver_nugget");
    public static final DeferredItem<Item> ASH_DUST = ITEMS.registerSimpleItem("ash_dust");
    public static final DeferredItem<Item> RAVEN_FEATHER = ITEMS.registerSimpleItem("raven_feather");
    public static final DeferredItem<Item> CORRUPTED_SHARD = ITEMS.register("corrupted_shard",
            () -> new LoreItem(new Item.Properties().rarity(Rarity.UNCOMMON), "corrupted_shard"));
    public static final DeferredItem<Item> DEER_ANTLER = ITEMS.registerSimpleItem("deer_antler");

    // ===================== HERRAMIENTAS DE PLATA =====================
    public static final DeferredItem<SwordItem> SILVER_SWORD = ITEMS.register("silver_sword",
            () -> new SwordItem(ModTiers.SILVER, new Item.Properties().attributes(SwordItem.createAttributes(ModTiers.SILVER, 3, -2.4f))));
    public static final DeferredItem<PickaxeItem> SILVER_PICKAXE = ITEMS.register("silver_pickaxe",
            () -> new PickaxeItem(ModTiers.SILVER, new Item.Properties().attributes(DiggerItem.createAttributes(ModTiers.SILVER, 1.0f, -2.8f))));
    public static final DeferredItem<AxeItem> SILVER_AXE = ITEMS.register("silver_axe",
            () -> new AxeItem(ModTiers.SILVER, new Item.Properties().attributes(DiggerItem.createAttributes(ModTiers.SILVER, 6.0f, -3.1f))));
    public static final DeferredItem<ShovelItem> SILVER_SHOVEL = ITEMS.register("silver_shovel",
            () -> new ShovelItem(ModTiers.SILVER, new Item.Properties().attributes(DiggerItem.createAttributes(ModTiers.SILVER, 1.5f, -3.0f))));
    public static final DeferredItem<HoeItem> SILVER_HOE = ITEMS.register("silver_hoe",
            () -> new HoeItem(ModTiers.SILVER, new Item.Properties().attributes(DiggerItem.createAttributes(ModTiers.SILVER, -2.0f, -1.0f))));

    // ===================== ARMADURA DE PLATA =====================
    public static final DeferredItem<GeoArmorPieceItem> SILVER_HELMET = ITEMS.register("silver_helmet",
            () -> new GeoArmorPieceItem(ModArmorMaterials.SILVER, ArmorItem.Type.HELMET, new Item.Properties().durability(ArmorItem.Type.HELMET.getDurability(18)), "silver_armor"));
    public static final DeferredItem<GeoArmorPieceItem> SILVER_CHESTPLATE = ITEMS.register("silver_chestplate",
            () -> new GeoArmorPieceItem(ModArmorMaterials.SILVER, ArmorItem.Type.CHESTPLATE, new Item.Properties().durability(ArmorItem.Type.CHESTPLATE.getDurability(18)), "silver_armor"));
    public static final DeferredItem<GeoArmorPieceItem> SILVER_LEGGINGS = ITEMS.register("silver_leggings",
            () -> new GeoArmorPieceItem(ModArmorMaterials.SILVER, ArmorItem.Type.LEGGINGS, new Item.Properties().durability(ArmorItem.Type.LEGGINGS.getDurability(18)), "silver_armor"));
    public static final DeferredItem<GeoArmorPieceItem> SILVER_BOOTS = ITEMS.register("silver_boots",
            () -> new GeoArmorPieceItem(ModArmorMaterials.SILVER, ArmorItem.Type.BOOTS, new Item.Properties().durability(ArmorItem.Type.BOOTS.getDurability(18)), "silver_armor"));

    // ===================== COMIDA Y BEBIDA =====================
    public static final DeferredItem<Item> ASH_BERRIES = ITEMS.register("ash_berries",
            () -> new ItemNameBlockItem(ModBlocks.ASH_BERRY_BUSH.get(), new Item.Properties()
                    .food(new FoodProperties.Builder().nutrition(2).saturationModifier(0.2f).fast().build())));
    public static final DeferredItem<Item> VIGIL_BREAD = ITEMS.register("vigil_bread",
            () -> new Item(new Item.Properties().food(new FoodProperties.Builder().nutrition(7).saturationModifier(0.8f).build())));
    public static final DeferredItem<Item> RAW_VENISON = ITEMS.register("raw_venison",
            () -> new Item(new Item.Properties().food(new FoodProperties.Builder().nutrition(3).saturationModifier(0.3f).build())));
    public static final DeferredItem<Item> COOKED_VENISON = ITEMS.register("cooked_venison",
            () -> new Item(new Item.Properties().food(new FoodProperties.Builder().nutrition(8).saturationModifier(0.85f).build())));
    public static final DeferredItem<Item> ASH_BERRY_PIE = ITEMS.register("ash_berry_pie",
            () -> new Item(new Item.Properties().food(new FoodProperties.Builder().nutrition(8).saturationModifier(0.4f)
                    .effect(() -> new MobEffectInstance(MobEffects.NIGHT_VISION, 600, 0), 0.5f).build())));
    public static final DeferredItem<Item> VENISON_STEW = ITEMS.register("venison_stew",
            () -> new Item(new Item.Properties().stacksTo(1).food(new FoodProperties.Builder().nutrition(10).saturationModifier(0.9f)
                    .usingConvertsTo(Items.BOWL).build())));
    public static final DeferredItem<Item> ECHO_FLOWER_TEA = ITEMS.register("echo_flower_tea",
            () -> new DrinkItem(new Item.Properties().stacksTo(16).food(new FoodProperties.Builder().nutrition(1).saturationModifier(0.2f).alwaysEdible()
                    .effect(() -> new MobEffectInstance(MobEffects.REGENERATION, 100, 0), 1.0f).build()), true));
    public static final DeferredItem<Item> ASHEN_WINE = ITEMS.register("ashen_wine",
            () -> new DrinkItem(new Item.Properties().stacksTo(16).food(new FoodProperties.Builder().nutrition(2).saturationModifier(0.3f).alwaysEdible()
                    .effect(() -> new MobEffectInstance(MobEffects.DAMAGE_BOOST, 900, 0), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.CONFUSION, 200, 0), 0.6f).build()), false));


    // ===================== FASE 2: LUMEN =====================
    public static final DeferredItem<Item> CORRUPTED_LUMEN_SHARD = ITEMS.register("corrupted_lumen_shard",
            () -> new LoreItem(new Item.Properties(), "corrupted_lumen_shard"));
    public static final DeferredItem<Item> LUMEN_SHARD = ITEMS.register("lumen_shard",
            () -> new LoreItem(new Item.Properties().rarity(Rarity.UNCOMMON), "lumen_shard"));
    public static final DeferredItem<SwordItem> LUMEN_SWORD = sword("lumen", ModTiers.LUMEN, 3, -2.4f);
    public static final DeferredItem<PickaxeItem> LUMEN_PICKAXE = pickaxe("lumen", ModTiers.LUMEN);
    public static final DeferredItem<AxeItem> LUMEN_AXE = axe("lumen", ModTiers.LUMEN, 5.0f, -3.0f);
    public static final DeferredItem<ShovelItem> LUMEN_SHOVEL = shovel("lumen", ModTiers.LUMEN);
    public static final DeferredItem<HoeItem> LUMEN_HOE = hoe("lumen", ModTiers.LUMEN);
    public static final DeferredItem<GeoArmorPieceItem> LUMEN_HELMET = armor("lumen", ModArmorMaterials.LUMEN, ArmorItem.Type.HELMET, 33);
    public static final DeferredItem<GeoArmorPieceItem> LUMEN_CHESTPLATE = armor("lumen", ModArmorMaterials.LUMEN, ArmorItem.Type.CHESTPLATE, 33);
    public static final DeferredItem<GeoArmorPieceItem> LUMEN_LEGGINGS = armor("lumen", ModArmorMaterials.LUMEN, ArmorItem.Type.LEGGINGS, 33);
    public static final DeferredItem<GeoArmorPieceItem> LUMEN_BOOTS = armor("lumen", ModArmorMaterials.LUMEN, ArmorItem.Type.BOOTS, 33);
    public static final DeferredItem<Item> LUMEN_STAFF = ITEMS.register("lumen_staff",
            () -> new LumenStaffItem(new Item.Properties().durability(320).rarity(Rarity.RARE)));
    public static final DeferredItem<Item> LUMEN_FRUIT = ITEMS.register("lumen_fruit",
            () -> new LumenFruitItem(new Item.Properties().food(new FoodProperties.Builder().nutrition(4).saturationModifier(0.6f).alwaysEdible().build())));
    public static final DeferredItem<Item> UMBRAL_MUSHROOM_STEW = ITEMS.register("umbral_mushroom_stew",
            () -> new Item(new Item.Properties().stacksTo(1).food(new FoodProperties.Builder().nutrition(7).saturationModifier(0.7f)
                    .effect(() -> new MobEffectInstance(MobEffects.NIGHT_VISION, 2400, 0), 1.0f).usingConvertsTo(Items.BOWL).build())));

    // ===================== FASE 3 =====================
    public static final DeferredItem<Item> HOLLOW_STEEL = ITEMS.registerSimpleItem("hollow_steel");
    public static final DeferredItem<Item> SHADOW_ESSENCE = ITEMS.register("shadow_essence",
            () -> new LoreItem(new Item.Properties().rarity(Rarity.UNCOMMON), "shadow_essence"));
    public static final DeferredItem<Item> UMBRAL_INGOT = ITEMS.registerSimpleItem("umbral_ingot");
    public static final DeferredItem<SwordItem> UMBRAL_SWORD = sword("umbral", ModTiers.UMBRAL, 3, -2.4f);
    public static final DeferredItem<PickaxeItem> UMBRAL_PICKAXE = pickaxe("umbral", ModTiers.UMBRAL);
    public static final DeferredItem<AxeItem> UMBRAL_AXE = axe("umbral", ModTiers.UMBRAL, 5.0f, -3.0f);
    public static final DeferredItem<ShovelItem> UMBRAL_SHOVEL = shovel("umbral", ModTiers.UMBRAL);
    public static final DeferredItem<HoeItem> UMBRAL_HOE = hoe("umbral", ModTiers.UMBRAL);
    public static final DeferredItem<GeoArmorPieceItem> UMBRAL_HELMET = armor("umbral", ModArmorMaterials.UMBRAL, ArmorItem.Type.HELMET, 35);
    public static final DeferredItem<GeoArmorPieceItem> UMBRAL_CHESTPLATE = armor("umbral", ModArmorMaterials.UMBRAL, ArmorItem.Type.CHESTPLATE, 35);
    public static final DeferredItem<GeoArmorPieceItem> UMBRAL_LEGGINGS = armor("umbral", ModArmorMaterials.UMBRAL, ArmorItem.Type.LEGGINGS, 35);
    public static final DeferredItem<GeoArmorPieceItem> UMBRAL_BOOTS = armor("umbral", ModArmorMaterials.UMBRAL, ArmorItem.Type.BOOTS, 35);
    public static final DeferredItem<Item> COLOSSUS_CORE = ITEMS.register("colossus_core",
            () -> new LoreItem(new Item.Properties().rarity(Rarity.EPIC).fireResistant(), "colossus_core"));
    public static final DeferredItem<Item> CRYSTAL_HEART = ITEMS.register("crystal_heart",
            () -> new LoreItem(new Item.Properties().rarity(Rarity.RARE).stacksTo(1), "crystal_heart"));
    public static final DeferredItem<Item> ASH_SCYTHE = ITEMS.register("ash_scythe",
            () -> new AshScytheItem(ModTiers.UMBRAL, new Item.Properties().rarity(Rarity.RARE)
                    .attributes(SwordItem.createAttributes(ModTiers.UMBRAL, 5, -2.9f))));
    public static final DeferredItem<Item> VIGIL_BOW = ITEMS.register("vigil_bow",
            () -> new VigilBowItem(new Item.Properties().durability(640).rarity(Rarity.RARE)));
    public static final DeferredItem<Item> SILVER_GOLEM_CORE = ITEMS.register("silver_golem_core",
            () -> new SilverGolemCoreItem(new Item.Properties().stacksTo(1).rarity(Rarity.UNCOMMON)));
    public static final DeferredItem<Item> WISP_LANTERN = ITEMS.register("wisp_lantern",
            () -> new WispLanternItem(new Item.Properties().stacksTo(1).rarity(Rarity.UNCOMMON)));

    // ===================== FASE 4 =====================
    public static final DeferredItem<Item> ASH_CROWN = ITEMS.register("ash_crown",
            () -> new LoreItem(new Item.Properties().rarity(Rarity.EPIC).stacksTo(1), "ash_crown"));
    public static final DeferredItem<Item> VEIL_KEY = ITEMS.register("veil_key",
            () -> new VeilKeyItem(new Item.Properties().rarity(Rarity.EPIC).stacksTo(1).fireResistant()));
    public static final DeferredItem<Item> RAW_ECLIPSIUM = ITEMS.registerSimpleItem("raw_eclipsium");
    public static final DeferredItem<Item> ECLIPSIUM_INGOT = ITEMS.register("eclipsium_ingot",
            () -> new Item(new Item.Properties().rarity(Rarity.RARE).fireResistant()));
    public static final DeferredItem<SwordItem> ECLIPSIUM_SWORD = sword("eclipsium", ModTiers.ECLIPSIUM, 3, -2.4f);
    public static final DeferredItem<PickaxeItem> ECLIPSIUM_PICKAXE = pickaxe("eclipsium", ModTiers.ECLIPSIUM);
    public static final DeferredItem<AxeItem> ECLIPSIUM_AXE = axe("eclipsium", ModTiers.ECLIPSIUM, 5.0f, -3.0f);
    public static final DeferredItem<ShovelItem> ECLIPSIUM_SHOVEL = shovel("eclipsium", ModTiers.ECLIPSIUM);
    public static final DeferredItem<HoeItem> ECLIPSIUM_HOE = hoe("eclipsium", ModTiers.ECLIPSIUM);
    public static final DeferredItem<GeoArmorPieceItem> ECLIPSIUM_HELMET = armor("eclipsium", ModArmorMaterials.ECLIPSIUM, ArmorItem.Type.HELMET, 40);
    public static final DeferredItem<GeoArmorPieceItem> ECLIPSIUM_CHESTPLATE = armor("eclipsium", ModArmorMaterials.ECLIPSIUM, ArmorItem.Type.CHESTPLATE, 40);
    public static final DeferredItem<GeoArmorPieceItem> ECLIPSIUM_LEGGINGS = armor("eclipsium", ModArmorMaterials.ECLIPSIUM, ArmorItem.Type.LEGGINGS, 40);
    public static final DeferredItem<GeoArmorPieceItem> ECLIPSIUM_BOOTS = armor("eclipsium", ModArmorMaterials.ECLIPSIUM, ArmorItem.Type.BOOTS, 40);
    public static final DeferredItem<Item> HAMMER_OF_THE_FALLEN = ITEMS.register("hammer_of_the_fallen",
            () -> new FallenHammerItem(ModTiers.UMBRAL, new Item.Properties().rarity(Rarity.EPIC)
                    .attributes(SwordItem.createAttributes(ModTiers.UMBRAL, 8, -3.3f))));
    public static final DeferredItem<Item> ECHO_DAGGER = ITEMS.register("echo_dagger",
            () -> new EchoDaggerItem(ModTiers.ECLIPSIUM, new Item.Properties().rarity(Rarity.EPIC)
                    .attributes(SwordItem.createAttributes(ModTiers.ECLIPSIUM, 1, -1.6f))));
    public static final DeferredItem<Item> ECLIPSE_ELIXIR = ITEMS.register("eclipse_elixir",
            () -> new DrinkItem(new Item.Properties().stacksTo(8).rarity(Rarity.RARE).food(new FoodProperties.Builder().nutrition(2).saturationModifier(0.5f).alwaysEdible()
                    .effect(() -> new MobEffectInstance(MobEffects.SLOW_FALLING, 1200, 0), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.JUMP, 1200, 2), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.DAMAGE_RESISTANCE, 1200, 0), 1.0f)
                    .effect(() -> new MobEffectInstance(MobEffects.NIGHT_VISION, 1200, 0), 1.0f).build()), false));
    public static final DeferredItem<Item> ECHO_OF_LUMEN = ITEMS.register("echo_of_lumen",
            () -> new LoreItem(new Item.Properties().rarity(Rarity.EPIC).stacksTo(1).fireResistant(), "echo_of_lumen"));
    public static final DeferredItem<Item> PRIMORDIAL_STAR = ITEMS.register("primordial_star",
            () -> new PrimordialStarItem(new Item.Properties().rarity(Rarity.EPIC).stacksTo(1).fireResistant()));

    // ===================== HUEVOS DE APARICION =====================
    public static final DeferredItem<Item> RAVEN_SPAWN_EGG = ITEMS.register("raven_spawn_egg",
            () -> new DeferredSpawnEggItem(ModEntities.RAVEN, 0x17161c, 0x5b4b7a, new Item.Properties()));
    public static final DeferredItem<Item> ASHEN_DEER_SPAWN_EGG = ITEMS.register("ashen_deer_spawn_egg",
            () -> new DeferredSpawnEggItem(ModEntities.ASHEN_DEER, 0x8e8a86, 0xd8d2c6, new Item.Properties()));
    public static final DeferredItem<Item> WITHERED_SPAWN_EGG = ITEMS.register("withered_spawn_egg",
            () -> new DeferredSpawnEggItem(ModEntities.WITHERED, 0x3d3a3f, 0xc23b5a, new Item.Properties()));

    public static final DeferredItem<Item> CRYSTAL_FOX_SPAWN_EGG = egg("crystal_fox", ModEntities.CRYSTAL_FOX, 0x9b7ae0, 0xe6dcff);
    public static final DeferredItem<Item> CRYSTAL_STALKER_SPAWN_EGG = egg("crystal_stalker", ModEntities.CRYSTAL_STALKER, 0x4a0f22, 0xe0607c);
    public static final DeferredItem<Item> QUARTZ_SPIDER_SPAWN_EGG = egg("quartz_spider", ModEntities.QUARTZ_SPIDER, 0xd8d2c6, 0x7a1a36);
    public static final DeferredItem<Item> HOLLOW_KNIGHT_SPAWN_EGG = egg("hollow_knight", ModEntities.HOLLOW_KNIGHT, 0x3a3a44, 0x8d96a6);
    public static final DeferredItem<Item> GARGOYLE_SPAWN_EGG = egg("gargoyle", ModEntities.GARGOYLE, 0x2d2d35, 0xc23b5a);
    public static final DeferredItem<Item> SHADOW_WANDERER_SPAWN_EGG = egg("shadow_wanderer", ModEntities.SHADOW_WANDERER, 0x0d0b14, 0x5b4b9a);
    public static final DeferredItem<Item> ECLIPSE_HERALD_SPAWN_EGG = egg("eclipse_herald", ModEntities.ECLIPSE_HERALD, 0x1d1830, 0xc23b5a);
    public static final DeferredItem<Item> FRACTURED_COLOSSUS_SPAWN_EGG = egg("fractured_colossus", ModEntities.FRACTURED_COLOSSUS, 0x6e6878, 0x9b7ae0);
    public static final DeferredItem<Item> SILVER_GOLEM_SPAWN_EGG = egg("silver_golem", ModEntities.SILVER_GOLEM, 0xc3cad6, 0x5b4b9a);
    public static final DeferredItem<Item> WISP_SPAWN_EGG = egg("wisp", ModEntities.WISP, 0x6ab0ff, 0xe6f4ff);
    public static final DeferredItem<Item> HERMIT_SPAWN_EGG = egg("hermit", ModEntities.HERMIT, 0x4a3a2a, 0x8a7a5a);
    public static final DeferredItem<Item> ASH_QUEEN_SPAWN_EGG = egg("ash_queen", ModEntities.ASH_QUEEN, 0xb8b2aa, 0x7a1a36);
    public static final DeferredItem<Item> FIRST_ECHO_SPAWN_EGG = egg("first_echo", ModEntities.FIRST_ECHO, 0x120d1e, 0xb89cff);

    // ---------------------------------------------------------------
    private static DeferredItem<Item> egg(String name, java.util.function.Supplier<? extends net.minecraft.world.entity.EntityType<? extends net.minecraft.world.entity.Mob>> type, int a, int b) {
        return ITEMS.register(name + "_spawn_egg", () -> new DeferredSpawnEggItem(type, a, b, new Item.Properties()));
    }

    private static DeferredItem<SwordItem> sword(String mat, Tier tier, int dmg, float speed) {
        return ITEMS.register(mat + "_sword", () -> new SwordItem(tier, props(mat).attributes(SwordItem.createAttributes(tier, dmg, speed))));
    }

    private static DeferredItem<PickaxeItem> pickaxe(String mat, Tier tier) {
        return ITEMS.register(mat + "_pickaxe", () -> new PickaxeItem(tier, props(mat).attributes(DiggerItem.createAttributes(tier, 1.0f, -2.8f))));
    }

    private static DeferredItem<AxeItem> axe(String mat, Tier tier, float dmg, float speed) {
        return ITEMS.register(mat + "_axe", () -> new AxeItem(tier, props(mat).attributes(DiggerItem.createAttributes(tier, dmg, speed))));
    }

    private static DeferredItem<ShovelItem> shovel(String mat, Tier tier) {
        return ITEMS.register(mat + "_shovel", () -> new ShovelItem(tier, props(mat).attributes(DiggerItem.createAttributes(tier, 1.5f, -3.0f))));
    }

    private static DeferredItem<HoeItem> hoe(String mat, Tier tier) {
        return ITEMS.register(mat + "_hoe", () -> new HoeItem(tier, props(mat).attributes(DiggerItem.createAttributes(tier, -3.0f, 0.0f))));
    }

    private static DeferredItem<GeoArmorPieceItem> armor(String mat, net.minecraft.core.Holder<ArmorMaterial> material, ArmorItem.Type type, int factor) {
        String piece = switch (type) {
            case HELMET -> "helmet";
            case CHESTPLATE -> "chestplate";
            case LEGGINGS -> "leggings";
            default -> "boots";
        };
        return ITEMS.register(mat + "_" + piece, () -> new GeoArmorPieceItem(material, type, props(mat).durability(type.getDurability(factor)), mat + "_armor"));
    }

    private static Item.Properties props(String mat) {
        Item.Properties p = new Item.Properties();
        if (!mat.equals("lumen")) p = p.fireResistant();
        return mat.equals("eclipsium") ? p.rarity(Rarity.EPIC) : (mat.equals("umbral") ? p.rarity(Rarity.RARE) : p);
    }
}
