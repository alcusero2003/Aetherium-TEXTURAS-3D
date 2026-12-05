package net.aetherium.texturas3d;

import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.EntityRenderer;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.HorseEntityRenderer;
import net.minecraft.client.render.entity.state.HorseEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.passive.HorseEntity;
import net.minecraft.util.Identifier;
import software.bernie.geckolib.renderer.GeoReplacedEntityRenderer;

import java.util.UUID;

/**
 * Composes the vanilla horse renderer with the Solaryn GeckoLib renderer.
 * Ordinary horses always use the vanilla delegate; only Paper-identified
 * Solaryn entities receive the custom visual.
 */
public final class SolarynRenderer extends EntityRenderer<HorseEntity, SolarynRenderer.SolarynRenderState> {
    private final HorseEntityRenderer vanillaRenderer;
    private final GeoReplacedEntityRenderer<HorseEntity, SolarynAnimatable> solarynRenderer;

    public SolarynRenderer(EntityRendererFactory.Context context) {
        super(context);
        this.vanillaRenderer = new HorseEntityRenderer(context);
        this.solarynRenderer = new GeoReplacedEntityRenderer<>(
                context, new SolarynModel(), new SolarynAnimatable());
        this.solarynRenderer.withScale(1.05f);
    }

    @Override
    public SolarynRenderState createRenderState() {
        return new SolarynRenderState();
    }

    @Override
    public void updateRenderState(HorseEntity entity, SolarynRenderState state, float tickDelta) {
        vanillaRenderer.updateRenderState(entity, state, tickDelta);
        UUID uuid = entity.getUuid();
        state.solaryn = AetheriumTexturas3DClient.SOLARYN.equals(
                AetheriumTexturas3DClient.ENTITY_SPECIES.get(uuid));
    }

    @Override
    public void render(SolarynRenderState state, MatrixStack matrices,
                       VertexConsumerProvider consumers, int light) {
        if (state.solaryn) {
            solarynRenderer.render(state, matrices, consumers, light);
            return;
        }
        vanillaRenderer.render(state, matrices, consumers, light);
    }

    @Override
    public Identifier getTexture(SolarynRenderState state) {
        return vanillaRenderer.getTexture(state);
    }

    public static final class SolarynRenderState extends HorseEntityRenderState {
        private boolean solaryn;
    }
}
