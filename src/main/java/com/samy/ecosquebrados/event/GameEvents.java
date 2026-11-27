package com.samy.ecosquebrados.event;

import com.samy.ecosquebrados.Config;
import com.samy.ecosquebrados.EcosQuebrados;
import com.samy.ecosquebrados.registry.ModBlocks;
import com.samy.ecosquebrados.registry.ModItems;
import com.samy.ecosquebrados.registry.ModSounds;
import com.samy.ecosquebrados.registry.ModTags;
import net.minecraft.core.particles.ParticleTypes;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.sounds.SoundSource;
import net.minecraft.world.effect.MobEffectInstance;
import net.minecraft.world.effect.MobEffects;
import net.minecraft.world.entity.EquipmentSlot;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.RotatedPillarBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.neoforged.bus.api.SubscribeEvent;
import net.neoforged.fml.common.EventBusSubscriber;
import net.neoforged.neoforge.common.ItemAbilities;
import net.neoforged.neoforge.event.entity.living.LivingIncomingDamageEvent;
import net.neoforged.neoforge.event.level.BlockEvent;
import net.neoforged.neoforge.event.tick.PlayerTickEvent;
import net.neoforged.neoforge.event.entity.player.ItemTooltipEvent;
import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.world.item.ArmorItem;

import java.util.Map;

@EventBusSubscriber(modid = EcosQuebrados.MODID, bus = EventBusSubscriber.Bus.GAME)
public class GameEvents {

    /** La plata castiga a lo corrupto y a los no-muertos. */
    @SubscribeEvent
    public static void onIncomingDamage(LivingIncomingDamageEvent event) {
        LivingEntity target = event.getEntity();
        if (!(event.getSource().getEntity() instanceof LivingEntity attacker)) return;
        // Set de Lumen: refleja parte del dano al atacante
        if (target instanceof Player p && hasFullSet(p, "lumen") && attacker != p && p.getRandom().nextFloat() < 0.35f) {
            attacker.hurt(p.damageSources().thorns(p), Math.max(1.0f, event.getAmount() * 0.3f));
            if (p.level() instanceof ServerLevel s) s.sendParticles(ParticleTypes.END_ROD, p.getX(), p.getY(1.0), p.getZ(), 6, 0.4, 0.4, 0.4, 0.05);
        }
        ItemStack weapon = attacker.getMainHandItem();
        if (!weapon.is(ModTags.SILVER_WEAPONS)) return;
        if (!target.getType().is(ModTags.CORRUPTED)) return;

        event.setAmount(event.getAmount() * Config.SILVER_BONUS_DAMAGE.get().floatValue());
        if (target.level() instanceof ServerLevel server) {
            server.sendParticles(ParticleTypes.END_ROD, target.getX(), target.getY(0.6), target.getZ(), 6, 0.25, 0.3, 0.25, 0.02);
            server.playSound(null, target.blockPosition(), ModSounds.SILVER_SMITE.get(), SoundSource.PLAYERS, 0.7f, 1.0f + server.random.nextFloat() * 0.2f);
        }
    }

    /** Bonus de set completo de Plata: resistencia a la corrupcion (inmune a Debilidad y Marchitamiento). */
    @SubscribeEvent
    public static void onPlayerTick(PlayerTickEvent.Post event) {
        Player player = event.getEntity();
        if (player.level().isClientSide || player.tickCount % 20 != 0) return;
        if (hasFullSilver(player)) {
            player.removeEffect(MobEffects.WEAKNESS);
            player.removeEffect(MobEffects.WITHER);
        }
        if (hasFullSet(player, "umbral") && player.level().getMaxLocalRawBrightness(player.blockPosition()) < 7) {
            player.addEffect(new MobEffectInstance(MobEffects.REGENERATION, 45, 0, true, false));
        }
        if (hasFullSet(player, "eclipsium")) {
            player.addEffect(new MobEffectInstance(MobEffects.JUMP, 45, 1, true, false));
            if (!player.onGround() && player.getDeltaMovement().y < -0.5 && !player.isShiftKeyDown()) {
                player.addEffect(new MobEffectInstance(MobEffects.SLOW_FALLING, 30, 0, true, false));
            }
        }
    }

    public static boolean hasFullSet(Player player, String material) {
        for (EquipmentSlot slot : new EquipmentSlot[]{EquipmentSlot.HEAD, EquipmentSlot.CHEST, EquipmentSlot.LEGS, EquipmentSlot.FEET}) {
            ItemStack s = player.getItemBySlot(slot);
            net.minecraft.resources.ResourceLocation key = net.minecraft.core.registries.BuiltInRegistries.ITEM.getKey(s.getItem());
            if (!key.getNamespace().equals(EcosQuebrados.MODID) || !key.getPath().startsWith(material + "_")) return false;
        }
        return true;
    }

    public static boolean hasFullSilver(Player player) {
        return player.getItemBySlot(EquipmentSlot.HEAD).is(ModItems.SILVER_HELMET.get())
                && player.getItemBySlot(EquipmentSlot.CHEST).is(ModItems.SILVER_CHESTPLATE.get())
                && player.getItemBySlot(EquipmentSlot.LEGS).is(ModItems.SILVER_LEGGINGS.get())
                && player.getItemBySlot(EquipmentSlot.FEET).is(ModItems.SILVER_BOOTS.get());
    }

    /** Descortezar troncos de ceniza con el hacha. */
    @SubscribeEvent
    public static void onToolModify(BlockEvent.BlockToolModificationEvent event) {
        if (event.getItemAbility() != ItemAbilities.AXE_STRIP) return;
        BlockState state = event.getState();
        Map<Block, Block> strip = Map.of(
                ModBlocks.ASH_LOG.get(), ModBlocks.STRIPPED_ASH_LOG.get(),
                ModBlocks.ASH_WOOD.get(), ModBlocks.STRIPPED_ASH_WOOD.get());
        Block result = strip.get(state.getBlock());
        if (result != null) {
            event.setFinalState(result.defaultBlockState().setValue(RotatedPillarBlock.AXIS, state.getValue(RotatedPillarBlock.AXIS)));
        }
    }

    /** Descripciones extra de los objetos de plata y bebidas. */
    @SubscribeEvent
    public static void onTooltip(ItemTooltipEvent event) {
        ItemStack stack = event.getItemStack();
        if (stack.is(ModTags.SILVER_WEAPONS)) {
            event.getToolTip().add(Component.translatable("tooltip.ecosquebrados.silver_weapon").withStyle(ChatFormatting.GRAY));
        }
        if (stack.getItem() instanceof ArmorItem armor) {
            var m = armor.getMaterial();
            String key = null;
            if (m.value() == com.samy.ecosquebrados.registry.ModArmorMaterials.SILVER.get()) key = "silver_set";
            else if (m.value() == com.samy.ecosquebrados.registry.ModArmorMaterials.LUMEN.get()) key = "lumen_set";
            else if (m.value() == com.samy.ecosquebrados.registry.ModArmorMaterials.UMBRAL.get()) key = "umbral_set";
            else if (m.value() == com.samy.ecosquebrados.registry.ModArmorMaterials.ECLIPSIUM.get()) key = "eclipsium_set";
            if (key != null) event.getToolTip().add(Component.translatable("tooltip.ecosquebrados." + key).withStyle(ChatFormatting.DARK_AQUA));
        }
        if (stack.is(ModItems.ECHO_FLOWER_TEA.get())) {
            event.getToolTip().add(Component.translatable("tooltip.ecosquebrados.purifies").withStyle(ChatFormatting.BLUE));
        }
    }
}
