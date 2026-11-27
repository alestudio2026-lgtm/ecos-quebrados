package com.samy.ecosquebrados.world;

import net.minecraft.core.HolderLookup;
import net.minecraft.nbt.CompoundTag;
import net.minecraft.server.level.ServerLevel;
import net.minecraft.world.level.saveddata.SavedData;

/** Guarda si hay una Noche del Eclipse activa en el mundo. */
public class EclipseData extends SavedData {
    public boolean active = false;
    public long lastRolledDay = -1;

    public static EclipseData get(ServerLevel overworld) {
        return overworld.getDataStorage().computeIfAbsent(
                new SavedData.Factory<>(EclipseData::new, EclipseData::load, null), "ecosquebrados_eclipse");
    }

    private static EclipseData load(CompoundTag tag, HolderLookup.Provider provider) {
        EclipseData d = new EclipseData();
        d.active = tag.getBoolean("Active");
        d.lastRolledDay = tag.getLong("LastDay");
        return d;
    }

    @Override
    public CompoundTag save(CompoundTag tag, HolderLookup.Provider provider) {
        tag.putBoolean("Active", active);
        tag.putLong("LastDay", lastRolledDay);
        return tag;
    }
}
