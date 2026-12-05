package net.aetherium.texturas3d;

import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.widget.ButtonWidget;
import net.minecraft.text.Text;

import java.util.List;

/**
 * Client-side EÓNARIS reader shell. Server-owned discoveries are shown only
 * when received through the Paper evidence channel; this screen never invents progress.
 */
public final class EonarisCodexScreen extends Screen {
    private record Folio(String title, List<String> lines) {}

    private static final List<Folio> FOLIOS = List.of(
            new Folio("Bestiario viviente", List.of(
                    "Las criaturas se registran por su identidad única.",
                    "Los datos no descubiertos permanecen ocultos.",
                    "Primera ficha en integración: Zorrito Susurrante de Jade.",
                    "Observa su conducta y reúne evidencias para completar su memoria."
            )),
            new Folio("Atlas de mundos", List.of(
                    "Los mundos colisionados conservan biomas, fronteras y cicatrices.",
                    "Las rutas y regiones se revelarán mediante exploración.",
                    "EÓNARIS no mostrará coordenadas secretas sin una pista legítima."
            )),
            new Folio("Cuaderno del explorador", List.of(
                    "Aquí se reunirán observaciones fechadas y notas de campo.",
                    "Los hallazgos personales deberán conservar su procedencia.",
                    "Las notas privadas no se publicarán en archivos comunitarios."
            )),
            new Folio("Ciclos y ecosistemas", List.of(
                    "Hábitat, clima, horario, alimentación y relaciones ecológicas.",
                    "Solo se registrarán comportamientos observados o confirmados.",
                    "Las hipótesis se distinguirán de los hechos."
            )),
            new Folio("Reliquias y materiales", List.of(
                    "Muestras, escamas, plumas, semillas, huellas y materiales.",
                    "Cada evidencia única se registra una sola vez por jugador.",
                    "Las muestras no sustituyen la observación de la criatura."
            )),
            new Folio("Leyendas fragmentadas", List.of(
                    "Relatos recuperados de ruinas, libros, NPC y mundos.",
                    "Algunas versiones serán contradictorias hasta reunir pruebas.",
                    "La historia completa nunca se revelará de una sola vez."
            )),
            new Folio("Mesa de investigación", List.of(
                    "Cruza muestras, rastros y observaciones verificables.",
                    "Las conclusiones requieren evidencias con procedencia.",
                    "Las recompensas de conocimiento se habilitarán desde Paper."
            ))
    );

    private int page;
    private ButtonWidget previous;
    private ButtonWidget next;

    public EonarisCodexScreen() {
        super(Text.literal("EÓNARIS — El Atlas de las Almas y los Mundos Perdidos"));
    }

    @Override
    protected void init() {
        int center = this.width / 2;
        int y = this.height - 34;
        previous = addDrawableChild(ButtonWidget.builder(Text.literal("‹ Anterior"), button -> {
            page = Math.floorMod(page - 1, FOLIOS.size());
            refreshButtons();
        }).dimensions(center - 112, y, 104, 20).build());
        next = addDrawableChild(ButtonWidget.builder(Text.literal("Siguiente ›"), button -> {
            page = (page + 1) % FOLIOS.size();
            refreshButtons();
        }).dimensions(center + 8, y, 104, 20).build());
        addDrawableChild(ButtonWidget.builder(Text.literal("Cerrar"), button -> close())
                .dimensions(center - 40, y + 23, 80, 20).build());
        refreshButtons();
    }

    private void refreshButtons() {
        if (previous != null) previous.active = page > 0;
        if (next != null) next.active = page < FOLIOS.size() - 1;
    }

    @Override
    public void render(DrawContext context, int mouseX, int mouseY, float delta) {
        renderBackground(context, mouseX, mouseY, delta);
        int panelWidth = Math.min(360, this.width - 24);
        int panelHeight = Math.min(220, this.height - 76);
        int left = (this.width - panelWidth) / 2;
        int top = (this.height - panelHeight) / 2 - 8;
        int right = left + panelWidth;
        int bottom = top + panelHeight;

        context.fill(left - 3, top - 3, right + 3, bottom + 3, 0xFF18201F);
        context.fill(left, top, right, bottom, 0xF02B2924);
        context.fill(left + 3, top + 3, right - 3, top + 5, 0xFFD2B66F);
        context.fill(left + 3, bottom - 5, right - 3, bottom - 3, 0xFF6F927E);

        Folio folio = FOLIOS.get(page);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal("EÓNARIS"), this.width / 2,
                top + 14, 0xFFE4C77A);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal("El Atlas de las Almas y los Mundos Perdidos"),
                this.width / 2, top + 29, 0xFFB9B2A2);
        context.drawCenteredTextWithShadow(textRenderer, Text.literal(folio.title()), this.width / 2,
                top + 55, 0xFF9DD4B5);

        int textY = top + 78;
        int maxTextWidth = panelWidth - 34;
        for (String line : folio.lines()) {
            for (var wrapped : textRenderer.wrapLines(Text.literal(line), maxTextWidth)) {
                context.drawTextWithShadow(textRenderer, wrapped, left + 17, textY, 0xFFE8E1D2);
                textY += 13;
            }
            textY += 7;
        }
        context.drawCenteredTextWithShadow(textRenderer,
                Text.literal("Folio " + (page + 1) + " / " + FOLIOS.size()),
                this.width / 2, bottom - 19, 0xFFC6B77F);
        super.render(context, mouseX, mouseY, delta);
    }

    @Override
    public boolean shouldPause() {
        return false;
    }
}
