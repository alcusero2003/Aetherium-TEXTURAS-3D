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
 * Additive 3D visual pass for vanilla zombies.
 *
 * The vanilla zombie renderer remains responsible for its base body, held items,
 * armor and all other vanilla features. This feature adds only raised, pixel-art
 * plates and a small crest; it does not change entity logic or hitboxes.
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

        // Copy vanilla animation transforms so the additions follow head turns and torso movement.
        head.copyTransform(vanillaModel.getHead());
        body.copyTransform(vanillaModel.getPart("body").orElseThrow());

        VertexConsumer vertices = vertexConsumers.getBuffer(RenderLayer.getEntityCutoutNoCull(TEXTURE));
        head.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
        body.render(matrices, vertices, light, OverlayTexture.DEFAULT_UV);
    }

    private static ModelPart createDetails() {
        ModelData data = new ModelData();
        ModelPartData root = data.getRoot();

        // Raised brow/crown ridge and asymmetrical bone spurs: crisp, block-scale geometry.
        root.addChild("head", ModelPartBuilder.create()
                .uv(0, 0).cuboid(-4.5F, -8.7F, -4.5F, 9.0F, 1.0F, 9.0F)
                .uv(24, 0).cuboid(-1.0F, -11.5F, -1.0F, 2.0F, 3.0F, 2.0F)
                .uv(36, 0).cuboid(-5.0F, -6.5F, -1.0F, 1.0F, 2.0F, 2.0F)
                .uv(42, 0).cuboid(4.0F, -7.0F, -1.0F, 1.0F, 2.5F, 2.0F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));

        // Layered shoulder plates and a narrow chest guard, all outside the vanilla body.
        root.addChild("body", ModelPartBuilder.create()
                .uv(0, 32).cuboid(-4.5F, -1.2F, -2.6F, 9.0F, 2.0F, 5.2F)
                .uv(32, 32).cuboid(-5.1F, -1.0F, -2.7F, 2.0F, 4.0F, 5.4F)
                .uv(48, 32).cuboid(3.1F, -1.0F, -2.7F, 2.0F, 4.0F, 5.4F)
                .uv(64, 32).cuboid(-1.0F, 1.0F, -2.9F, 2.0F, 5.0F, 0.8F),
                ModelTransform.pivot(0.0F, 0.0F, 0.0F));

        return TexturedModelData.of(data, 256, 256).createModel();
    }
}
