package com.samy.ecosquebrados.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.entity.projectile.AbstractArrow;
import net.minecraft.world.item.BowItem;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;

import java.util.List;

/** Arco del Vigilante: flechas mas fuertes y siempre criticas. */
public class VigilBowItem extends BowItem {
    public VigilBowItem(Properties props) {
        super(props);
    }

    @Override
    public AbstractArrow customArrow(AbstractArrow arrow, ItemStack projectileStack, ItemStack weaponStack) {
        arrow.setBaseDamage(arrow.getBaseDamage() + 2.5);
        arrow.setCritArrow(true);
        return arrow;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("tooltip.ecosquebrados.vigil_bow").withStyle(ChatFormatting.GRAY));
    }
}
