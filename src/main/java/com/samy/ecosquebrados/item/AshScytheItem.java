package com.samy.ecosquebrados.item;

import net.minecraft.ChatFormatting;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.SwordItem;
import net.minecraft.world.item.Tier;
import net.minecraft.world.item.TooltipFlag;

import java.util.List;

/** Guadana Ceniza: golpea en area y roba vida. */
public class AshScytheItem extends SwordItem {
    public AshScytheItem(Tier tier, Properties props) {
        super(tier, props);
    }

    @Override
    public boolean hurtEnemy(ItemStack stack, LivingEntity target, LivingEntity attacker) {
        if (attacker.level() instanceof ServerLevel level) {
            for (LivingEntity e : level.getEntitiesOfClass(LivingEntity.class, target.getBoundingBox().inflate(2.5, 0.5, 2.5),
                    e -> e != attacker && e != target && !e.isAlliedTo(attacker) && e instanceof net.minecraft.world.entity.monster.Enemy)) {
                e.hurt(level.damageSources().mobAttack(attacker), 5.0f);
            }
            attacker.heal(2.0f);
            level.sendParticles(ParticleTypes.SWEEP_ATTACK, target.getX(), target.getY(0.5), target.getZ(), 1, 0, 0, 0, 0);
            level.sendParticles(ParticleTypes.WHITE_ASH, target.getX(), target.getY(0.5), target.getZ(), 20, 1.0, 0.5, 1.0, 0.02);
        }
        return super.hurtEnemy(stack, target, attacker);
    }

    @Override
    public void appendHoverText(ItemStack stack, TooltipContext ctx, List<Component> tooltip, TooltipFlag flag) {
        tooltip.add(Component.translatable("tooltip.ecosquebrados.ash_scythe").withStyle(ChatFormatting.GRAY));
    }
}
