package com.samy.ecosquebrados.block;

import com.samy.ecosquebrados.registry.ModItems;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;
import net.minecraft.world.level.block.state.BlockState;

/**
 * Altar de los Vigilantes: purifica cristal corrupto.
 * Clic derecho con un Fragmento de Lumen Corrupto (o Fragmento Corrupto) + 1 Pepita de Plata en el inventario.
 */
public class VigilAltarBlock extends Block {
    private static final VoxelShape SHAPE = Shapes.or(Block.box(1, 0, 1, 15, 3, 15), Block.box(3, 3, 3, 13, 11, 13), Block.box(1, 11, 1, 15, 14, 15));

    public VigilAltarBlock(Properties props) {
        super(props);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return SHAPE;
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        boolean lumen = stack.is(ModItems.CORRUPTED_LUMEN_SHARD.get());
        boolean shard = stack.is(ModItems.CORRUPTED_SHARD.get());
        if (!lumen && !shard) {
            return ItemInteractionResult.PASS_TO_DEFAULT_BLOCK_INTERACTION;
        }
        if (level.isClientSide) {
            return ItemInteractionResult.SUCCESS;
        }
        int nugget = findItem(player, ModItems.SILVER_NUGGET.get());
        if (nugget < 0 && !player.getAbilities().instabuild) {
            player.displayClientMessage(Component.translatable("message.ecosquebrados.altar_needs_silver"), true);
            return ItemInteractionResult.CONSUME;
        }
        if (!player.getAbilities().instabuild) {
            stack.shrink(1);
            player.getInventory().getItem(nugget).shrink(1);
        }
        ItemStack result = new ItemStack(ModItems.LUMEN_SHARD.get(), shard ? 2 : 1);
        if (!player.getInventory().add(result)) {
            player.drop(result, false);
        }
        ServerLevel server = (ServerLevel) level;
        server.sendParticles(ParticleTypes.END_ROD, pos.getX() + 0.5, pos.getY() + 1.1, pos.getZ() + 0.5, 20, 0.3, 0.4, 0.3, 0.05);
        server.sendParticles(ParticleTypes.ENCHANT, pos.getX() + 0.5, pos.getY() + 1.3, pos.getZ() + 0.5, 30, 0.5, 0.5, 0.5, 0.5);
        server.playSound(null, pos, SoundEvents.AMETHYST_BLOCK_RESONATE, SoundSource.BLOCKS, 1.0f, 1.2f);
        server.playSound(null, pos, SoundEvents.BEACON_POWER_SELECT, SoundSource.BLOCKS, 0.6f, 1.6f);
        return ItemInteractionResult.CONSUME;
    }

    private static int findItem(Player player, Item item) {
        for (int i = 0; i < player.getInventory().getContainerSize(); i++) {
            if (player.getInventory().getItem(i).is(item)) return i;
        }
        return -1;
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (random.nextInt(3) == 0) {
            level.addParticle(ParticleTypes.ENCHANT, pos.getX() + 0.5 + (random.nextDouble() - 0.5), pos.getY() + 1.5,
                    pos.getZ() + 0.5 + (random.nextDouble() - 0.5), 0, -0.4, 0);
        }
    }
}
