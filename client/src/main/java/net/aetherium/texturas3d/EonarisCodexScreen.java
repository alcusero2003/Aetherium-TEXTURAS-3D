package net.aetherium.texturas3d;

import net.minecraft.client.gui.DrawContext;
import net.minecraft.client.gui.screen.Screen;
import net.minecraft.client.gui.widget.ButtonWidget;
import net.minecraft.text.Text;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;

public final class EonarisCodexScreen extends Screen {
    private record Folio(String title, List<String> lines) {}

    private static volatile boolean snapshotReceived;
    private static volatile boolean jadeFoxDiscovered;
    private static volatile Set<String> jadeEvidence = Set.of();

    private static final List<Folio> FOLIOS = List.of(
            new Folio("Bestiario viviente", List.of(
                    "Zorrito Susurrante de Jade",
                    "ID: aetherium:jade_whisperfox"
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
                    "Cada evidencia única se registra una sola vez por jugador."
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

    public static void clearServerSnapshot() {
        snapshotReceived = false;
        jadeFoxDiscovered = false;
        jadeEvidence = Set.of();
    }

    public static void setServerSnapshot(boolean discovered, String encodedEvidence) {
        Set<String> parsed = new java.util.TreeSet<>();
        if (encodedEvidence != null && !encodedEvidence.isBlank()) {
            for (String id : encodedEvidence.split(",")) {
                if (id.matches("[a-z0-9_.-]{1,64}")) parsed.add(id);
            }
        }
        jadeFoxDiscovered = discovered;
        jadeEvidence = Set.copyOf(parsed);
        snapshotReceived = true;
    }

    @Override
    protected void init() {
        int center = this.width / 2;
        int y = this.height - 34;
        previous = addDrawableChild(ButtonWidget.builder(Text.literal("‹ Anterior"), button -> {
            page = Math.max(0, page - 1);
            refreshButtons();
        }).dimensions(center - 112, y, 104, 20).build());
        next = addDrawableChild(ButtonWidget.builder(Text.literal("Siguiente ›"), button -> {
            page = Math.min(FOLIOS.size() - 1, page + 1);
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

    private List<String> currentLines() {
        List<String> lines = new ArrayList<>(FOLIOS.get(page).lines());
        if (page == 0) {
            lines.add("");
            lines.add("Registro personal: " + (snapshotReceived
                    ? (jadeFoxDiscovered ? "DESCUBIERTO" : "AÚN NO DESCUBIERTO")
                    : "consultando al servidor..."));
            lines.add("Evidencias archivadas: " + (snapshotReceived ? jadeEvidence.size() : "—"));
            if (snapshotReceived && jadeEvidence.contains("jade_bamboo_seed_collected")) {
                lines.add("✓ Semilla de Bambú de Jade");
            } else if (snapshotReceived) {
                lines.add("○ Semilla de Bambú de Jade — pendiente");
            }
            if (!snapshotReceived) lines.add("Conéctate a un servidor Paper con el plugin EÓNARIS.");
        } else if (page == 4) {
            lines.add("");
            lines.add("Tus registros:");
            if (!snapshotReceived) {
                lines.add("Esperando datos del servidor...");
            } else if (jadeEvidence.isEmpty()) {
                lines.add("Todavía no has archivado muestras.");
            } else {
                for (String evidence : jadeEvidence) {
                    lines.add(evidence.equals("jade_bamboo_seed_collected")
                            ? "Semilla de Bambú de Jade"
                            : evidence);
                }
            }
        }
        return lines;
    }

    @Override
    public void render(DrawContext context, int mouseX, int mouseY, float delta) {
        renderBackground(context, mouseX, mouseY, delta);
        int panelWidth = Math.min(360, this.width - 24);
        int panelHeight = Math.min(240, this.height - 76);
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
                top + 53, 0xFF9DD4B5);

        int textY = top + 76;
        int maxTextWidth = panelWidth - 34;
        for (String line : currentLines()) {
            if (line.isEmpty()) {
                textY += 5;
                continue;
            }
            int color = line.startsWith("✓") || line.contains("DESCUBIERTO")
                    ? 0xFF9AD6A8 : line.startsWith("○") ? 0xFFD0B77D : 0xFFE8E1D2;
            for (var wrapped : textRenderer.wrapLines(Text.literal(line), maxTextWidth)) {
                if (textY > bottom - 27) break;
                context.drawTextWithShadow(textRenderer, wrapped, left + 17, textY, color);
                textY += 13;
            }
            textY += 4;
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
