package net.aetherium.texturas3d;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.PacketCodec;
import net.minecraft.network.codec.PacketCodecs;
import net.minecraft.network.packet.CustomPayload;
import net.minecraft.util.Identifier;
import java.util.UUID;

/** Semantic audio cue from Paper. Actual playback is enabled only after original OGG assets are added. */
public record EntityAudioPayload(String entityUuid, String audioEvent) implements CustomPayload {
    public static final Id<EntityAudioPayload> ID = new Id<>(Identifier.of("aetherium", "entity_audio"));
    public static final PacketCodec<RegistryByteBuf, EntityAudioPayload> CODEC = PacketCodec.tuple(
            PacketCodecs.STRING, EntityAudioPayload::entityUuid,
            PacketCodecs.STRING, EntityAudioPayload::audioEvent,
            EntityAudioPayload::new);
    public UUID parsedUuid() { return UUID.fromString(entityUuid); }
    @Override public Id<? extends CustomPayload> getId() { return ID; }
}
