package com.samy.ecosquebrados.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.Entity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/** Estrella Primordial: trofeo final. Llevarla en el inventario da regeneracion y suerte. */
public class PrimordialStarItem extends Item {
    public PrimordialStarItem(Properties props) {
        super(props);
    }

    @Override
    public boolean isFoil(ItemStack stack) {
        return true;
    }

    @Override
    public void inventoryTick(ItemStack stack, Level level, Entity entity, int slot, boolean selected) {
        if (!level.isClientSide && entity instanceof Player p && p.tickCount % 80 == 0) {
            p.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 100, 0, true, false));
            p.addEffect(new MobEffectInstance(MobEffects.LUCK, 100, 0, true, false));
        }
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("tooltip.ecosquebrados.primordial_star").withStyle(ChatFormatting.GOLD, ChatFormatting.ITALIC));
    }
}
