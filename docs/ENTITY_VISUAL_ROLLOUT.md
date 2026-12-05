# AETHERIUM — despliegue visual global de entidades

## Alcance

Este plan cubre todas las entidades ya creadas y todas las futuras incorporaciones: fauna, domésticas, salvajes, neutrales, aliadas, monturas, hostiles, demonios, jefes y NPC de todas las facciones. El cliente Fabric aporta la representación; Paper mantiene la autoridad de juego.

## Registro de pilotos con evidencia disponible

| ID | Tipo | Geometría | Textura | Animaciones | Estado honesto |
|---|---|---|---|---|---|
| `aetherium:jade_whisperfox` | Fauna neutral | 20 huesos / 42 cubos | Atlas 128×128; requiere repintado de contraste y rostro | 6 clips; referencias de huesos verificadas estáticamente | `texturing` |
| `aetherium:kirin_jade` | Montura neutral | 20 huesos / 24 cubos | Atlas base 128×128 con pase generado de cuerno, melena, pezuñas, ojos y mejillas; pendiente revisión visual | 7 clips; modelo/animatable y ruta GeckoLib sobre caballo registrados, esperando identidad Paper | `integrating` |
| `aetherium:solaryn` | Montura neutral | 24 huesos / 24 cubos | Atlas procedural 128×128 generado y empaquetado; pendiente aprobación visual | 7 clips; Paper sincroniza `idle`, `walk`, `gallop`, `look`; `dawn_step` tiene controlador cliente reservado | `texturing`\n| `aetherium:umbrafang` | Montura lupina neutral | 27 huesos / 30 cubos | Atlas procedural 128×128 carbón/violeta/plata, ojos carmesí | 6 clips: idle, walk, gallop, look, howl, pounce; renderer WolfEntity registrado con compuerta por UUID | `integrating`

Los otros conceptos y criaturas descritos en el Bestiario no se deben contar como modelos runtime hasta que tengan assets y entradas de manifest reales. Umbrafang tiene ahora blockout, atlas generado, animaciones empaquetadas y renderer Fabric registrado con compuerta por identidad; el piloto Paper aún no envía su species_id.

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

## Umbrafang — primer lote de producción

Umbrafang inicia su fase de modelado/texturizado con un rig lupino propio de 26 huesos y 27 cubos, seis clips (idle, walk, gallop, look, howl y pounce) y un atlas procedural 128×128 con materiales carbón, violeta eclipse, plata lunar y ojos carmesí. El build empaqueta la geometría, animaciones y atlas generado. El renderer Fabric y la identidad Paper todavía no están implementados; falta revisión visual real en Blockbench y pruebas en Minecraft.

## No declarar terminado

Un JSON válido, un PNG existente o un build verde no prueban calidad visual. Ninguna entidad cambia a `in_game_verified` sin capturas reales, revisión de UV, prueba de animaciones y comprobación dentro del juego.

## Producción conjunta: oleada Solaryn y catálogo completo

**Decisión de planificación:** al iniciar la fase de Solaryn, el trabajo pasa a una oleada coordinada. Solaryn no se desarrollará como entrega aislada: se sincronizarán en el mismo ciclo el Bestiario, los assets de criaturas y el mod cliente AETHERIUM-TEXTURAS-3D.

### Alcance de la oleada

- Recuperar e inventariar todas las entidades ya avanzadas, incluidos Zorrito Susurrante de Jade y Kirin de Jade, sin reiniciar su progreso ni duplicar recursos.
- Incorporar Solaryn y las demás entidades pendientes del catálogo, además de las criaturas nuevas que se aprueben para AETHERIUM.
- Cubrir monturas, animales domésticos y salvajes, neutrales, hostiles, jefes y entidades/NPCs que tengan representación visual propia.
- Mantener un registro único por species_id para enlazar definición del Bestiario, geometría, atlas, animaciones, renderer y estado de integración.

### Sincronización por entidad

Cada entidad avanzará con una ficha común de seguimiento:

1. Identidad, lore, comportamiento y requisitos de juego en el Bestiario.
2. Diseño anatómico y silueta diferenciada.
3. Geometría Blockbench/Bedrock JSON con jerarquía, pivotes y UV.
4. Atlas pixel-art con materiales y paleta propios, estilo anime 3D dentro de Minecraft.
5. Animaciones y sonidos correspondientes.
6. Renderer y registro en el mod Fabric cliente.
7. Identificación y sincronización con Paper mediante species_id/protocolo acordado.
8. Fallback vanilla cuando el jugador no tenga el mod.
9. Validación automática, revisión visual en Blockbench y prueba en Minecraft 1.21.4.

### Reglas para evitar entregas incompletas

- No dar por integrada una criatura solo porque exista en el JSON del Bestiario o porque compile su modelo.
- No marcar in_game_verified sin prueba real en cliente y servidor.
- Las entidades avanzadas conservan su estado real y se completan primero; las nuevas se incorporan en lotes paralelos, compartiendo el pipeline.
- El mod cliente se actualiza en cada lote para que los modelos y renderers no queden atrasados respecto del Bestiario.
- La oleada se entrega por lotes verificables, no como una promesa de que todo el catálogo estará terminado de una sola vez.

Esta oleada es el plan de producción acordado; no implica que las entidades aún pendientes ya tengan modelos, texturas o renderers implementados.

## Solaryn — primera incorporación de la oleada

Solaryn ya tiene geometría inicial de 24 huesos, siete clips GeckoLib prototipo y atlas procedural 128×128 generado durante el build. El renderer Fabric está registrado con compuerta por UUID/identidad Paper; Paper sincroniza estados `idle`, `walk`, `gallop` y `look` al grupo de clientes que rastrea la montura, mientras Fabric controla sus clips. `dawn_step` tiene controlador cliente, pero aún no se activa desde Paper: falta la habilidad con coste/cooldown autoritativos. La compilación Fabric, verificación de recursos empaquetados y subida del artefacto pasaron en commit `14996d83c20c654439cc398a027098b3a7c1d1ff`; el plugin Paper y su artefacto también pasaron en commit `1cc2c2b267247f0eff7dc88c9f96219ae0d67cdd`. Pendientes: revisión visual real en Blockbench, completar comportamiento y vínculo EÓNARIS, implementar la habilidad Paso del Alba y probar en Minecraft 1.21.4 con clientes Fabric y vanilla. No marcarlo como `in_game_verified` todavía.


## Estado corregido de integraciones — 2026-12-05 (fuente vigente)

Esta sección prevalece sobre las descripciones históricas anteriores de Kirin, Solaryn y Umbrafang. Los párrafos previos que indicaban que faltaba identidad Paper, que Paso del Alba no estaba conectado o que el renderer de Umbrafang no existía quedaron obsoletos tras las integraciones posteriores.

| Especie | Paper | Fabric / GeckoLib | Pendiente real |
|---|---|---|---|
| Zorrito Susurrante de Jade | Piloto Paper y species_id; EÓNARIS conectado | Renderer GeckoLib species-gated | Mejorar contraste/rostro del atlas, revisar Blockbench y probar en juego |
| Kirin de Jade | KirinJadePilot, PDC species_id y /eonariskirin spawn|info | KirinJadeModel + KirinJadeAnimatable, ruta de caballo por UUID/especie | Refinar materiales/UV y revisar en Blockbench y Minecraft |
| Solaryn | Piloto Paper, controlador autoritativo Paso del Alba, coste/cooldown persistidos y sincronización dawn_step a trackers tardíos | Renderer GeckoLib species-gated, siete clips y atlas UV-aligned | Revisión artística real, pivotes/costuras y pruebas Fabric + vanilla |
| Umbrafang | Piloto Paper, montura, WASD, stamina persistente, salto/embestida y aullido sincronizado | Renderer GeckoLib WolfEntity species-gated, seis clips y atlas 128x128 | Revisión artística real, pivotes/costuras y pruebas Fabric + vanilla |

No se eleva ninguna de estas especies a in_game_verified por el mero éxito de CI. La validación visual de Blockbench y las pruebas en Minecraft 1.21.4 con clientes Fabric y vanilla siguen siendo gates obligatorios.

Build Fabric de referencia: run https://github.com/alcusero2003/Aetherium-TEXTURAS-3D/actions/runs/47546719902, commit a345944c7c7f36038ed2fc0fb052c7570b9bbf88, artefacto 160352 bytes, SHA-256 90ab846b5eb7d59cdf02e83d76f5d2411b0cb070f1604904b538f7c0371e0958.
