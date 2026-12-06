package net.aetherium.texturas3d;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.PacketCodec;
import net.minecraft.network.codec.PacketCodecs;
import net.minecraft.network.packet.CustomPayload;
import net.minecraft.util.Identifier;

public record EonarisCodexDataPayload(String speciesId, boolean discovered, String evidenceIds)
        implements CustomPayload {
    public static final Id<EonarisCodexDataPayload> ID =
            new Id<>(Identifier.of("aetherium", "codex_data"));
    public static final PacketCodec<RegistryByteBuf, EonarisCodexDataPayload> CODEC = PacketCodec.tuple(
            PacketCodecs.STRING, EonarisCodexDataPayload::speciesId,
            PacketCodecs.BOOLEAN, EonarisCodexDataPayload::discovered,
            PacketCodecs.STRING, EonarisCodexDataPayload::evidenceIds,
            EonarisCodexDataPayload::new);
    @Override public Id<? extends CustomPayload> getId() { return ID; }
}
