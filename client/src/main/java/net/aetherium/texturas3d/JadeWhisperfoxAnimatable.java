package net.aetherium.texturas3d;

import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.passive.FoxEntity;
import software.bernie.geckolib.animatable.GeoReplacedEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.constant.DataTickets;
import software.bernie.geckolib.util.GeckoLibUtil;

/** Client-only animation carrier. Gameplay and entity AI remain server-authoritative. */
public final class JadeWhisperfoxAnimatable implements GeoReplacedEntity {
    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("animation.jade_whisperfox.idle");
    private static final RawAnimation WALK = RawAnimation.begin().thenLoop("animation.jade_whisperfox.walk");
    private static final RawAnimation ALERT = RawAnimation.begin().thenPlayAndHold("animation.jade_whisperfox.alert");
    private static final RawAnimation SLEEP = RawAnimation.begin().thenLoop("animation.jade_whisperfox.sleep");
    private static final RawAnimation SNIFF = RawAnimation.begin().thenPlayAndHold("animation.jade_whisperfox.sniff");
    private static final RawAnimation FORAGE = RawAnimation.begin().thenPlayAndHold("animation.jade_whisperfox.forage");
    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "movement", 3, state -> {
            Entity rendered = state.getData(DataTickets.ENTITY);
            FoxEntity fox = rendered instanceof FoxEntity f ? f : null;
            if (fox == null) return state.setAndContinue(state.isMoving() ? WALK : IDLE);

            AetheriumTexturas3DClient.AudioCue cue = AetheriumTexturas3DClient.ENTITY_AUDIO_EVENTS.get(fox.getUuid());
            if (cue != null && "jade_whisperfox.forage".equals(cue.eventId())) {
                return state.setAndContinue(FORAGE);
            }
            String synced = AetheriumTexturas3DClient.ENTITY_BEHAVIOR.get(fox.getUuid());
            if (synced != null) {
                switch (synced) {
                    case "rest" -> { return state.setAndContinue(SLEEP); }
                    case "alert" -> { return state.setAndContinue(ALERT); }
                    case "sniff" -> { return state.setAndContinue(SNIFF); }
                    case "walk" -> { return state.setAndContinue(WALK); }
                    case "idle" -> { return state.setAndContinue(state.isMoving() ? WALK : IDLE); }
                    default -> { }
                }
            }
            if (fox.isSleeping()) return state.setAndContinue(SLEEP);
            if (fox.isInSneakingPose() || fox.isChasing()) return state.setAndContinue(ALERT);
            if (fox.isRollingHead()) return state.setAndContinue(SNIFF);
            return state.setAndContinue(state.isMoving() ? WALK : IDLE);
        }));
    }

    @Override public AnimatableInstanceCache getAnimatableInstanceCache() { return cache; }
    @Override public EntityType<?> getReplacingEntityType() { return EntityType.FOX; }
}
