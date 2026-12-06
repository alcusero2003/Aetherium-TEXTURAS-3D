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
import net.minecraft.client.render.entity.state.LivingEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;

/**
 * Shared, strictly additive detail pass for vanilla biped hostile models.
 * It follows vanilla head/body transforms and never replaces the base renderer
 * or its armor, held-item, overlay, or equipment feature layers.
 */
public final class BipedHostileDetailFeature<
        S extends LivingEntityRenderState,
        M extends BipedEntityModel<S>> extends FeatureRenderer<S, M> {

    private final Identifier texture;
    private final ModelPart details;

    public BipedHostileDetailFeature(FeatureRendererContext<S, M> context, String texturePath) {
        super(context);
        this.texture = Identifier.of(AetheriumTexturas3DClient.MOD_ID, texturePath);
        this.details = createDetails();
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

    private static ModelPart createDetails() {
        ModelData data = new ModelData();
        ModelPartData root = data.getRoot();
        root.addChild("head", ModelPartBuilder.create()
                .uv(0, 0).cuboid(-4.5F, -8.7F, -4.45F, 9.0F, 1.1F, 8.9F)
                .uv(24, 0).cuboid(-1.4F, -10.2F, -1.2F, 2.8F, 1.8F, 2.4F)
                .uv(40, 0).cuboid(-4.8F, -5.8F, -4.7F, 1.0F, 2.0F, 1.0F)
                .uv(48, 0).cuboid(3.8F, -6.4F, -4.7F, 1.0F, 2.0F, 1.0F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        root.addChild("body", ModelPartBuilder.create()
                .uv(0, 24).cuboid(-4.45F, -1.0F, -2.55F, 8.9F, 1.6F, 5.1F)
                .uv(24, 24).cuboid(-4.8F, 0.2F, -2.8F, 2.0F, 4.2F, 5.6F)
                .uv(48, 24).cuboid(2.8F, 0.2F, -2.8F, 2.0F, 4.2F, 5.6F)
                .uv(72, 24).cuboid(-2.7F, 1.2F, -2.9F, 5.4F, 0.9F, 0.8F)
                .uv(96, 24).cuboid(-2.6F, 2.7F, -2.85F, 5.2F, 0.9F, 0.8F)
                .uv(120, 24).cuboid(-2.4F, 4.0F, -2.75F, 4.8F, 0.8F, 0.8F)
                .uv(144, 24).cuboid(-0.8F, -0.2F, -2.95F, 1.6F, 5.2F, 0.7F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        return TexturedModelData.of(data, 256, 256).createModel();
    }
}
