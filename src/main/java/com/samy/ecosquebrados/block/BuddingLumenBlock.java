package com.samy.ecosquebrados.block;

import com.samy.ecosquebrados.Config;
import com.samy.ecosquebrados.registry.ModBlocks;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.tags.BlockTags;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.block.AmethystClusterBlock;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.material.Fluids;

/** Lumen corrupto germinante: hace crecer cristales y corrompe (poco a poco) la piedra cercana. */
public class BuddingLumenBlock extends Block {
    private static final Direction[] DIRS = Direction.values();

    public BuddingLumenBlock(Properties props) {
        super(props);
    }

    @Override
    protected boolean isRandomlyTicking(BlockState state) {
        return true;
    }

    @Override
    protected void randomTick(BlockState state, ServerLevel level, BlockPos pos, RandomSource random) {
        if (random.nextInt(5) == 0) {
            Direction dir = DIRS[random.nextInt(DIRS.length)];
            BlockPos target = pos.relative(dir);
            BlockState there = level.getBlockState(target);
            Block next = null;
            if (there.isAir() || (there.is(Blocks.WATER) && there.getFluidState().getAmount() == 8)) {
                next = ModBlocks.SMALL_CORRUPTED_LUMEN_BUD.get();
            } else if (there.is(ModBlocks.SMALL_CORRUPTED_LUMEN_BUD.get()) && there.getValue(AmethystClusterBlock.FACING) == dir) {
                next = ModBlocks.CORRUPTED_LUMEN_CLUSTER.get();
            }
            if (next != null) {
                level.setBlockAndUpdate(target, next.defaultBlockState()
                        .setValue(AmethystClusterBlock.FACING, dir)
                        .setValue(AmethystClusterBlock.WATERLOGGED, there.getFluidState().getType() == Fluids.WATER));
            }
        }
        if (Config.CORRUPTION_SPREADS.get() && random.nextInt(14) == 0) {
            BlockPos t = pos.offset(random.nextInt(5) - 2, random.nextInt(5) - 2, random.nextInt(5) - 2);
            BlockState s = level.getBlockState(t);
            if (s.is(BlockTags.BASE_STONE_OVERWORLD)) {
                level.setBlockAndUpdate(t, ModBlocks.CORRUPTED_STONE.get().defaultBlockState());
            }
        }
    }
}
