package com.samy.ecosquebrados.item;

import com.samy.ecosquebrados.entity.SilverGolemEntity;
import com.samy.ecosquebrados.registry.ModBlocks;
import com.samy.ecosquebrados.registry.ModEntities;
import net.minecraft.ChatFormatting;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.TooltipFlag;
import net.minecraft.world.item.context.UseOnContext;
import net.minecraft.world.level.block.Blocks;

import java.util.List;

/** Nucleo de Golem: usalo sobre un Bloque de Plata Lunar para despertar a un Golem de Plata leal. */
public class SilverGolemCoreItem extends Item {
    public SilverGolemCoreItem(Properties props) {
        super(props);
    }

    @Override
    public InteractionResult useOn(UseOnContext ctx) {
        BlockPos pos = ctx.getClickedPos();
        if (!ctx.getLevel().getBlockState(pos).is(ModBlocks.SILVER_BLOCK.get()) || ctx.getPlayer() == null) {
            return InteractionResult.PASS;
        }
        if (ctx.getLevel() instanceof ServerLevel level) {
            level.setBlockAndUpdate(pos, Blocks.AIR.defaultBlockState());
            SilverGolemEntity golem = ModEntities.SILVER_GOLEM.get().create(level);
            if (golem != null) {
                golem.moveTo(pos.getX() + 0.5, pos.getY(), pos.getZ() + 0.5, ctx.getPlayer().getYRot() + 180, 0);
                golem.tame(ctx.getPlayer());
                level.addFreshEntity(golem);
                level.sendParticles(ParticleTypes.END_ROD, pos.getX() + 0.5, pos.getY() + 1, pos.getZ() + 0.5, 40, 0.5, 1.0, 0.5, 0.05);
                level.playSound(null, pos, SoundEvents.IRON_GOLEM_REPAIR, SoundSource.BLOCKS, 1.0f, 0.8f);
            }
            if (!ctx.getPlayer().getAbilities().instabuild) ctx.getItemInHand().shrink(1);
        }
        return InteractionResult.sidedSuccess(ctx.getLevel().isClientSide);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("tooltip.ecosquebrados.golem_core").withStyle(ChatFormatting.GRAY));
    }
}
