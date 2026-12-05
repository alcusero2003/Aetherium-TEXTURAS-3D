package net.aetherium.texturas3d;

import net.minecraft.network.RegistryByteBuf;
import net.minecraft.network.codec.PacketCodec;
import net.minecraft.network.codec.PacketCodecs;
import net.minecraft.network.packet.CustomPayload;
import net.minecraft.util.Identifier;
import java.util.UUID;

public record EntityBehaviorPayload(String entityUuid, String behaviorState) implements CustomPayload {
    public static final Id<EntityBehaviorPayload> ID = new Id<>(Identifier.of("aetherium", "entity_behavior"));
    public static final PacketCodec<RegistryByteBuf, EntityBehaviorPayload> CODEC = PacketCodec.tuple(
            PacketCodecs.STRING, EntityBehaviorPayload::entityUuid,
            PacketCodecs.STRING, EntityBehaviorPayload::behaviorState,
            EntityBehaviorPayload::new);
    public UUID parsedUuid() { return UUID.fromString(entityUuid); }
    @Override public Id<? extends CustomPayload> getId() { return ID; }
}
