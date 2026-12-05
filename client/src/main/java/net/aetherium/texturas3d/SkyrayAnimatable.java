package net.aetherium.texturas3d;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.passive.AllayEntity;
import software.bernie.geckolib.animatable.GeoReplacedEntity;
import software.bernie.geckolib.animatable.instance.AnimatableInstanceCache;
import software.bernie.geckolib.animation.AnimatableManager;
import software.bernie.geckolib.animation.AnimationController;
import software.bernie.geckolib.animation.RawAnimation;
import software.bernie.geckolib.constant.DataTickets;
import software.bernie.geckolib.util.GeckoLibUtil;
/** Visual-only manta replacement. Paper owns flight, energy and mount physics. */
public final class SkyrayAnimatable implements GeoReplacedEntity {
 private static final RawAnimation IDLE=RawAnimation.begin().thenLoop("animation.skyray.idle_float");
 private static final RawAnimation GLIDE=RawAnimation.begin().thenLoop("animation.skyray.glide");
 private static final RawAnimation FLAP=RawAnimation.begin().thenLoop("animation.skyray.flap_up");
 private static final RawAnimation LEFT=RawAnimation.begin().thenPlayAndHold("animation.skyray.turn_left");
 private static final RawAnimation RIGHT=RawAnimation.begin().thenPlayAndHold("animation.skyray.turn_right");
 private static final RawAnimation DIVE=RawAnimation.begin().thenPlayAndHold("animation.skyray.dive");
 private static final RawAnimation LAND=RawAnimation.begin().thenPlayAndHold("animation.skyray.land");
 private static final RawAnimation ALERT=RawAnimation.begin().thenPlayAndHold("animation.skyray.alert");
 private final AnimatableInstanceCache cache=GeckoLibUtil.createInstanceCache(this);
 @Override public void registerControllers(AnimatableManager.ControllerRegistrar controllers) {
  controllers.add(new AnimationController<>(this,"skyray_flight",3,state->{
   var entity=state.getData(DataTickets.ENTITY);
   if(!(entity instanceof AllayEntity allay)) return state.setAndContinue(IDLE);
   String b=AetheriumTexturas3DClient.ENTITY_BEHAVIOR.get(allay.getUuid());
   if("turn_left".equals(b)) return state.setAndContinue(LEFT);
   if("turn_right".equals(b)) return state.setAndContinue(RIGHT);
   if("flap_up".equals(b)) return state.setAndContinue(FLAP);
   if("dive".equals(b)) return state.setAndContinue(DIVE);
   if("land".equals(b)) return state.setAndContinue(LAND);
   if("alert".equals(b)) return state.setAndContinue(ALERT);
   if("glide".equals(b)||allay.getVelocity().lengthSquared()>0.012) return state.setAndContinue(GLIDE);
   return state.setAndContinue(IDLE);
  }));
 }
 @Override public AnimatableInstanceCache getAnimatableInstanceCache(){return cache;}
 @Override public EntityType<?> getReplacingEntityType(){return EntityType.ALLAY;}
}
