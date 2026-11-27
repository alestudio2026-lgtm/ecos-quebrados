package com.samy.ecosquebrados.registry;

import com.google.common.collect.ImmutableSet;
import com.samy.ecosquebrados.EcosQuebrados;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.ResourceKey;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.world.entity.ai.village.poi.PoiType;
import net.minecraft.world.entity.npc.VillagerProfession;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.trading.ItemCost;
import net.minecraft.world.item.trading.MerchantOffer;
import net.minecraft.world.level.ItemLike;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.common.BasicItemListing;
import net.neoforged.neoforge.event.village.VillagerTradesEvent;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredRegister;

/** El Orfebre: nueva profesion de aldeano que trabaja la plata y los cristales. */
@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.GAME)
public class ModVillagers {
    public static final DeferredRegister<PoiType> POI_TYPES = DeferredRegister.create(Registries.POINT_OF_INTEREST_TYPE, EcosQuebrados.MODID);
    public static final DeferredRegister<VillagerProfession> PROFESSIONS = DeferredRegister.create(Registries.VILLAGER_PROFESSION, EcosQuebrados.MODID);

    public static final ResourceKey<PoiType> SILVERSMITH_POI_KEY = ResourceKey.create(Registries.POINT_OF_INTEREST_TYPE, EcosQuebrados.id("silversmith"));

    public static final DeferredHolder<PoiType, PoiType> SILVERSMITH_POI = POI_TYPES.register("silversmith",
            () -> new PoiType(ImmutableSet.copyOf(ModBlocks.SILVERSMITH_TABLE.get().getStateDefinition().getPossibleStates()), 1, 1));

    public static final DeferredHolder<VillagerProfession, VillagerProfession> SILVERSMITH = PROFESSIONS.register("silversmith",
            () -> new VillagerProfession("silversmith", h -> h.is(SILVERSMITH_POI_KEY), h -> h.is(SILVERSMITH_POI_KEY),
                    ImmutableSet.of(), ImmutableSet.of(), SoundEvents.VILLAGER_WORK_TOOLSMITH));

    private static BasicItemListing sell(ItemLike item, int count, int emeralds, int uses, int xp) {
        return new BasicItemListing(new ItemStack(Items.EMERALD, emeralds), new ItemStack(item, count), uses, xp, 0.05f);
    }

    private static BasicItemListing buy(ItemLike item, int count, int emeralds, int uses, int xp) {
        return new BasicItemListing(new ItemStack(item, count), new ItemStack(Items.EMERALD, emeralds), uses, xp, 0.05f);
    }

    @SubscribeEvent
    public static void onTrades(VillagerTradesEvent event) {
        if (event.getType() != SILVERSMITH.get()) return;
        var t = event.getTrades();
        t.get(1).add(buy(ModItems.RAW_SILVER.get(), 6, 1, 16, 2));
        t.get(1).add(sell(ModItems.SILVER_NUGGET.get(), 6, 1, 16, 1));
        t.get(2).add(sell(ModItems.SILVER_INGOT.get(), 2, 3, 12, 5));
        t.get(2).add(sell(ModBlocks.CRYSTAL_LANTERN.get(), 1, 4, 12, 5));
        t.get(2).add(buy(ModItems.CORRUPTED_LUMEN_SHARD.get(), 4, 2, 12, 10));
        t.get(3).add(sell(ModItems.SILVER_SWORD.get(), 1, 9, 3, 10));
        t.get(3).add(sell(ModItems.SILVER_HELMET.get(), 1, 8, 3, 10));
        t.get(3).add(sell(ModBlocks.CANDELABRA.get(), 1, 5, 8, 10));
        t.get(4).add(sell(ModItems.SILVER_CHESTPLATE.get(), 1, 14, 3, 15));
        t.get(4).add(sell(ModItems.LUMEN_SHARD.get(), 1, 10, 6, 15));
        t.get(5).add(sell(ModItems.LUMEN_STAFF.get(), 1, 30, 2, 30));
        t.get(5).add(sell(ModItems.SILVER_GOLEM_CORE.get(), 1, 24, 2, 30));
    }
}
