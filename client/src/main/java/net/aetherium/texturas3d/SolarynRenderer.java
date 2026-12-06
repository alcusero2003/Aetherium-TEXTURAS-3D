package net.aetherium.texturas3d;

import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.EntityRenderer;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.HorseEntityRenderer;
import net.minecraft.client.render.entity.state.HorseEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.passive.HorseEntity;
import software.bernie.geckolib.renderer.GeoReplacedEntityRenderer;

/**
 * Shares the vanilla horse renderer registration while routing only Paper-identified
 * UUIDs to their species-specific GeckoLib model. Ordinary horses remain vanilla.
 */
public final class SolarynRenderer extends EntityRenderer<HorseEntity, SolarynRenderer.MountRenderState> {
    private final HorseEntityRenderer vanillaRenderer;
    private final GeoReplacedEntityRenderer<HorseEntity, SolarynAnimatable> solarynRenderer;
    private final GeoReplacedEntityRenderer<HorseEntity, KirinJadeAnimatable> kirinRenderer;

    public SolarynRenderer(EntityRendererFactory.Context context) {
        super(context);
        this.vanillaRenderer = new HorseEntityRenderer(context);
        this.solarynRenderer = new GeoReplacedEntityRenderer<>(
                context, new SolarynModel(), new SolarynAnimatable());
        this.solarynRenderer.withScale(1.05f);
        this.kirinRenderer = new GeoReplacedEntityRenderer<>(
                context, new KirinJadeModel(), new KirinJadeAnimatable());
        this.kirinRenderer.withScale(1.08f);
    }

    @Override public MountRenderState createRenderState() { return new MountRenderState(); }

    @Override
    public void updateRenderState(HorseEntity entity, MountRenderState state, float tickDelta) {
        vanillaRenderer.updateRenderState(entity, state, tickDelta);
        String species = AetheriumTexturas3DClient.ENTITY_SPECIES.get(entity.getUuid());
        state.species = species == null ? "" : species;
    }

    @Override
    public void render(MountRenderState state, MatrixStack matrices,
                       VertexConsumerProvider consumers, int light) {
        if (AetheriumTexturas3DClient.SOLARYN.equals(state.species)) {
            solarynRenderer.render(state, matrices, consumers, light);
            return;
        }
        if (AetheriumTexturas3DClient.KIRIN_JADE.equals(state.species)) {
            kirinRenderer.render(state, matrices, consumers, light);
            return;
        }
        vanillaRenderer.render(state, matrices, consumers, light);
    }

    public static final class MountRenderState extends HorseEntityRenderState {
        private String species = "";
    }
}
