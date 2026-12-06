# Kirin de Jade — ficha de arte 3D (concepto)

**ID previsto:** `aetherium:kirin_jade`  
**Familia:** montura neutral / guardián de santuarios  
**Origen:** Shenzhōu — Dinastía Esmeralda  
**Estado:** `texturing` — existe un primer blockout de geometría, atlas 128×128 y clips prototipo en el repositorio de Texturas 3D. No hay verificación visual en Blockbench ni renderer runtime confirmado.

## Silueta
Un cuadrúpedo elegante de porte alto, cuerpo de ciervo compacto y cuello ligeramente elevado. No debe parecer un caballo con cuerno: la cabeza tendrá perfil de dragón oriental simplificado, hocico corto, orejas pequeñas y un cuerno principal facetado. La melena se construye con placas/mechones cúbicos escalonados; patas finas pero legibles y pezuñas divididas visualmente.

## Rasgos irrepetibles
1. Cuerno de jade con facetas escalonadas y una veta mineral interna.
2. Placas de cuello y hombros como hojas de jade superpuestas, con articulación discreta.
3. Cola larga con penacho de hojas y pequeñas partículas solo al ejecutar su habilidad, no de forma permanente.

## Materiales y textura
- Atlas objetivo inicial: 128×128, pixel-art sin interpolación borrosa.
- Pelaje marfil cálido con sombras verdes muy sutiles en extremidades.
- Jade verde profundo en cuerno y placas, con marmoleado ramificado de baja densidad.
- Oro viejo únicamente en pequeñas uniones y marcas ceremoniales.
- Pezuñas de piedra verde oscura, sin brillo metálico.
- No aplicar vetas a todo el cuerpo: concentrarlas en cuerno, placas y penacho para conservar lectura anatómica.

## Rig y animación

El blockout actual contiene huesos para root, body, neck, head, horn_main, ears, four legs, mane_jade y tail. El set inicial de clips está en `animations.animation.json`; sus pivotes y temporización siguen pendientes de revisión real en Blockbench y GeckoLib.

## Rig y animación previstos
- Huesos: root, body, neck, head, jaw, horn (solo si necesita movimiento), ear_left/right, leg_front/back L/R, tail_base, tail_mid, tail_tip, mane_layers.
- Clips: idle_breath, walk, trot, alert_relic, bow, sanctuary_rest, jump, mount_start, mount_idle.
- Las placas de cuello deben seguir el movimiento del cuello sin atravesar el cuerpo.
- La cola debe tener retardo secundario suave; nada de oscilación constante exagerada.

## Integración y calidad
Paper controla montura, vínculo, resistencia, hábitat, IA y habilidad. Fabric solo dibuja el modelo, texturas, animaciones y efectos.
No crear renderer ni marcar `integrating` hasta que existan archivos reales de geometría, UV, textura y animaciones. Validar escala junto a jugador y Zorrito Susurrante de Jade.
