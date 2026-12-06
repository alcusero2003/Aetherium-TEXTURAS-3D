package net.aetherium.texturas3d;
import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.BatEntityRenderer;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.state.BatEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.passive.BatEntity;
import software.bernie.geckolib.renderer.GeoReplacedEntityRenderer;
/** Ordinary bats remain vanilla; Paper-identified juveniles use the Skyray calf model. */
public final class SkyrayCalfRenderer extends BatEntityRenderer{
 private final GeoReplacedEntityRenderer<BatEntity,SkyrayCalfAnimatable> renderer;
 public SkyrayCalfRenderer(EntityRendererFactory.Context context){super(context);renderer=new GeoReplacedEntityRenderer<>(context,new SkyrayCalfModel(),new SkyrayCalfAnimatable());renderer.withScale(1.35f);}
 @Override public SkyrayCalfRenderState createRenderState(){return new SkyrayCalfRenderState();}
 @Override public void updateRenderState(BatEntity entity,BatEntityRenderState state,float tickDelta){super.updateRenderState(entity,state,tickDelta);if(state instanceof SkyrayCalfRenderState s)s.skyrayCalf=AetheriumTexturas3DClient.SKYRAY_CALF.equals(AetheriumTexturas3DClient.ENTITY_SPECIES.get(entity.getUuid()));}
 @Override public void render(BatEntityRenderState state,MatrixStack matrices,VertexConsumerProvider consumers,int light){if(state instanceof SkyrayCalfRenderState s&&s.skyrayCalf){renderer.render(state,matrices,consumers,light);return;}super.render(state,matrices,consumers,light);}
 public static final class SkyrayCalfRenderState extends BatEntityRenderState{private boolean skyrayCalf;}
}
