package net.aetherium.texturas3d;

import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.widget.ButtonWidget;
import net.minecraft.text.Text;

public final class EonarisEvidenceScreen extends Screen {
    private final String speciesId;
    private final String evidenceId;

    public EonarisEvidenceScreen(String speciesId, String evidenceId) {
        super(Text.literal("EÓNARIS — Nueva evidencia"));
        this.speciesId = speciesId;
        this.evidenceId = evidenceId;
    }

    @Override
    protected void init() {
        int center = this.width / 2;
        addDrawableChild(ButtonWidget.builder(Text.literal("Abrir EÓNARIS"), button ->
                {
                    this.client.setScreen(new EonarisCodexScreen());
                    AetheriumTexturas3DClient.requestCodexSnapshot(this.client);
                })
                .dimensions(center - 78, this.height / 2 + 62, 156, 20).build());
    }

    @Override
    public void render(DrawContext context, int mouseX, int mouseY, float delta) {
        renderBackground(context, mouseX, mouseY, delta);
        int center = this.width / 2;
        int top = this.height / 2 - 66;
        context.fill(center - 145, top, center + 145, top + 126, 0xF0272925);
        context.fill(center - 142, top + 3, center + 142, top + 5, 0xFFD2B66F);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal("EÓNARIS"), center,
                top + 15, 0xFFE8C979);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal("Una nueva memoria ha sido registrada"),
                center, top + 36, 0xFFF0E8D7);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal(speciesId),
                center, top + 59, 0xFF9AD6B0);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal("Evidencia: " + evidenceId),
                center, top + 79, 0xFFC8C0B5);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal("El registro fue confirmado por el servidor"),
                center, top + 103, 0xFFB9B2A2);
        super.render(context, mouseX, mouseY, delta);
    }

    @Override
    public boolean shouldPause() {
        return false;
    }
}
