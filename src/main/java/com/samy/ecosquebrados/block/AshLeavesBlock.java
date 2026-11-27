package com.samy.ecosquebrados.block;

import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.LeavesBlock;
import net.minecraft.world.level.block.state.BlockState;

/** Hojas de ceniza: dejan caer cenizas flotantes. */
public class AshLeavesBlock extends LeavesBlock {
    public AshLeavesBlock(Properties props) {
        super(props);
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        super.animateTick(state, level, pos, random);
        if (random.nextInt(12) == 0 && level.getBlockState(pos.below()).isAir()) {
            level.addParticle(ParticleTypes.WHITE_ASH,
                    pos.getX() + random.nextDouble(), pos.getY() - 0.05, pos.getZ() + random.nextDouble(),
                    0.0, -0.02, 0.0);
        }
    }
}
