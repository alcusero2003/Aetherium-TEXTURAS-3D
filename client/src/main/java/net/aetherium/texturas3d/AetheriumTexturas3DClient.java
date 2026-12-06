package net.aetherium.texturas3d;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientEntityEvents;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.networking.v1.ClientPlayNetworking;
import net.fabricmc.fabric.api.client.keybinding.v1.KeyBindingHelper;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.LivingEntityFeatureRendererRegistrationCallback;
import net.fabricmc.fabric.api.networking.v1.PayloadTypeRegistry;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.Entity;
import net.minecraft.client.render.entity.ZombieEntityRenderer;
import net.minecraft.client.render.entity.CreeperEntityRenderer;
import net.minecraft.client.render.entity.SpiderEntityRenderer;
import net.minecraft.client.render.entity.model.CreeperEntityModel;
import net.minecraft.client.render.entity.model.SpiderEntityModel;
import net.minecraft.client.render.entity.state.CreeperEntityRenderState;
import net.minecraft.client.render.entity.state.LivingEntityRenderState;
import net.minecraft.client.render.entity.feature.FeatureRendererContext;
import net.minecraft.client.render.entity.model.ZombieEntityModel;
import net.minecraft.client.render.entity.state.ZombieEntityRenderState;
import net.minecraft.registry.Registries;
import net.minecraft.registry.Registry;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvent;
import net.minecraft.util.Identifier;
import net.minecraft.client.option.KeyBinding;
import net.minecraft.client.util.InputUtil;
import org.lwjgl.glfw.GLFW;
import net.minecraft.client.world.ClientWorld;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.concurrent.ConcurrentMap;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

public final class AetheriumTexturas3DClient implements ClientModInitializer {
    public static final String MOD_ID = "aetherium_texturas_3d";
    public static final Logger LOGGER = LoggerFactory.getLogger(MOD_ID);
    static final String JADE_WHISPERFOX = "aetherium:jade_whisperfox";
    static final String SOLARYN = "aetherium:solaryn";
    static final String KIRIN_JADE = "aetherium:kirin_jade";
    static final String UMBRAFANG = "aetherium:umbrafang";
    static final String SKYRAY = "aetherium:skyray";
    static final String SKYRAY_CALF = "aetherium:skyray_calf";
    static final ConcurrentMap<UUID, String> ENTITY_SPECIES = new ConcurrentHashMap<>();
    static final ConcurrentMap<UUID, String> ENTITY_BEHAVIOR = new ConcurrentHashMap<>();
    // Short-lived semantic cue cache; cues are played once when the identified entity is available.
    static final ConcurrentMap<UUID, AudioCue> ENTITY_AUDIO_EVENTS = new ConcurrentHashMap<>();
    private static final ConcurrentMap<String, Long> AUDIO_COOLDOWNS = new ConcurrentHashMap<>();
    private static final ConcurrentMap<String, SoundEvent> AUDIO_SOUNDS = new ConcurrentHashMap<>();
    private static final java.util.Set<String> PLAYED_AUDIO_CUES = ConcurrentHashMap.newKeySet();
    private static final long AUDIO_CUE_TTL_TICKS = 40L;
    private static volatile ClientWorld AUDIO_WORLD;
    private static KeyBinding openCodexKey;

    record AudioCue(String eventId, long expiresAtWorldTime) {}

    @Override public void onInitializeClient() {
        registerAudioSounds();
        openCodexKey = KeyBindingHelper.registerKeyBinding(new KeyBinding(
                "key.aetherium_texturas_3d.open_codex", InputUtil.Type.KEYSYM,
                GLFW.GLFW_KEY_J, "category.aetherium_texturas_3d"));
        PayloadTypeRegistry.playC2S().register(EonarisCodexRequestPayload.ID, EonarisCodexRequestPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EonarisCodexDataPayload.ID, EonarisCodexDataPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EonarisEvidencePayload.ID, EonarisEvidencePayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EntitySpeciesPayload.ID, EntitySpeciesPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EntityBehaviorPayload.ID, EntityBehaviorPayload.CODEC);
        PayloadTypeRegistry.playS2C().register(EntityAudioPayload.ID, EntityAudioPayload.CODEC);
        ClientPlayNetworking.registerGlobalReceiver(EonarisCodexDataPayload.ID, (payload, context) -> {
            if (!JADE_WHISPERFOX.equals(payload.speciesId()) || payload.evidenceIds().length() > 2048) return;
            context.client().execute(() -> EonarisCodexScreen.setServerSnapshot(
                    payload.discovered(), payload.evidenceIds()));
        });
        ClientPlayNetworking.registerGlobalReceiver(EonarisEvidencePayload.ID, (payload, context) -> {
            if (!safe(payload.speciesId()) || !safe(payload.evidenceId())) return;
            context.client().execute(() -> {
                context.client().setScreen(new EonarisEvidenceScreen(payload.speciesId(), payload.evidenceId()));
                requestCodexSnapshot(context.client());
            });
        });
        ClientPlayNetworking.registerGlobalReceiver(EntitySpeciesPayload.ID, (payload, context) -> {
            if (payload.entityUuid() == null || payload.entityUuid().length() > 36
                    || !(JADE_WHISPERFOX.equals(payload.speciesId()) || SOLARYN.equals(payload.speciesId())
                    || KIRIN_JADE.equals(payload.speciesId()) || UMBRAFANG.equals(payload.speciesId())
                    || SKYRAY.equals(payload.speciesId()) || SKYRAY_CALF.equals(payload.speciesId()))) return;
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
                        String cooldownKey = uuid + ":" + payload.audioEvent();
                        long cooldownUntil = AUDIO_COOLDOWNS.getOrDefault(cooldownKey, Long.MIN_VALUE);
                        if (now < cooldownUntil) return;

                        AudioCue current = ENTITY_AUDIO_EVENTS.get(uuid);
                        if (current != null && current.expiresAtWorldTime() > now
                                && audioPriority(current.eventId()) > audioPriority(payload.audioEvent())) return;

                        AUDIO_COOLDOWNS.put(cooldownKey, now + audioCooldownTicks(payload.audioEvent()));
                        ENTITY_AUDIO_EVENTS.put(uuid, new AudioCue(payload.audioEvent(), now + AUDIO_CUE_TTL_TICKS));
                    }
                });
            } catch (IllegalArgumentException ignored) { }
        });
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            while (openCodexKey.wasPressed()) {
                if (client.player != null) openCodex(client);
            }
            if (client.world == null) {
                AUDIO_WORLD = null;
                ENTITY_AUDIO_EVENTS.clear();
                AUDIO_COOLDOWNS.clear();
                PLAYED_AUDIO_CUES.clear();
                return;
            }
            if (AUDIO_WORLD != client.world) {
                AUDIO_WORLD = client.world;
                ENTITY_AUDIO_EVENTS.clear();
                AUDIO_COOLDOWNS.clear();
                PLAYED_AUDIO_CUES.clear();
            }
            long now = client.world.getTime();
            ENTITY_AUDIO_EVENTS.entrySet().removeIf(entry -> entry.getValue().expiresAtWorldTime() <= now);
            AUDIO_COOLDOWNS.entrySet().removeIf(entry -> entry.getValue() <= now);
            playPendingAudioCues(client, now);
        });
        ClientEntityEvents.ENTITY_UNLOAD.register((entity, world) -> {
            ENTITY_SPECIES.remove(entity.getUuid());
            ENTITY_BEHAVIOR.remove(entity.getUuid());
            ENTITY_AUDIO_EVENTS.remove(entity.getUuid());
            String prefix = entity.getUuid() + ":";
            AUDIO_COOLDOWNS.keySet().removeIf(key -> key.startsWith(prefix));
            PLAYED_AUDIO_CUES.removeIf(key -> key.startsWith(prefix));
        });
        LivingEntityFeatureRendererRegistrationCallback.EVENT.register((entityType, entityRenderer, registrationHelper, context) -> {
            // Preserve each vanilla renderer and add a small, equipment-safe detail pass.
            if (entityType == EntityType.ZOMBIE && entityRenderer instanceof ZombieEntityRenderer zombieRenderer) {
                @SuppressWarnings({"rawtypes", "unchecked"})
                FeatureRendererContext<ZombieEntityRenderState, ZombieEntityModel<ZombieEntityRenderState>> zombieContext =
                        (FeatureRendererContext) zombieRenderer;
                registrationHelper.register(new ZombieVisualFeature(zombieContext));
            }
            if (entityType == EntityType.SKELETON
                    && entityRenderer instanceof net.minecraft.client.render.entity.SkeletonEntityRenderer skeletonRenderer) {
                @SuppressWarnings({"rawtypes", "unchecked"})
                FeatureRendererContext skeletonContext = (FeatureRendererContext) skeletonRenderer;
                registrationHelper.register(new BipedHostileDetailFeature(
                        skeletonContext, "textures/entity/vanilla_skeleton.png"));
            }
            if (entityType == EntityType.DROWNED
                    && entityRenderer instanceof net.minecraft.client.render.entity.DrownedEntityRenderer drownedRenderer) {
                @SuppressWarnings({"rawtypes", "unchecked"})
                FeatureRendererContext drownedContext = (FeatureRendererContext) drownedRenderer;
                registrationHelper.register(new BipedHostileDetailFeature(
                        drownedContext, "textures/entity/vanilla_drowned.png"));
            }
            if (entityType == EntityType.CREEPER && entityRenderer instanceof CreeperEntityRenderer creeperRenderer) {
                @SuppressWarnings({"rawtypes", "unchecked"})
                FeatureRendererContext<CreeperEntityRenderState, CreeperEntityModel> creeperContext =
                        (FeatureRendererContext) creeperRenderer;
                registrationHelper.register(new CreeperVisualFeature(creeperContext));
            }
            if (entityType == EntityType.SPIDER && entityRenderer instanceof SpiderEntityRenderer spiderRenderer) {
                @SuppressWarnings({"rawtypes", "unchecked"})
                FeatureRendererContext<LivingEntityRenderState, SpiderEntityModel> spiderContext =
                        (FeatureRendererContext) spiderRenderer;
                registrationHelper.register(new SpiderVisualFeature(spiderContext));
            }
        });
        EntityRendererRegistry.register(EntityType.FOX, JadeWhisperfoxRenderer::new);
        EntityRendererRegistry.register(EntityType.HORSE, SolarynRenderer::new);
        EntityRendererRegistry.register(EntityType.WOLF, UmbrafangRenderer::new);
        EntityRendererRegistry.register(EntityType.ALLAY, SkyrayRenderer::new);
        EntityRendererRegistry.register(EntityType.BAT, SkyrayCalfRenderer::new);
        LOGGER.info("AETHERIUM Texturas 3D listo: criaturas GeckoLib registradas y capas 3D aditivas de zombi, esqueleto, ahogado, creeper y araña habilitadas.");
    }

    private static void openCodex(net.minecraft.client.MinecraftClient client) {
        EonarisCodexScreen.clearServerSnapshot();
        client.setScreen(new EonarisCodexScreen());
        ClientPlayNetworking.send(new EonarisCodexRequestPayload("open"));
    }

    static void requestCodexSnapshot(net.minecraft.client.MinecraftClient client) {
        if (client != null && client.player != null) {
            EonarisCodexScreen.clearServerSnapshot();
            ClientPlayNetworking.send(new EonarisCodexRequestPayload("open"));
        }
    }

    private static Entity findLoadedEntity(net.minecraft.client.MinecraftClient client, UUID uuid) {
        if (client.world == null) return null;
        for (Entity entity : client.world.getEntities()) {
            if (uuid.equals(entity.getUuid())) return entity;
        }
        return null;
    }

    private static void registerAudioSounds() {
        registerAudioSound("jade_whisperfox.breath", "jade_whisperfox_breath");
        registerAudioSound("jade_whisperfox.sniff", "jade_whisperfox_sniff");
        registerAudioSound("jade_whisperfox.call", "jade_whisperfox_call");
        registerAudioSound("jade_whisperfox.forage", "jade_whisperfox_forage");
        registerAudioSound("jade_whisperfox.alert", "jade_whisperfox_alert");
        registerAudioSound("umbrafang.howl", "umbrafang_howl");
    }

    private static void registerAudioSound(String eventId, String soundPath) {
        Identifier id = Identifier.of(MOD_ID, soundPath);
        AUDIO_SOUNDS.put(eventId, Registry.register(
                Registries.SOUND_EVENT, id, SoundEvent.of(id)));
    }

    private static void playPendingAudioCues(net.minecraft.client.MinecraftClient client, long now) {
        if (client.world == null) return;
        for (var entry : ENTITY_AUDIO_EVENTS.entrySet()) {
            UUID uuid = entry.getKey();
            AudioCue cue = entry.getValue();
            if (cue.expiresAtWorldTime() <= now) continue;
            String playedKey = uuid + ":" + cue.eventId() + ":" + cue.expiresAtWorldTime();
            if (PLAYED_AUDIO_CUES.contains(playedKey)) continue;
            Entity entity = findLoadedEntity(client, uuid);
            if (entity == null) continue;
            String species = ENTITY_SPECIES.get(uuid);
            boolean matchingSpecies = cue.eventId().startsWith("umbrafang.")
                    ? UMBRAFANG.equals(species) : JADE_WHISPERFOX.equals(species);
            if (!matchingSpecies) continue;
            SoundEvent sound = AUDIO_SOUNDS.get(cue.eventId());
            if (sound == null) continue;
            client.world.playSoundFromEntity(null, entity, sound, SoundCategory.NEUTRAL,
                    cue.eventId().endsWith(".howl") ? 1.0f
                            : cue.eventId().endsWith(".alert") ? 0.95f : 0.72f, 1.0f);
            PLAYED_AUDIO_CUES.add(playedKey);
        }
    }

    private static boolean clientWorldAvailable(net.minecraft.client.MinecraftClient client) { return client.world != null; }
    private static boolean safe(String value) { return value != null && value.length() <= 128 && value.matches("[a-z0-9_.:-]+"); }
    private static boolean safeAudioEvent(String value) {
        return "jade_whisperfox.breath".equals(value) || "jade_whisperfox.sniff".equals(value)
                || "jade_whisperfox.call".equals(value) || "jade_whisperfox.forage".equals(value)
                || "jade_whisperfox.alert".equals(value)
                || "umbrafang.howl".equals(value);
    }
    private static int audioPriority(String event) {
        if (event.endsWith(".howl")) return 5;
        if (event.endsWith(".alert")) return 4;
        if (event.endsWith(".forage")) return 3;
        if (event.endsWith(".sniff")) return 2;
        return 1;
    }
    private static long audioCooldownTicks(String event) {
        if (event.endsWith(".howl")) return 100L;
        if (event.endsWith(".breath") || event.endsWith(".call")) return 2400L;
        if (event.endsWith(".sniff")) return 160L;
        if (event.endsWith(".forage")) return 1200L;
        if (event.endsWith(".alert")) return 200L;
        return 0L;
    }
    private static boolean safeBehavior(String value) {
        return "idle".equals(value) || "walk".equals(value) || "gallop".equals(value)
                || "alert".equals(value) || "rest".equals(value) || "sniff".equals(value)
                || "look".equals(value) || "dawn_step".equals(value)
                || "howl".equals(value) || "pounce".equals(value)
                || "idle_float".equals(value) || "glide".equals(value) || "flap_up".equals(value)
                || "turn_left".equals(value) || "turn_right".equals(value) || "dive".equals(value)
                || "land".equals(value) || "juvenile_idle".equals(value) || "juvenile_swim".equals(value);
    }
}
