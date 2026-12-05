package net.aetherium.texturas3d;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.passive.WolfEntity;
import software.bernie.geckolib.animatable.GeoReplacedEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.constant.DataTickets;
import software.bernie.geckolib.util.GeckoLibUtil;

/** Visual-only wolf replacement. Paper remains authoritative for identity and mount gameplay. */
public final class UmbrafangAnimatable implements GeoReplacedEntity {
    private static final RawAnimation IDLE = RawAnimation.begin().thenLoop("animation.umbrafang.idle");
    private static final RawAnimation WALK = RawAnimation.begin().thenLoop("animation.umbrafang.walk");
    private static final RawAnimation GALLOP = RawAnimation.begin().thenLoop("animation.umbrafang.gallop");
    private static final RawAnimation LOOK = RawAnimation.begin().thenPlayAndHold("animation.umbrafang.look");
    private static final RawAnimation HOWL = RawAnimation.begin().thenPlayAndHold("animation.umbrafang.howl");
    private static final RawAnimation POUNCE = RawAnimation.begin().thenPlayAndHold("animation.umbrafang.pounce");
    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "umbrafang_motion", 4, state -> {
            var rendered = state.getData(DataTickets.ENTITY);
            if (!(rendered instanceof WolfEntity wolf)) return state.setAndContinue(IDLE);

            String behavior = AetheriumTexturas3DClient.ENTITY_BEHAVIOR.get(wolf.getUuid());
            if ("howl".equals(behavior)) return state.setAndContinue(HOWL);
            if ("pounce".equals(behavior)) return state.setAndContinue(POUNCE);
            if ("look".equals(behavior)) return state.setAndContinue(LOOK);
            if ("gallop".equals(behavior)) return state.setAndContinue(GALLOP);
            if ("walk".equals(behavior)) return state.setAndContinue(WALK);
            if (state.isMoving()) return state.setAndContinue(
                    wolf.getVelocity().horizontalLengthSquared() > 0.16 ? GALLOP : WALK);
            return state.setAndContinue(IDLE);
        }));
    }

    @Override public AnimatableInstanceCache getAnimatableInstanceCache() { return cache; }
    @Override public EntityType<?> getReplacingEntityType() { return EntityType.WOLF; }
}
