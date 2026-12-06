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
import net.minecraft.client.render.entity.model.ZombieEntityModel;
import net.minecraft.client.render.entity.state.ZombieEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;

/**
 * AETHERIUM "Plaga Antigua" zombie detail pass.
 *
 * Vanilla remains the base renderer: its skin, head/body animation, held items,
 * armor and equipment layers remain intact. This pass adds a separate, low-poly
 * silhouette of cracked bone, torn hide, a corroded collar and asymmetric plates.
 * All geometry is decorative and stays within the vanilla entity's visual envelope.
 */
public final class ZombieVisualFeature extends FeatureRenderer<
        ZombieEntityRenderState, ZombieEntityModel<ZombieEntityRenderState>> {

    private static final Identifier TEXTURE =
            Identifier.of(AetheriumTexturas3DClient.MOD_ID, "textures/entity/vanilla_zombie.png");

    private final ModelPart details;

    public ZombieVisualFeature(
            FeatureRendererContext<ZombieEntityRenderState, ZombieEntityModel<ZombieEntityRenderState>> context) {
        super(context);
        this.details = createDetails();
    }

    @Override
    public void render(MatrixStack matrices, VertexConsumerProvider vertexConsumers, int light,
                       ZombieEntityRenderState state, float limbAngle, float limbDistance) {
        ZombieEntityModel<ZombieEntityRenderState> vanillaModel = getContextModel();

        ModelPart head = details.getChild("head");
        ModelPart body = details.getChild("body");

        // Follow vanilla animation and posture; no custom entity state or hitbox is introduced.
        head.copyTransform(vanillaModel.getHead());
        body.copyTransform(vanillaModel.getPart("body").orElseThrow());

        VertexConsumer vertices = vertexConsumers.getBuffer(RenderLayer.getEntityCutoutNoCull(TEXTURE));
        head.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
        body.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
    }

    private static ModelPart createDetails() {
        ModelData data = new ModelData();
        ModelPartData root = data.getRoot();

        // Head: broken crown ridge, cheek bones, a split brow and a jutting lower jaw plate.
        root.addChild("head", ModelPartBuilder.create()
                .uv(0, 0).cuboid(-4.5F, -8.65F, -4.45F, 9.0F, 1.15F, 8.9F)
                .uv(32, 0).cuboid(-1.25F, -11.2F, -1.1F, 2.5F, 2.8F, 2.2F)
                .uv(48, 0).cuboid(-4.9F, -7.0F, -3.0F, 1.1F, 2.0F, 3.0F)
                .uv(60, 0).cuboid(3.8F, -6.4F, -3.0F, 1.1F, 1.5F, 3.0F)
                .uv(72, 0).cuboid(-3.2F, -1.7F, -4.7F, 6.4F, 1.1F, 1.0F)
                .uv(88, 0).cuboid(-2.7F, -0.3F, -4.55F, 1.1F, 1.0F, 0.8F)
                .uv(96, 0).cuboid(1.6F, -0.7F, -4.55F, 1.1F, 1.0F, 0.8F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));

        // Body: corroded collar, asymmetrical shoulder armor, exposed ribs and a torn diagonal strap.
        root.addChild("body", ModelPartBuilder.create()
                .uv(0, 32).cuboid(-4.45F, -1.15F, -2.55F, 8.9F, 1.8F, 5.1F)
                .uv(32, 32).cuboid(-5.15F, -1.0F, -2.65F, 2.15F, 4.3F, 5.3F)
                .uv(56, 32).cuboid(3.05F, -0.65F, -2.55F, 2.0F, 3.2F, 5.1F)
                .uv(80, 32).cuboid(-2.8F, 0.9F, -2.82F, 5.6F, 1.1F, 0.9F)
                .uv(104, 32).cuboid(-2.7F, 2.4F, -2.78F, 5.4F, 1.0F, 0.85F)
                .uv(128, 32).cuboid(-2.4F, 3.8F, -2.72F, 4.8F, 0.9F, 0.8F)
                .uv(152, 32).cuboid(-1.0F, -0.4F, -2.95F, 2.0F, 5.4F, 0.7F)
                .uv(176, 32).cuboid(-4.65F, 2.0F, -2.85F, 1.1F, 3.2F, 0.8F)
                .uv(192, 32).cuboid(3.55F, 2.1F, -2.8F, 1.0F, 2.5F, 0.75F)
                .uv(208, 32).cuboid(-4.2F, 5.2F, 1.75F, 8.4F, 1.1F, 0.9F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));

        return TexturedModelData.of(data, 256, 256).createModel();
    }
}
