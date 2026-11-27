package com.samy.ecosquebrados.item;

import net.minecraft.core.Holder;
import net.minecraft.world.effect.MobEffect;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;

import java.util.List;

/** Fruta Lumen: te da un efecto aleatorio (casi siempre bueno). */
public class LumenFruitItem extends Item {
    private static final List<Holder<MobEffect>> EFFECTS = List.of(MobEffects.REGENERATION, MobEffects.MOVEMENT_SPEED, MobEffects.DAMAGE_BOOST,
            MobEffects.NIGHT_VISION, MobEffects.JUMP, MobEffects.FIRE_RESISTANCE, MobEffects.ABSORPTION, MobEffects.LUCK, MobEffects.GLOWING, MobEffects.LEVITATION);

    public LumenFruitItem(Properties props) {
        super(props);
    }

    @Override
    public ItemStack finishUsingItem(ItemStack stack, Level level, LivingEntity entity) {
        if (!level.isClientSide) {
            Holder<MobEffect> e = EFFECTS.get(level.random.nextInt(EFFECTS.size()));
            int dur = e == MobEffects.LEVITATION ? 60 : 600;
            entity.addEffect(new MobEffectInstance(e, dur, 0));
        }
        return super.finishUsingItem(stack, level, entity);
    }
}
