package net.aetherium.texturas3d;

import net.minecraft.client.model.ModelData;
import net.minecraft.client.model.ModelPart;
import net.minecraft.client.model.ModelPartBuilder;
import net.minecraft.client.model.ModelPartData;
import net.minecraft.client.model.ModelTransform;
import net.minecraft.client.model.TexturedModelData;
import net.minecraft.client.render.OverlayTexture;
import net.minecraft.client.render.RenderLayer;
import net.minecraft.client.render.VertexConsumer;
import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.feature.FeatureRenderer;
import net.minecraft.client.render.entity.feature.FeatureRendererContext;
import net.minecraft.client.render.entity.model.CreeperEntityModel;
import net.minecraft.client.render.entity.state.CreeperEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;

/** Additive "Núcleo de Ruina" plates; vanilla swelling and fuse remain untouched. */
public final class CreeperVisualFeature extends FeatureRenderer<CreeperEntityRenderState, CreeperEntityModel> {
    private static final Identifier TEXTURE =
            Identifier.of(AetheriumTexturas3DClient.MOD_ID, "textures/entity/vanilla_creeper.png");
    private final ModelPart details;

    public CreeperVisualFeature(FeatureRendererContext<CreeperEntityRenderState, CreeperEntityModel> context) {
        super(context);
        this.details = createDetails();
    }

    @Override
    public void render(MatrixStack matrices, VertexConsumerProvider consumers, int light,
                       CreeperEntityRenderState state, float limbAngle, float limbDistance) {
        CreeperEntityModel vanilla = getContextModel();
        ModelPart head = details.getChild("head");
        ModelPart body = details.getChild("body");
        head.copyTransform(vanilla.getPart("head").orElseThrow());
        body.copyTransform(vanilla.getPart("body").orElseThrow());
        VertexConsumer vertices = consumers.getBuffer(RenderLayer.getEntityCutoutNoCull(TEXTURE));
        head.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
        body.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
    }

    private static ModelPart createDetails() {
        ModelData data = new ModelData();
        ModelPartData root = data.getRoot();
        root.addChild("head", ModelPartBuilder.create()
                .uv(0, 0).cuboid(-4.35F, -8.45F, -4.35F, 8.7F, 1.0F, 8.7F)
                .uv(24, 0).cuboid(-1.6F, -10.1F, -1.5F, 3.2F, 1.8F, 2.8F)
                .uv(40, 0).cuboid(-4.7F, -6.0F, -4.55F, 1.0F, 2.0F, 1.0F)
                .uv(48, 0).cuboid(3.7F, -6.0F, -4.55F, 1.0F, 2.0F, 1.0F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        root.addChild("body", ModelPartBuilder.create()
                .uv(0, 56).cuboid(-4.35F, -5.0F, -2.35F, 8.7F, 10.0F, 4.7F)
                .uv(32, 80).cuboid(-4.65F, -3.7F, -2.65F, 1.0F, 6.8F, 0.8F)
                .uv(48, 88).cuboid(3.65F, -3.2F, -2.65F, 1.0F, 6.2F, 0.8F)
                .uv(64, 96).cuboid(-2.5F, -4.6F, -2.75F, 5.0F, 1.0F, 0.7F)
                .uv(80, 104).cuboid(-2.4F, 3.6F, -2.7F, 4.8F, 1.0F, 0.7F)
                // Nested crystal core sits on the front plane; it is purely decorative.
                .uv(112, 152).cuboid(-1.25F, -1.35F, -3.05F, 2.5F, 2.9F, 0.9F)
                .uv(128, 176).cuboid(-0.55F, -0.8F, -3.18F, 1.1F, 1.7F, 0.25F)
                // Small mineral shoulders frame the core without covering the vanilla face.
                .uv(144, 184).cuboid(-2.0F, -0.7F, -2.82F, 0.55F, 1.6F, 0.45F)
                .uv(152, 184).cuboid(1.45F, -0.7F, -2.82F, 0.55F, 1.6F, 0.45F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        return TexturedModelData.of(data, 256, 256).createModel();
    }
}
