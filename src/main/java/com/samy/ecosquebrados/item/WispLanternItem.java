package com.samy.ecosquebrados.item;

import com.samy.ecosquebrados.entity.WispEntity;
import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;

import java.util.List;

/** Farol del Fuego Fatuo: invoca o despide a tu espiritu companero. */
public class WispLanternItem extends Item {
    public WispLanternItem(Properties props) {
        super(props);
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);
        if (level instanceof ServerLevel server) {
            List<WispEntity> mine = server.getEntitiesOfClass(WispEntity.class, player.getBoundingBox().inflate(64), w -> w.isOwnedBy(player));
            if (!mine.isEmpty()) {
                mine.forEach(WispEntity::discard);
                player.displayClientMessage(Component.translatable("message.ecosquebrados.wisp_dismissed"), true);
            } else {
                WispEntity wisp = ModEntities.WISP.get().create(server);
                if (wisp != null) {
                    wisp.moveTo(player.getX(), player.getY() + 2, player.getZ(), 0, 0);
                    wisp.tame(player);
                    server.addFreshEntity(wisp);
                    player.displayClientMessage(Component.translatable("message.ecosquebrados.wisp_summoned"), true);
                }
            }
        }
        level.playSound(null, player.blockPosition(), SoundEvents.ALLAY_ITEM_GIVEN, SoundSource.PLAYERS, 1.0f, 1.0f);
        player.getCooldowns().addCooldown(this, 40);
        return InteractionResultHolder.sidedSuccess(stack, level.isClientSide);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("tooltip.ecosquebrados.wisp_lantern").withStyle(ChatFormatting.GRAY));
    }
}
