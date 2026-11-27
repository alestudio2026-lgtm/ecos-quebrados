package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import net.minecraft.Util;
import net.minecraft.core.registries.Registries;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.item.ArmorItem;
import net.minecraft.world.item.ArmorMaterial;
import net.minecraft.world.item.crafting.Ingredient;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredRegister;

import java.util.EnumMap;
import java.util.List;

public class ModArmorMaterials {
    public static final DeferredRegister<ArmorMaterial> ARMOR_MATERIALS = DeferredRegister.create(Registries.ARMOR_MATERIAL, EcosQuebrados.MODID);

    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> SILVER = ARMOR_MATERIALS.register("silver",
            () -> new ArmorMaterial(
                    Util.make(new EnumMap<>(ArmorItem.Type.class), map -> {
                        map.put(ArmorItem.Type.BOOTS, 2);
                        map.put(ArmorItem.Type.LEGGINGS, 5);
                        map.put(ArmorItem.Type.CHESTPLATE, 6);
                        map.put(ArmorItem.Type.HELMET, 2);
                        map.put(ArmorItem.Type.BODY, 6);
                    }),
                    22,
                    SoundEvents.ARMOR_EQUIP_IRON,
                    () -> Ingredient.of(ModItems.SILVER_INGOT.get()),
                    List.of(new ArmorMaterial.Layer(EcosQuebrados.id("silver"))),
                    0.5f,
                    0.0f));

    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> LUMEN = make("lumen", 3, 6, 8, 3, 18, SoundEvents.ARMOR_EQUIP_DIAMOND, 2.0f, 0.0f, () -> ModItems.LUMEN_SHARD.get());
    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> UMBRAL = make("umbral", 3, 7, 8, 3, 14, SoundEvents.ARMOR_EQUIP_NETHERITE, 3.0f, 0.1f, () -> ModItems.UMBRAL_INGOT.get());
    public static final DeferredHolder<ArmorMaterial, ArmorMaterial> ECLIPSIUM = make("eclipsium", 4, 7, 9, 4, 20, SoundEvents.ARMOR_EQUIP_NETHERITE, 4.0f, 0.15f, () -> ModItems.ECLIPSIUM_INGOT.get());

    private static DeferredHolder<ArmorMaterial, ArmorMaterial> make(String name, int boots, int legs, int chest, int helm, int ench,
            net.minecraft.core.Holder<net.minecraft.sounds.SoundEvent> sound, float tough, float kb, java.util.function.Supplier<net.minecraft.world.item.Item> repair) {
        return ARMOR_MATERIALS.register(name, () -> new ArmorMaterial(
                Util.make(new EnumMap<>(ArmorItem.Type.class), map -> {
                    map.put(ArmorItem.Type.BOOTS, boots);
                    map.put(ArmorItem.Type.LEGGINGS, legs);
                    map.put(ArmorItem.Type.CHESTPLATE, chest);
                    map.put(ArmorItem.Type.HELMET, helm);
                    map.put(ArmorItem.Type.BODY, chest);
                }),
                ench, sound, () -> Ingredient.of(repair.get()),
                List.of(new ArmorMaterial.Layer(EcosQuebrados.id(name))), tough, kb));
    }
}
