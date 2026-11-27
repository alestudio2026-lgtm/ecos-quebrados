package com.samy.ecosquebrados.item;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;

import java.util.List;

/** Objeto con una linea de historia en su descripcion. */
public class LoreItem extends Item {
    private final String key;

    public LoreItem(Properties props, String key) {
        super(props);
        this.key = key;
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("lore.ecosquebrados." + key).withStyle(ChatFormatting.DARK_PURPLE, ChatFormatting.ITALIC));
    }
}
