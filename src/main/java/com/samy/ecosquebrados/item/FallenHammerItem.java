package com.samy.ecosquebrados.item;

import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.BlockParticleOption;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResultHolder;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.level.Level;
import net.minecraft.world.phys.Vec3;

import java.util.List;

/** Martillo de los Caidos: clic derecho golpea el suelo con una onda que empuja y dana. */
public class FallenHammerItem extends SwordItem {
    public FallenHammerItem(Tier tier, Properties props) {
        super(tier, props);
    }

    @Override
    public InteractionResultHolder<ItemStack> use(Level level, Player player, InteractionHand hand) {
        ItemStack stack = player.getItemInHand(hand);
        if (!player.onGround()) return InteractionResultHolder.pass(stack);
        if (level instanceof ServerLevel server) {
            server.sendParticles(new BlockParticleOption(ParticleTypes.BLOCK, server.getBlockState(player.blockPosition().below())),
                    player.getX(), player.getY() + 0.1, player.getZ(), 80, 2.5, 0.1, 2.5, 0.15);
            server.sendParticles(ParticleTypes.EXPLOSION, player.getX(), player.getY() + 0.2, player.getZ(), 1, 0, 0, 0, 0);
            for (LivingEntity e : server.getEntitiesOfClass(LivingEntity.class, player.getBoundingBox().inflate(5.0, 1.5, 5.0), e -> e != player && !e.isAlliedTo(player))) {
                e.hurt(server.damageSources().playerAttack(player), 8.0f);
                Vec3 push = e.position().subtract(player.position()).normalize().scale(1.3);
                e.push(push.x, 0.6, push.z);
                e.hurtMarked = true;
            }
            stack.hurtAndBreak(3, player, LivingEntity.getSlotForHand(hand));
        }
        level.playSound(null, player.blockPosition(), SoundEvents.MACE_SMASH_GROUND_HEAVY, SoundSource.PLAYERS, 1.0f, 0.8f);
        player.getCooldowns().addCooldown(this, 100);
        return InteractionResultHolder.sidedSuccess(stack, level.isClientSide);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("tooltip.ecosquebrados.hammer").withStyle(ChatFormatting.GRAY));
    }
}
