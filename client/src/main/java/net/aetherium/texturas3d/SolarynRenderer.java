package net.aetherium.texturas3d;

import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.HorseEntityRenderer;
import net.minecraft.client.render.entity.state.HorseEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.passive.HorseEntity;
import software.bernie.geckolib.renderer.GeoReplacedEntityRenderer;

import java.util.UUID;

/** Visual replacement scaffold; activate after the dedicated Solaryn atlas is committed. */
public final class SolarynRenderer extends HorseEntityRenderer {
    private final GeoReplacedEntityRenderer<HorseEntity, SolarynAnimatable> solarynRenderer;

    public SolarynRenderer(EntityRendererFactory.Context context) {
        super(context);
        this.solarynRenderer = new GeoReplacedEntityRenderer<>(
                context, new SolarynModel(), new SolarynAnimatable());
        this.solarynRenderer.withScale(1.05f);
    }

    @Override public SolarynRenderState createRenderState() { return new SolarynRenderState(); }

    @Override
    public void updateRenderState(HorseEntity entity, HorseEntityRenderState state, float tickDelta) {
        super.updateRenderState(entity, state, tickDelta);
        if (state instanceof SolarynRenderState solarynState) {
            UUID uuid = entity.getUuid();
            solarynState.solaryn = AetheriumTexturas3DClient.SOLARYN.equals(
                    AetheriumTexturas3DClient.ENTITY_SPECIES.get(uuid));
        }
    }

    @Override
    public void render(HorseEntityRenderState state, MatrixStack matrices,
                       VertexConsumerProvider consumers, int light) {
        if (state instanceof SolarynRenderState solarynState && solarynState.solaryn) {
            solarynRenderer.render(state, matrices, consumers, light);
            return;
        }
        super.render(state, matrices, consumers, light);
    }

    public static final class SolarynRenderState extends HorseEntityRenderState {
        private boolean solaryn;
    }
}
