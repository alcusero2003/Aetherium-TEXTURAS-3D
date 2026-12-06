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

/** Client-side Kirin motion only; Paper remains authoritative for mount gameplay. */
public final class KirinJadeAnimatable implements GeoReplacedEntity {
    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("animation.kirin_jade.idle");
    private static final RawAnimation WALK = RawAnimation.begin().thenLoop("animation.kirin_jade.walk");
    private static final RawAnimation TROT = RawAnimation.begin().thenLoop("animation.kirin_jade.trot");
    private static final RawAnimation LOOK = RawAnimation.begin().thenPlayAndHold("animation.kirin_jade.look");
    private static final RawAnimation SNORT = RawAnimation.begin().thenPlayAndHold("animation.kirin_jade.snort");
    private static final RawAnimation GUARD = RawAnimation.begin().thenPlayAndHold("animation.kirin_jade.guard");
    private static final RawAnimation REST = RawAnimation.begin().thenPlayAndHold("animation.kirin_jade.rest");
    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "kirin_motion", 4, state -> {
            var rendered = state.getData(DataTickets.ENTITY);
            if (!(rendered instanceof HorseEntity horse)) return state.setAndContinue(IDLE);
            String behavior = AetheriumTexturas3DClient.ENTITY_BEHAVIOR.get(horse.getUuid());
            if ("rest".equals(behavior)) return state.setAndContinue(REST);
            if ("guard".equals(behavior) || "alert".equals(behavior)) return state.setAndContinue(GUARD);
            if ("look".equals(behavior)) return state.setAndContinue(LOOK);
            if ("snort".equals(behavior)) return state.setAndContinue(SNORT);
            if ("trot".equals(behavior)) return state.setAndContinue(TROT);
            if ("walk".equals(behavior)) return state.setAndContinue(WALK);
            if (!horse.isOnGround()) return state.setAndContinue(TROT);
            if (state.isMoving()) return state.setAndContinue(
                    horse.getVelocity().horizontalLengthSquared() > 0.12 ? TROT : WALK);
            return state.setAndContinue(IDLE);
        }));
    }

    @Override public AnimatableInstanceCache getAnimatableInstanceCache() { return cache; }
    @Override public EntityType<?> getReplacingEntityType() { return EntityType.HORSE; }
}
