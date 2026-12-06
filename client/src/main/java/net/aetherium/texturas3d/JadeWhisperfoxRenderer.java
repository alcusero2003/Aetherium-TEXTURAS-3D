package net.aetherium.texturas3d;

import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.FoxEntityRenderer;
import net.minecraft.client.render.entity.state.FoxEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.passive.FoxEntity;
import software.bernie.geckolib.renderer.GeoReplacedEntityRenderer;

import java.util.UUID;

/** Replaces only the visual representation of foxes carrying the synced Jade Fox species ID. */
public final class JadeWhisperfoxRenderer extends FoxEntityRenderer {
    private final GeoReplacedEntityRenderer<FoxEntity, JadeWhisperfoxAnimatable> jadeRenderer;

    public JadeWhisperfoxRenderer(EntityRendererFactory.Context context) {
        super(context);
        this.jadeRenderer = new GeoReplacedEntityRenderer<>(context, new JadeWhisperfoxModel(), new JadeWhisperfoxAnimatable());
        this.jadeRenderer.withScale(0.92f);
    }

    @Override public JadeRenderState createRenderState() { return new JadeRenderState(); }

    @Override
    public void updateRenderState(FoxEntity entity, FoxEntityRenderState state, float tickDelta) {
        super.updateRenderState(entity, state, tickDelta);
        if (state instanceof JadeRenderState jadeState) {
            UUID uuid = entity.getUuid();
            jadeState.jadeWhisperfox = AetheriumTexturas3DClient.JADE_WHISPERFOX.equals(
                    AetheriumTexturas3DClient.ENTITY_SPECIES.get(uuid));
        }
    }

    @Override
    public void render(FoxEntityRenderState state, MatrixStack matrices, VertexConsumerProvider consumers, int light) {
        if (state instanceof JadeRenderState jadeState && jadeState.jadeWhisperfox) {
            jadeRenderer.render(state, matrices, consumers, light);
            return;
        }
        super.render(state, matrices, consumers, light);
    }

    public static final class JadeRenderState extends FoxEntityRenderState {
        private boolean jadeWhisperfox;
    }
}
