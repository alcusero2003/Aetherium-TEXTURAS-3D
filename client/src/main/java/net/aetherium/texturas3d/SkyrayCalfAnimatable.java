package net.aetherium.texturas3d;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.passive.BatEntity;
import software.bernie.geckolib.animatable.GeoReplacedEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.constant.DataTickets;
import software.bernie.geckolib.util.GeckoLibUtil;

/** Juvenile visual carrier; this species is fauna/companion, not a mount. */
public final class SkyrayCalfAnimatable implements GeoReplacedEntity {
    private static final RawAnimation IDLE =
            RawAnimation.begin().thenLoop("animation.skyray_calf.juvenile_idle");
    private static final RawAnimation SWIM =
            RawAnimation.begin().thenLoop("animation.skyray_calf.juvenile_swim");
    private final AnimatableInstanceCache cache = GeckoLibUtil.createInstanceCache(this);

    @Override
    public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
        controllers.add(new AnimationController<>(this, "juvenile_motion", 4, state -> {
            var entity = state.getData(DataTickets.ENTITY);
            if (entity instanceof BatEntity bat) {
                String behavior = AetheriumTexturas3DClient.ENTITY_BEHAVIOR.get(bat.getUuid());
                if ("juvenile_swim".equals(behavior)) return state.setAndContinue(SWIM);
                if ("juvenile_idle".equals(behavior)) return state.setAndContinue(IDLE);
                if (state.isMoving() || bat.getVelocity().lengthSquared() > 0.01) {
                    return state.setAndContinue(SWIM);
                }
            }
            return state.setAndContinue(IDLE);
        }));
    }

    @Override
    public AnimatableInstanceCache getAnimatableInstanceCache() {
        return cache;
    }

    @Override
    public EntityType<?> getReplacingEntityType() {
        return EntityType.BAT;
    }
}
