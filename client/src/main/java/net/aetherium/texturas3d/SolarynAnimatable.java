package net.aetherium.texturas3d;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.passive.HorseEntity;
import software.bernie.geckolib.animatable.GeoReplacedEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.constant.DataTickets;
import software.bernie.geckolib.util.GeckoLibUtil;

/** Client-only animation carrier; Paper remains authoritative for all mount mechanics. */
public final class SolarynAnimatable implements GeoReplacedEntity {
    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("animation.solaryn.idle");
    private static final RawAnimation WALK = RawAnimation.begin().thenLoop("animation.solaryn.walk");
    private static final RawAnimation GALLOP = RawAnimation.begin().thenLoop("animation.solaryn.gallop");
    private static final RawAnimation REAR = RawAnimation.begin().thenPlayAndHold("animation.solaryn.rear");
    private static final RawAnimation REST = RawAnimation.begin().thenPlayAndHold("animation.solaryn.rest");
    private static final RawAnimation LOOK = RawAnimation.begin().thenPlayAndHold("animation.solaryn.look");
    private static final RawAnimation DAWN_STEP = RawAnimation.begin().thenPlayAndHold("animation.solaryn.dawn_step");
    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "mount_motion", 4, state -> {
            var entity = state.getData(DataTickets.ENTITY);
            if (!(entity instanceof HorseEntity horse)) return state.setAndContinue(IDLE);

            String behavior = AetheriumTexturas3DClient.ENTITY_BEHAVIOR.get(horse.getUuid());
            if ("rest".equals(behavior)) return state.setAndContinue(REST);
            if ("look".equals(behavior)) return state.setAndContinue(LOOK);
            if ("dawn_step".equals(behavior)) return state.setAndContinue(DAWN_STEP);
            if ("alert".equals(behavior)) return state.setAndContinue(REAR);
            if ("gallop".equals(behavior)) return state.setAndContinue(GALLOP);
            if ("walk".equals(behavior)) return state.setAndContinue(WALK);
            if (!horse.isOnGround()) return state.setAndContinue(GALLOP);
            if (state.isMoving()) return state.setAndContinue(horse.getVelocity().horizontalLengthSquared() > 0.12
                    ? GALLOP : WALK);
            return state.setAndContinue(IDLE);
        }));
    }

    @Override public AnimatableInstanceCache getAnimatableInstanceCache() { return cache; }
    @Override public EntityType<?> getReplacingEntityType() { return EntityType.HORSE; }
}
