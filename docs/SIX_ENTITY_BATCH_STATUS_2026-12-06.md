# Lote sincronizado de seis entidades — 2026-12-06

## Alcance

Este lote coordina un único cliente Fabric 1.21.4 con seis objetivos visuales:

1. Zombi — Plaga Antigua (minecraft:zombie).
2. Esqueleto — Sepulcro Real (minecraft:skeleton).
3. Creeper — Núcleo de Ruina (minecraft:creeper).
4. Araña — Viuda de Obsidiana (minecraft:spider).
5. Ahogado — Abisal de Sal (minecraft:drowned).
6. Skyray — Mantarraya Celeste (aetherium:skyray; la cría aetherium:skyray_calf usa identidad/render separado).

Las cinco familias vanilla son capas visuales opcionales. No son especies AETHERIUM, no se agregan al conteo de 40 especies ni reciben huevos del Zoológico. Se conservan tipos de entidad, IA, atributos, navegación, hitboxes, ataques, drops, equipo, estados y comportamiento originales. Los clientes sin Fabric mantienen el render vanilla.

## Estado técnico actual

| Objetivo | Integración existente | Pendiente |
|---|---|---|
| Zombi | Capa aditiva registrada para zombie base | Variantes husk/zombie villager, revisión UV/Blockbench y juego |
| Esqueleto | Capa aditiva registrada para skeleton base | stray/bogged/wither skeleton, revisión UV/Blockbench y juego |
| Creeper | Capa aditiva registrada; copia transformaciones vanilla para conservar swelling | revisar placas/núcleo en cámara, prueba de fuse/charged y juego |
| Araña | Capa aditiva registrada; copia cabeza, tórax, abdomen y patas vanilla | cave spider, revisar articulaciones/UV y juego |
| Ahogado | Capa aditiva registrada para drowned base | revisión de equipo/tridente, overlays y juego |
| Skyray | Identidad Paper, controlador de vuelo autoritativo, renderer Fabric por UUID/especie y sincronización de comportamiento | colisiones, chunks, desconexión/dimensiones, revisión Blockbench y prueba multicliente |

Los cinco renderers hostiles son feature layers decorativas sobre renderers vanilla; no sustituyen la geometría vanilla completa. El siguiente paso de arte es ampliar el lenguaje de materiales y las capas por atlas sin perder las transformaciones vanilla ni tapar armadura/equipo. No se declarará remasterización final hasta que las pruebas visuales reales lo confirmen.

## Dirección artística

- Zombi: piel enferma por planos pixelados, vendas/costuras, placas antiguas y ojos legibles.
- Esqueleto: hueso marfil, médula oscura, bronce gastado y runas jade; silueta ósea limpia.
- Creeper: musgo/jade, placas cúbicas, grietas de obsidiana y núcleo arcano contenido; rostro reconocible.
- Araña: cefalotórax y abdomen separados, quitina carbón/rojo, patas segmentadas y ojos puntuales.
- Ahogado: armadura marina teal, algas, percebes, coral/conchas y equipo oxidado.
- Skyray: disco romboidal ancho, aletas pectorales articuladas, cola segmentada, índigo/cian/ivorio y núcleo luminoso discreto.

## CI y aceptación

La compilación anterior del lote de cinco familias más Skyray pasó en run 47586151068, commit 4b6adcc0daddcd4a6864f9458961a41a1a3cb266. Después se corrigieron los manifiestos de compatibilidad y las UV de las placas del creeper y la araña. La nueva ejecución del commit 0709b62afb305e4911ff29ddb1f39fa8345e19b8 está pendiente/en ejecución; todavía no se certifica como verde.

Gates obligatorios: generar assets, validar registro/jerarquías/UV/animaciones, compilar Fabric, verificar recursos dentro del JAR, revisar Blockbench y probar Minecraft 1.21.4 con cliente Fabric y cliente vanilla. CI no equivale a inspección visual ni a prueba dentro del juego.