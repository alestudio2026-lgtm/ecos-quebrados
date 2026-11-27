package com.samy.ecosquebrados.entity;

import com.samy.ecosquebrados.registry.ModItems;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.npc.WanderingTrader;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.trading.ItemCost;
import net.minecraft.world.item.trading.MerchantOffer;
import net.minecraft.world.item.trading.MerchantOffers;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.ItemLike;
import software.bernie.geckolib.animatable.GeoEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.util.GeckoLibUtil;

import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

/** El Ermitano: un Vigilante superviviente, encapuchado, que comercia con reliquias. */
public class HermitEntity extends WanderingTrader implements GeoEntity {
    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("idle");
    private static final RawAnimation WALK = RawAnimation.begin().thenLoop("walk");
    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    public HermitEntity(EntityType<? extends WanderingTrader> type, Level level) {
        super(type, level);
    }

    @Override
    protected void updateTrades() {
        MerchantOffers offers = getOffers();
        List<MerchantOffer> pool = new ArrayList<>();
        pool.add(offer(Items.EMERALD, 3, ModItems.SILVER_INGOT.get(), 2, 12));
        pool.add(offer(Items.EMERALD, 6, ModItems.LUMEN_SHARD.get(), 1, 6));
        pool.add(offer(ModItems.CORRUPTED_SHARD.get(), 4, Items.EMERALD, 3, 10));
        pool.add(offer(Items.EMERALD, 4, ModItems.ECHO_FLOWER_TEA.get(), 2, 8));
        pool.add(offer(Items.EMERALD, 8, ModItems.SILVER_GOLEM_CORE.get(), 1, 2));
        pool.add(offer(Items.EMERALD, 10, ModItems.WISP_LANTERN.get(), 1, 2));
        pool.add(offer(Items.EMERALD, 2, ModItems.ASH_BERRIES.get(), 8, 16));
        pool.add(offer(ModItems.SHADOW_ESSENCE.get(), 2, Items.EMERALD, 4, 10));
        pool.add(offer(Items.EMERALD, 5, ModItems.VIGIL_BREAD.get(), 4, 12));
        pool.add(offer(Items.EMERALD, 12, ModItems.LUMEN_FRUIT.get(), 2, 4));
        Collections.shuffle(pool, new java.util.Random(random.nextLong()));
        for (int i = 0; i < Math.min(6, pool.size()); i++) offers.add(pool.get(i));
    }

    private static MerchantOffer offer(ItemLike cost, int costCount, ItemLike result, int resultCount, int uses) {
        return new MerchantOffer(new ItemCost(cost, costCount), new ItemStack(result, resultCount), uses, 5, 0.05f);
    }

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "main", 5, state -> state.setAndContinue(state.isMoving() ? WALK : IDLE)));
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return cache;
    }
}
