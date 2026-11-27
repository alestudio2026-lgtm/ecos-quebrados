package com.samy.ecosquebrados.network;

import com.samy.ecosquebrados.EcosQuebrados;
import io.netty.buffer.ByteBuf;
import net.minecraft.network.codec.ByteBufCodecs;
import net.minecraft.network.codec.StreamCodec;
import net.minecraft.network.protocol.common.custom.CustomPacketPayload;

public record EclipsePayload(boolean active) implements CustomPacketPayload {
    public static final Type<EclipsePayload> TYPE = new Type<>(EcosQuebrados.id("eclipse"));
    public static final StreamCodec<ByteBuf, EclipsePayload> STREAM_CODEC =
            StreamCodec.composite(ByteBufCodecs.BOOL, EclipsePayload::active, EclipsePayload::new);

    /** Estado en el cliente (solo se lee en el cliente). */
    public static volatile boolean clientActive = false;

    @Override
    public Type<? extends CustomPacketPayload> type() {
        return TYPE;
    }
}
