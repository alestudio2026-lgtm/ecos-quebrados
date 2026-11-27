package com.samy.ecosquebrados.item;

import com.samy.ecosquebrados.entity.MagicBoltEntity;
import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/** Baculo del Lumen: dispara rayos de luz purificada. */
public class LumenStaffItem extends Item {
    public LumenStaffItem(Properties props) {
        super(props);
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);
        if (!level.isClientSide) {
            MagicBoltEntity bolt = new MagicBoltEntity(ModEntities.LUMEN_BOLT.get(), player, level, 8.0f);
            bolt.shootFromRotation(player, player.getXRot(), player.getYRot(), 0.0f, 2.0f, 0.5f);
            level.addFreshEntity(bolt);
            stack.hurtAndBreak(1, player, LivingEntity.getSlotForHand(hand));
        }
        level.playSound(null, player.getX(), player.getY(), player.getZ(), SoundEvents.AMETHYST_BLOCK_CHIME, SoundSource.PLAYERS, 1.0f, 1.8f);
        player.getCooldowns().addCooldown(this, 12);
        return InteractionResultHolder.sidedSuccess(stack, level.isClientSide);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("tooltip.ecosquebrados.lumen_staff").withStyle(ChatFormatting.GRAY));
    }
}
