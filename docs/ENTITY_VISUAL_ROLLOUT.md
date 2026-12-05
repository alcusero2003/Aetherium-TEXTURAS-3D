# AETHERIUM — despliegue visual global de entidades

## Alcance

Este plan cubre todas las entidades ya creadas y todas las futuras incorporaciones: fauna, domésticas, salvajes, neutrales, aliadas, monturas, hostiles, demonios, jefes y NPC de todas las facciones. El cliente Fabric aporta la representación; Paper mantiene la autoridad de juego.

## Registro de pilotos con evidencia disponible

| ID | Tipo | Geometría | Textura | Animaciones | Estado honesto |
|---|---|---|---|---|---|
| `aetherium:jade_whisperfox` | Fauna neutral | 20 huesos / 42 cubos | Atlas 128×128; requiere repintado de contraste y rostro | 6 clips; referencias de huesos verificadas estáticamente | `texturing` |
| `aetherium:kirin_jade` | Montura neutral | 20 huesos / 24 cubos | Atlas 128×128; requiere más contraste de jade y separación de materiales | 7 clips; referencias de huesos verificadas estáticamente |

Los otros conceptos y criaturas descritos en el Bestiario no se deben contar como modelos runtime hasta que tengan assets y entradas de manifest reales.

## Orden de producción

### Lote A — terminar los pilotos
1. Corregir los atlas del Zorrito y del Kirin según `CREATURE_ART_CORRECTION_PASS.md`.
2. Importar geometría y atlas en Blockbench; revisar frontal, perfil, espalda, tres cuartos y UV.
3. Ajustar pivotes y reproducir cada clip.
4. Guardar capturas verificables en `preview/` y registrar observaciones.
5. Probar ambos renderers en Minecraft 1.21.4 con dos clientes.

### Lote B — criaturas ya existentes en el catálogo
Inventariar desde los manifests del repositorio y los IDs runtime del plugin Bestiario. Para cada especie: confirmar ID, evitar duplicados, crear geometría/rig, atlas, clips, renderer y ficha EÓNARIS. Los conceptos sin assets se mantienen como `concept`.

### Lote C — NPC y entidades de mundo
Aplicar el mismo proceso a civiles, comerciantes, artesanos, guardias, facciones, héroes, cultistas, bandidos y jefes. Las variantes de armadura/ropa deben ser capas o skins separadas cuando sea posible, sin clonar modelos innecesariamente.

## Plantilla obligatoria por entidad

Cada carpeta de entidad debe contener, según corresponda:
- `manifest.json`: ID, nombre, categoría, rol, resolución, renderer, archivos, variantes y estado.
- `model.geo.json`: geometría y huesos.
- `animations.animation.json`: clips y huesos usados.
- `textures/`: atlas base y variantes separadas.
- `preview/`: capturas Blockbench de cinco ángulos y layout UV.
- `REVIEW.md`: revisión de silueta, materiales, costuras, pivotes, animaciones y pendientes.

## Estados permitidos

- `concept`: idea o ficha narrativa, sin modelo runtime.
- `modeling`: geometría o rig en desarrollo.
- `texturing`: modelo y atlas en producción.
- `integrating`: renderer y sincronización en desarrollo.
- `in_game_verified`: únicamente tras revisión Blockbench, prueba real en Minecraft 1.21.4 y validación de dos clientes.

## Criterio visual transversal

- Estilo anime 3D dentro de Minecraft, no anime 2D ni realismo liso.
- Pixel-art nítido con volúmenes cúbicos/facetados, sombras por planos y rasgos expresivos.
- Anatomía, ojos, hocico, cuernos, alas, escamas, plumas, pelaje y ornamentos propios de cada especie.
- Materiales distinguibles a distancia normal: pelaje, jade, piedra, metal, hueso, cristal, madera, cuero, tela, plumas y escamas.
- Animaciones legibles sin deformar el rig; rendimiento adecuado para múltiples entidades simultáneas.
- Fallback visual seguro para jugadores sin el mod; no exigir Fabric en el servidor ni a los jugadores vanilla.

## No declarar terminado

Un JSON válido, un PNG existente o un build verde no prueban calidad visual. Ninguna entidad cambia a `in_game_verified` sin capturas reales, revisión de UV, prueba de animaciones y comprobación dentro del juego.