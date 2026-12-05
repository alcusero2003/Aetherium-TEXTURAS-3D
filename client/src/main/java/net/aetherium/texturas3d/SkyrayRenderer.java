package net.aetherium.texturas3d;
import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.AllayEntityRenderer;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.state.AllayEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.passive.AllayEntity;
import software.bernie.geckolib.renderer.GeoReplacedEntityRenderer;
/** Peaceful Allay fallback; only Paper-identified UUIDs become Skyrays. */
public final class SkyrayRenderer extends AllayEntityRenderer {
 private final GeoReplacedEntityRenderer<AllayEntity,SkyrayAnimatable> renderer;
 public SkyrayRenderer(EntityRendererFactory.Context context){super(context);renderer=new GeoReplacedEntityRenderer<>(context,new SkyrayModel(),new SkyrayAnimatable());renderer.withScale(2.35f);}
 @Override public SkyrayRenderState createRenderState(){return new SkyrayRenderState();}
 @Override public void updateRenderState(AllayEntity entity,AllayEntityRenderState state,float tickDelta){super.updateRenderState(entity,state,tickDelta);if(state instanceof SkyrayRenderState s)s.skyray=AetheriumTexturas3DClient.SKYRAY.equals(AetheriumTexturas3DClient.ENTITY_SPECIES.get(entity.getUuid()));}
 @Override public void render(AllayEntityRenderState state,MatrixStack matrices,VertexConsumerProvider consumers,int light){if(state instanceof SkyrayRenderState s&&s.skyray){renderer.render(state,matrices,consumers,light);return;}super.render(state,matrices,consumers,light);}
 public static final class SkyrayRenderState extends AllayEntityRenderState{private boolean skyray;}
}
