package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.item.DrinkItem;
import com.samy.ecosquebrados.item.LoreItem;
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
    public static final DeferredItem<ArmorItem> SILVER_HELMET = ITEMS.register("silver_helmet",
            () -> new ArmorItem(ModArmorMaterials.SILVER, ArmorItem.Type.HELMET, new Item.Properties().durability(ArmorItem.Type.HELMET.getDurability(18))));
    public static final DeferredItem<ArmorItem> SILVER_CHESTPLATE = ITEMS.register("silver_chestplate",
            () -> new ArmorItem(ModArmorMaterials.SILVER, ArmorItem.Type.CHESTPLATE, new Item.Properties().durability(ArmorItem.Type.CHESTPLATE.getDurability(18))));
    public static final DeferredItem<ArmorItem> SILVER_LEGGINGS = ITEMS.register("silver_leggings",
            () -> new ArmorItem(ModArmorMaterials.SILVER, ArmorItem.Type.LEGGINGS, new Item.Properties().durability(ArmorItem.Type.LEGGINGS.getDurability(18))));
    public static final DeferredItem<ArmorItem> SILVER_BOOTS = ITEMS.register("silver_boots",
            () -> new ArmorItem(ModArmorMaterials.SILVER, ArmorItem.Type.BOOTS, new Item.Properties().durability(ArmorItem.Type.BOOTS.getDurability(18))));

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

    // ===================== HUEVOS DE APARICION =====================
    public static final DeferredItem<Item> RAVEN_SPAWN_EGG = ITEMS.register("raven_spawn_egg",
            () -> new DeferredSpawnEggItem(ModEntities.RAVEN, 0x17161c, 0x5b4b7a, new Item.Properties()));
    public static final DeferredItem<Item> ASHEN_DEER_SPAWN_EGG = ITEMS.register("ashen_deer_spawn_egg",
            () -> new DeferredSpawnEggItem(ModEntities.ASHEN_DEER, 0x8e8a86, 0xd8d2c6, new Item.Properties()));
    public static final DeferredItem<Item> WITHERED_SPAWN_EGG = ITEMS.register("withered_spawn_egg",
            () -> new DeferredSpawnEggItem(ModEntities.WITHERED, 0x3d3a3f, 0xc23b5a, new Item.Properties()));
}
