package net.aetherium.texturas3d;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.PacketCodec;
import net.minecraft.network.codec.PacketCodecs;
import net.minecraft.network.packet.CustomPayload;
import net.minecraft.util.Identifier;

public record EonarisCodexRequestPayload(String request) implements CustomPayload {
    public static final Id<EonarisCodexRequestPayload> ID =
            new Id<>(Identifier.of("aetherium", "codex_request"));
    public static final PacketCodec<RegistryByteBuf, EonarisCodexRequestPayload> CODEC =
            PacketCodec.tuple(PacketCodecs.STRING, EonarisCodexRequestPayload::request,
                    EonarisCodexRequestPayload::new);
    @Override public Id<? extends CustomPayload> getId() { return ID; }
}
