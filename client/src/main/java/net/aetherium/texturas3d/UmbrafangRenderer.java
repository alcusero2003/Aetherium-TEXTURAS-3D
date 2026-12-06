package net.aetherium.texturas3d;

import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.WolfEntityRenderer;
import net.minecraft.client.render.entity.state.WolfEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.passive.WolfEntity;
import software.bernie.geckolib.renderer.GeoReplacedEntityRenderer;

/** Replaces only wolves whose UUID was identified by Paper as aetherium:umbrafang. */
public final class UmbrafangRenderer extends WolfEntityRenderer {
    private final GeoReplacedEntityRenderer<WolfEntity, UmbrafangAnimatable> umbrafangRenderer;

    public UmbrafangRenderer(EntityRendererFactory.Context context) {
        super(context);
        this.umbrafangRenderer = new GeoReplacedEntityRenderer<>(
                context, new UmbrafangModel(), new UmbrafangAnimatable());
        this.umbrafangRenderer.withScale(1.12f);
    }

    @Override public UmbrafangRenderState createRenderState() { return new UmbrafangRenderState(); }

    @Override
    public void updateRenderState(WolfEntity entity, WolfEntityRenderState state, float tickDelta) {
        super.updateRenderState(entity, state, tickDelta);
        if (state instanceof UmbrafangRenderState umbrafangState) {
            umbrafangState.umbrafang = AetheriumTexturas3DClient.UMBRAFANG.equals(
                    AetheriumTexturas3DClient.ENTITY_SPECIES.get(entity.getUuid()));
        }
    }

    @Override
    public void render(WolfEntityRenderState state, MatrixStack matrices,
                       VertexConsumerProvider consumers, int light) {
        if (state instanceof UmbrafangRenderState umbrafangState && umbrafangState.umbrafang) {
            umbrafangRenderer.render(state, matrices, consumers, light);
            return;
        }
        super.render(state, matrices, consumers, light);
    }

    public static final class UmbrafangRenderState extends WolfEntityRenderState {
        private boolean umbrafang;
    }
}
