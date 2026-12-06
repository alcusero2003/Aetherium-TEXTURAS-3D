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
import net.minecraft.client.render.entity.model.SpiderEntityModel;
import net.minecraft.client.render.entity.state.LivingEntityRenderState;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;

/** Additive "Viuda de Obsidiana" carapace that follows all vanilla spider part transforms. */
public final class SpiderVisualFeature extends FeatureRenderer<LivingEntityRenderState, SpiderEntityModel> {
    private static final Identifier TEXTURE =
            Identifier.of(AetheriumTexturas3DClient.MOD_ID, "textures/entity/vanilla_spider.png");
    private static final String[] PARTS = {
            "head", "body0", "body1", "right_hind_leg", "left_hind_leg",
            "right_middle_hind_leg", "left_middle_hind_leg", "right_middle_front_leg",
            "left_middle_front_leg", "right_front_leg", "left_front_leg"
    };
    private final ModelPart details;

    public SpiderVisualFeature(FeatureRendererContext<LivingEntityRenderState, SpiderEntityModel> context) {
        super(context);
        this.details = createDetails();
    }

    @Override
    public void render(MatrixStack matrices, VertexConsumerProvider consumers, int light,
                       LivingEntityRenderState state, float limbAngle, float limbDistance) {
        SpiderEntityModel vanilla = getContextModel();
        VertexConsumer vertices = consumers.getBuffer(RenderLayer.getEntityCutoutNoCull(TEXTURE));
        for (String name : PARTS) {
            ModelPart source = vanilla.getPart(name).orElse(null);
            if (source == null) continue;
            ModelPart detail = details.getChild(name);
            detail.copyTransform(source);
            detail.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
        }
    }

    private static ModelPart createDetails() {
        ModelData data = new ModelData();
        ModelPartData root = data.getRoot();
        root.addChild("head", ModelPartBuilder.create()
                .uv(0, 0).cuboid(-4.0F, -4.3F, -4.3F, 8.0F, 1.0F, 8.0F)
                .uv(24, 0).cuboid(-1.2F, -2.8F, -4.65F, 2.4F, 1.2F, 1.0F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        root.addChild("body0", ModelPartBuilder.create()
                .uv(0, 56).cuboid(-4.0F, -2.0F, -3.0F, 8.0F, 3.0F, 6.0F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        root.addChild("body1", ModelPartBuilder.create()
                .uv(32, 56).cuboid(-5.0F, -2.0F, -4.0F, 10.0F, 4.0F, 8.0F)
                .uv(96, 56).cuboid(-3.0F, -2.5F, -4.3F, 6.0F, 1.0F, 1.0F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));
        for (String leg : PARTS) {
            if (leg.endsWith("_leg")) {
                root.addChild(leg, ModelPartBuilder.create()
                        .uv(4, 124).cuboid(-0.55F, -0.55F, -0.55F, 1.1F, 1.1F, 1.1F),
                        ModelTransform.pivot(0.0F, 0.0F, 0.0F));
            }
        }
        return TexturedModelData.of(data, 256, 256).createModel();
    }
}
