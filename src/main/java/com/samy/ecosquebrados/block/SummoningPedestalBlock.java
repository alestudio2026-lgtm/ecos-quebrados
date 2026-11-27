package com.samy.ecosquebrados.block;

import com.samy.ecosquebrados.registry.ModEntities;
import com.samy.ecosquebrados.registry.ModItems;
import com.samy.ecosquebrados.world.VeilHelper;
import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.util.RandomSource;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.ItemInteractionResult;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.LightningBolt;
import net.minecraft.world.entity.Mob;
import net.minecraft.world.entity.MobSpawnType;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.BlockGetter;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.shapes.CollisionContext;
import net.minecraft.world.phys.shapes.Shapes;
import net.minecraft.world.phys.shapes.VoxelShape;

/**
 * Pedestal de Invocacion. Con el objeto correcto despierta a un jefe:
 * Corazon de Cristal -> Coloso Fracturado; Corona de Ceniza -> Reina Ceniza;
 * Eco del Lumen (solo en el Velo Quebrado) -> El Primer Eco.
 */
public class SummoningPedestalBlock extends Block {
    private static final VoxelShape SHAPE = Shapes.or(Block.box(0, 0, 0, 16, 4, 16), Block.box(3, 4, 3, 13, 12, 13), Block.box(1, 12, 1, 15, 16, 15));

    public SummoningPedestalBlock(Properties props) {
        super(props);
    }

    @Override
    protected VoxelShape getShape(BlockState state, BlockGetter level, BlockPos pos, CollisionContext ctx) {
        return SHAPE;
    }

    @Override
    protected ItemInteractionResult useItemOn(ItemStack stack, BlockState state, Level level, BlockPos pos, Player player, InteractionHand hand, BlockHitResult hit) {
        EntityType<? extends Mob> boss = null;
        String msg = null;
        if (stack.is(ModItems.CRYSTAL_HEART.get())) {
            boss = ModEntities.FRACTURED_COLOSSUS.get();
            msg = "message.ecosquebrados.summon_colossus";
        } else if (stack.is(ModItems.ASH_CROWN.get())) {
            boss = ModEntities.ASH_QUEEN.get();
            msg = "message.ecosquebrados.summon_queen";
        } else if (stack.is(ModItems.ECHO_OF_LUMEN.get())) {
            if (!level.dimension().equals(VeilHelper.VEIL)) {
                if (!level.isClientSide) player.displayClientMessage(Component.translatable("message.ecosquebrados.echo_wrong_place"), true);
                return ItemInteractionResult.CONSUME;
            }
            boss = ModEntities.FIRST_ECHO.get();
            msg = "message.ecosquebrados.summon_echo";
        }
        if (boss == null) {
            return ItemInteractionResult.PASS_TO_DEFAULT_BLOCK_INTERACTION;
        }
        if (level instanceof ServerLevel server) {
            Mob mob = boss.create(server);
            if (mob != null) {
                mob.moveTo(pos.getX() + 0.5, pos.getY() + 1.5, pos.getZ() + 0.5, player.getYRot() + 180f, 0f);
                mob.finalizeSpawn(server, server.getCurrentDifficultyAt(pos), MobSpawnType.TRIGGERED, null);
                server.addFreshEntity(mob);
                LightningBolt bolt = EntityType.LIGHTNING_BOLT.create(server);
                if (bolt != null) {
                    bolt.moveTo(pos.getX() + 0.5, pos.getY() + 1, pos.getZ() + 0.5);
                    bolt.setVisualOnly(true);
                    server.addFreshEntity(bolt);
                }
                server.sendParticles(ParticleTypes.SOUL_FIRE_FLAME, pos.getX() + 0.5, pos.getY() + 1.2, pos.getZ() + 0.5, 60, 1.0, 1.0, 1.0, 0.05);
                server.playSound(null, pos, SoundEvents.WITHER_SPAWN, SoundSource.HOSTILE, 1.0f, 0.7f);
                for (Player p : server.players()) {
                    if (p.distanceToSqr(pos.getX(), pos.getY(), pos.getZ()) < 96 * 96) {
                        p.sendSystemMessage(Component.translatable(msg).withStyle(net.minecraft.ChatFormatting.DARK_PURPLE, net.minecraft.ChatFormatting.ITALIC));
                    }
                }
                if (!player.getAbilities().instabuild) stack.shrink(1);
            }
        }
        return ItemInteractionResult.sidedSuccess(level.isClientSide);
    }

    @Override
    public void animateTick(BlockState state, Level level, BlockPos pos, RandomSource random) {
        if (random.nextInt(4) == 0) {
            level.addParticle(ParticleTypes.SOUL_FIRE_FLAME, pos.getX() + 0.5 + (random.nextDouble() - 0.5) * 0.6, pos.getY() + 1.05,
                    pos.getZ() + 0.5 + (random.nextDouble() - 0.5) * 0.6, 0, 0.03, 0);
        }
    }
}
