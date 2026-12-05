package net.aetherium.texturas3d;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientEntityEvents;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.minecraft.entity.EntityType;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public final class AetheriumTexturas3DClient implements ClientModInitializer {
    public static final String MOD_ID = "aetherium_texturas_3d";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);
    static final String JADE_WHISPERFOX = "aetherium:jade_whisperfox";
    static final ConcurrentMap<UUID, String> ENTITY_SPECIES = new ConcurrentHashMap<>();
    static final ConcurrentMap<UUID, String> ENTITY_BEHAVIOR = new ConcurrentHashMap<>();
    // Short-lived semantic cue cache; this is not audio playback and never substitutes for OGG assets.
    static final ConcurrentMap<UUID, AudioCue> ENTITY_AUDIO_EVENTS = new ConcurrentHashMap<>();
    private static final long AUDIO_CUE_TTL_TICKS = 40L;

    record AudioCue(String eventId, long expiresAtWorldTime) {}

    @Override public void onInitializeClient() {
        PayloadTypeRegistry.playS2C().register(EonarisEvidencePayload.ID, EonarisEvidencePayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EntitySpeciesPayload.ID, EntitySpeciesPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EntityBehaviorPayload.ID, EntityBehaviorPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EntityAudioPayload.ID, EntityAudioPayload.CODEC);
        ClientPlayNetworking.registerGlobalReceiver(EonarisEvidencePayload.ID, (payload, context) -> {
            if (!safe(payload.speciesId()) || !safe(payload.evidenceId())) return;
            context.client().execute(() -> context.client().setScreen(new EonarisEvidenceScreen(payload.speciesId(), payload.evidenceId())));
        });
        ClientPlayNetworking.registerGlobalReceiver(EntitySpeciesPayload.ID, (payload, context) -> {
            if (payload.entityUuid() == null || payload.entityUuid().length() > 36 || !JADE_WHISPERFOX.equals(payload.speciesId())) return;
            try {
                UUID uuid = payload.parsedUuid();
                context.client().execute(() -> ENTITY_SPECIES.put(uuid, payload.speciesId()));
            } catch (IllegalArgumentException ignored) { }
        });
        ClientPlayNetworking.registerGlobalReceiver(EntityBehaviorPayload.ID, (payload, context) -> {
            if (payload.entityUuid() == null || payload.entityUuid().length() > 36 || !safeBehavior(payload.behaviorState())) return;
            try {
                UUID uuid = payload.parsedUuid();
                context.client().execute(() -> ENTITY_BEHAVIOR.put(uuid, payload.behaviorState()));
            } catch (IllegalArgumentException ignored) { }
        });
        ClientPlayNetworking.registerGlobalReceiver(EntityAudioPayload.ID, (payload, context) -> {
            if (payload.entityUuid() == null || payload.entityUuid().length() > 36 || !safeAudioEvent(payload.audioEvent())) return;
            try {
                UUID uuid = payload.parsedUuid();
                context.client().execute(() -> {
                    // Keep short-lived cues even if the species packet arrives later.
                    // The renderer can only consume this cue after the entity is identified
                    // as jade_whisperfox, so packet ordering cannot silently drop an event.
                    if (clientWorldAvailable(context.client())) {
                        long now = context.client().world.getTime();
                        ENTITY_AUDIO_EVENTS.put(uuid, new AudioCue(payload.audioEvent(), now + AUDIO_CUE_TTL_TICKS));
                    }
                });
            } catch (IllegalArgumentException ignored) { }
        });
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            if (client.world == null) {
                ENTITY_AUDIO_EVENTS.clear();
                return;
            }
            long now = client.world.getTime();
            ENTITY_AUDIO_EVENTS.entrySet().removeIf(entry -> entry.getValue().expiresAtWorldTime() <= now);
        });
        ClientEntityEvents.ENTITY_UNLOAD.register((entity, world) -> {
            ENTITY_SPECIES.remove(entity.getUuid());
            ENTITY_BEHAVIOR.remove(entity.getUuid());
            ENTITY_AUDIO_EVENTS.remove(entity.getUuid());
        });
        EntityRendererRegistry.register(EntityType.FOX, JadeWhisperfoxRenderer::new);
        LOGGER.info("AETHERIUM Texturas 3D listo: renderer GeckoLib del Zorrito registrado.");
    }
    private static boolean clientWorldAvailable(net.minecraft.client.MinecraftClient client) { return client.world != null; }
    private static boolean safe(String value) { return value != null && value.length() <= 128 && value.matches("[a-z0-9_.:-]+"); }
    private static boolean safeAudioEvent(String value) {
        return "jade_whisperfox.breath".equals(value) || "jade_whisperfox.sniff".equals(value)
                || "jade_whisperfox.call".equals(value) || "jade_whisperfox.forage".equals(value)
                || "jade_whisperfox.alert".equals(value);
    }
    private static boolean safeBehavior(String value) {
        return "idle".equals(value) || "walk".equals(value) || "alert".equals(value) || "rest".equals(value) || "sniff".equals(value);
    }
}
