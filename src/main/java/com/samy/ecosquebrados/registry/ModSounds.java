package com.samy.ecosquebrados.registry;

import com.samy.ecosquebrados.EcosQuebrados;
import net.minecraft.core.registries.Registries;
import net.minecraft.sounds.SoundEvent;
import net.neoforged.neoforge.registries.DeferredHolder;
import net.neoforged.neoforge.registries.DeferredRegister;

public class ModSounds {
    public static final DeferredRegister<SoundEvent> SOUNDS = DeferredRegister.create(Registries.SOUND_EVENT, EcosQuebrados.MODID);

    public static final DeferredHolder<SoundEvent, SoundEvent> RAVEN_CAW = reg("entity.raven.caw");
    public static final DeferredHolder<SoundEvent, SoundEvent> RAVEN_HURT = reg("entity.raven.hurt");
    public static final DeferredHolder<SoundEvent, SoundEvent> DEER_AMBIENT = reg("entity.ashen_deer.ambient");
    public static final DeferredHolder<SoundEvent, SoundEvent> DEER_HURT = reg("entity.ashen_deer.hurt");
    public static final DeferredHolder<SoundEvent, SoundEvent> WITHERED_AMBIENT = reg("entity.withered.ambient");
    public static final DeferredHolder<SoundEvent, SoundEvent> WITHERED_HURT = reg("entity.withered.hurt");
    public static final DeferredHolder<SoundEvent, SoundEvent> WITHERED_DEATH = reg("entity.withered.death");
    public static final DeferredHolder<SoundEvent, SoundEvent> SILVER_SMITE = reg("item.silver.smite");
    public static final DeferredHolder<SoundEvent, SoundEvent> AMBIENT_WITHERED_FOREST = reg("ambient.withered_forest.mood");
    public static final DeferredHolder<SoundEvent, SoundEvent> MUSIC_WITHERED_FOREST = reg("music.withered_forest");

    private static DeferredHolder<SoundEvent, SoundEvent> reg(String name) {
        return SOUNDS.register(name, () -> SoundEvent.createVariableRangeEvent(EcosQuebrados.id(name)));
    }
}
