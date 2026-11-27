package com.samy.ecosquebrados.entity;

import net.minecraft.ChatFormatting;
import net.minecraft.network.chat.Component;
import net.minecraft.server.level.ServerBossEvent;
import net.minecraft.server.level.ServerPlayer;
import net.minecraft.world.BossEvent;
import net.minecraft.world.damagesource.DamageSource;
import net.minecraft.world.entity.EntityType;
import net.minecraft.world.entity.monster.Monster;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;

/** Base de jefes: barra de vida, fases, frases en el chat y sin despawn. */
public abstract class BossBase extends AnimatedMonster {
    protected final ServerBossEvent bossEvent;
    protected int phase = 1;

    protected BossBase(EntityType<? extends Monster> type, Level level, BossEvent.BossBarColor color) {
        super(type, level);
        this.bossEvent = (ServerBossEvent) new ServerBossEvent(getDisplayName(), color, BossEvent.BossBarOverlay.NOTCHED_10)
                .setDarkenScreen(true).setCreateWorldFog(true);
        this.xpReward = 200;
        this.setPersistenceRequired();
    }

    /** Umbrales de vida (fraccion) que inician cada fase siguiente. */
    protected abstract float[] phaseThresholds();

    protected abstract String bossKey();

    protected void onPhaseChange(int newPhase) {
    }

    protected void say(String key) {
        Component msg = Component.translatable("boss.ecosquebrados." + bossKey() + "." + key)
                .withStyle(ChatFormatting.DARK_PURPLE, ChatFormatting.ITALIC);
        for (Player p : level().players()) {
            if (p.distanceToSqr(this) < 80 * 80) p.sendSystemMessage(msg);
        }
    }

    @Override
    protected void customServerAiStep() {
        super.customServerAiStep();
        float frac = getHealth() / getMaxHealth();
        float[] th = phaseThresholds();
        if (phase - 1 < th.length && frac <= th[phase - 1]) {
            phase++;
            onPhaseChange(phase);
        }
        bossEvent.setProgress(frac);
    }

    @Override
    public void startSeenByPlayer(ServerPlayer player) {
        super.startSeenByPlayer(player);
        bossEvent.addPlayer(player);
    }

    @Override
    public void stopSeenByPlayer(ServerPlayer player) {
        super.stopSeenByPlayer(player);
        bossEvent.removePlayer(player);
    }

    @Override
    public void die(DamageSource source) {
        if (!level().isClientSide) say("death");
        super.die(source);
    }

    @Override
    public boolean causeFallDamage(float d, float m, DamageSource s) {
        return false;
    }

    @Override
    public boolean removeWhenFarAway(double d) {
        return false;
    }

    @Override
    public boolean canChangeDimensions(Level from, Level to) {
        return false;
    }

    @Override
    public void setCustomName(Component name) {
        super.setCustomName(name);
        bossEvent.setName(getDisplayName());
    }

    @Override
    public void readAdditionalSaveData(net.minecraft.nbt.CompoundTag tag) {
        super.readAdditionalSaveData(tag);
        phase = Math.max(1, tag.getInt("Phase"));
        if (hasCustomName()) bossEvent.setName(getDisplayName());
    }

    @Override
    public void addAdditionalSaveData(net.minecraft.nbt.CompoundTag tag) {
        super.addAdditionalSaveData(tag);
        tag.putInt("Phase", phase);
    }
}
