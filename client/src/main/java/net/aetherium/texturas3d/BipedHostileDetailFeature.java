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
import net.minecraft.client.render.entity.model.BipedEntityModel;
import net.minecraft.client.render.entity.state.BipedEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;

/**
 * Family-aware additive detail pass for the vanilla skeleton and drowned.
 * Vanilla remains authoritative for pose, equipment, armor and gameplay.
 */
public final class BipedHostileDetailFeature<
        S extends BipedEntityRenderState,
        M extends BipedEntityModel<S>> extends FeatureRenderer<S, M> {

    private final Identifier texture;
    private final ModelPart details;

    public BipedHostileDetailFeature(FeatureRendererContext<S, M> context, String texturePath) {
        super(context);
        this.texture = Identifier.of(AetheriumTexturas3DClient.MOD_ID, texturePath);
        this.details = createDetails(texturePath.contains("drowned"));
    }

    @Override
    public void render(MatrixStack matrices, VertexConsumerProvider vertexConsumers, int light,
                       S state, float limbAngle, float limbDistance) {
        M vanilla = getContextModel();
        ModelPart head = details.getChild("head");
        ModelPart body = details.getChild("body");
        head.copyTransform(vanilla.head);
        body.copyTransform(vanilla.body);

        VertexConsumer vertices = vertexConsumers.getBuffer(RenderLayer.getEntityCutoutNoCull(texture));
        head.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
        body.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
    }

    private static ModelPart createDetails(boolean drowned) {
        ModelData data = new ModelData();
        ModelPartData root = data.getRoot();

        ModelPartBuilder head = ModelPartBuilder.create();
        ModelPartBuilder body = ModelPartBuilder.create();

        if (drowned) {
            // ABISAL DE SAL — shell crown, coral cheek ridges and barnacle growth.
            head.uv(0, 0).cuboid(-4.45F, -8.55F, -4.5F, 8.9F, 1.0F, 8.9F)
                .uv(24, 0).cuboid(-3.9F, -9.15F, -2.8F, 2.1F, 1.3F, 2.0F)
                .uv(40, 0).cuboid(1.8F, -9.0F, -2.6F, 2.0F, 1.2F, 1.8F)
                .uv(56, 0).cuboid(-4.7F, -5.6F, -4.7F, 1.0F, 2.2F, 1.1F)
                .uv(72, 0).cuboid(3.7F, -6.2F, -4.7F, 1.0F, 2.5F, 1.1F)
                .uv(88, 0).cuboid(-2.8F, -1.0F, -4.65F, 5.6F, 1.0F, 0.9F);

            // Oxidised collar, asymmetric shell pauldrons, coral seams and a hanging kelp mantle.
            body.uv(0, 24).cuboid(-4.5F, -1.1F, -2.65F, 9.0F, 1.8F, 5.3F)
                .uv(24, 24).cuboid(-5.1F, -0.3F, -2.8F, 2.5F, 4.4F, 5.6F)
                .uv(56, 24).cuboid(3.0F, -0.1F, -2.8F, 2.2F, 3.6F, 5.6F)
                .uv(80, 24).cuboid(-2.8F, 0.8F, -2.92F, 5.6F, 1.0F, 0.8F)
                .uv(104, 24).cuboid(-2.5F, 2.3F, -2.9F, 5.0F, 0.9F, 0.8F)
                .uv(128, 24).cuboid(-3.8F, 4.2F, 1.65F, 7.6F, 1.0F, 1.0F)
                .uv(152, 24).cuboid(-4.9F, 1.0F, 2.1F, 2.0F, 4.0F, 0.9F)
                .uv(176, 24).cuboid(2.9F, 1.2F, 2.1F, 2.0F, 3.5F, 0.9F);
        } else {
            // SEPULCRO REAL — fractured ivory crown and cheek-bone ridges.
            head.uv(0, 0).cuboid(-4.45F, -8.65F, -4.45F, 8.9F, 1.1F, 8.9F)
                .uv(24, 0).cuboid(-1.3F, -10.1F, -1.2F, 2.6F, 1.8F, 2.4F)
                .uv(40, 0).cuboid(-4.8F, -6.0F, -4.7F, 1.0F, 2.1F, 1.0F)
                .uv(56, 0).cuboid(3.8F, -6.0F, -4.7F, 1.0F, 2.1F, 1.0F)
                .uv(72, 0).cuboid(-3.0F, -1.8F, -4.65F, 6.0F, 1.0F, 0.8F)
                .uv(88, 0).cuboid(-2.5F, -0.2F, -4.6F, 1.0F, 0.8F, 0.8F)
                .uv(96, 0).cuboid(1.5F, -0.2F, -4.6F, 1.0F, 0.8F, 0.8F);

            // Separated rib plates, exposed vertebral spine and old-bronze shoulder seals.
            body.uv(0, 24).cuboid(-4.4F, -1.0F, -2.55F, 8.8F, 1.0F, 5.1F)
                .uv(24, 24).cuboid(-4.0F, 0.8F, -2.8F, 8.0F, 0.8F, 0.7F)
                .uv(48, 24).cuboid(-3.7F, 2.2F, -2.8F, 7.4F, 0.8F, 0.7F)
                .uv(72, 24).cuboid(-3.4F, 3.6F, -2.75F, 6.8F, 0.8F, 0.7F)
                .uv(96, 24).cuboid(-1.0F, 0.0F, -2.95F, 2.0F, 5.0F, 0.7F)
                .uv(120, 24).cuboid(-4.8F, -0.2F, -2.7F, 1.8F, 3.0F, 4.8F)
                .uv(144, 24).cuboid(3.0F, 0.1F, -2.7F, 1.8F, 2.7F, 4.8F)
                .uv(168, 24).cuboid(-4.6F, 3.0F, -2.9F, 1.2F, 1.2F, 0.9F)
                .uv(184, 24).cuboid(3.4F, 3.0F, -2.9F, 1.2F, 1.2F, 0.9F);
        }

        root.addChild("head", head, ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        root.addChild("body", body, ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        return TexturedModelData.of(data, 256, 256).createModel();
    }
}
