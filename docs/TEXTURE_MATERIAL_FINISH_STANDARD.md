# AETHERIUM Texturas 3D — estándar de acabado de criaturas

Este documento convierte la dirección artística en controles concretos para cada textura y modelo. Dirección visual AETHERIUM: anime 3D integrado en Minecraft. Mantener siluetas y volúmenes cúbicos/facetados, pixel-art de alta calidad, caras expresivas y lectura clara a distancia. No usar sprites 2D planos, anime realista ni suavizado plástico.

## Dirección anime 3D para criaturas
- La expresión debe leerse desde la cámara normal de juego: ojos grandes pero construidos como volumen, iris con 2–3 tonos, pupila definida y uno o dos brillos pixelados.
- Usar cejas/mechones, mejillas y hocico en capas geométricas cortas; evitar una cara plana dibujada sobre el cubo principal.
- Proporciones estilizadas: cabeza ligeramente grande, hocico corto, orejas legibles y extremidades compactas; conservar articulaciones y silueta Minecraft.
- Añadir mechones y placas como cubos escalonados/facetados con sombras de contacto. No usar pelo liso realista ni superficies redondeadas de estilo externo.
- Paleta más viva y cinematográfica, con luz cálida en bordes y sombras frías; reservar emisión para ojos, runas o cristales pequeños.
- Cada criatura debe tener rasgos faciales propios; no reutilizar una misma cara anime en todas las especies.

## Material marmoleado (jade, mármol, piedra viva y caparazón)
- Construir el marmoleado en 3 escalas: vetas principales de 2–5 px, ramificaciones de 1–2 px y pequeñas inclusiones de 1 px.
- Las vetas deben seguir el volumen y la anatomía; no repetir un patrón idéntico en cabeza, torso y cola.
- Usar una base media, sombra fría, luz cálida y 1–2 tonos de veta. En jade: verde profundo, verde medio, menta apagada y líneas oro viejo muy escasas.
- Mantener al menos 60% de superficie base para que el material no parezca ruido. Evitar ruido aleatorio uniforme, degradados suaves tipo plástico y líneas blancas de alto contraste.
- Cortar las vetas en bordes UV con continuidad comprobada; no cruzar costuras de forma accidental.
- El marmoleado de jade debe ser opaco y mineral. La emisión se reserva para pequeñas inclusiones/cristales, nunca para toda la veta.

## Texturas por material
| Material | Base y volumen | Detalle distintivo |
|---|---|---|
| Pelaje | masas pixeladas por mechones, sombras bajo el vientre | mechones agrupados y dirección de pelo |
| Jade/mármol | manchas minerales y vetas ramificadas | inclusiones verde claro y oro viejo mínimo |
| Piedra | planos de desgaste y grietas | sedimento en juntas |
| Metal | bandas de brillo controladas y bordes gastados | remaches, arañazos direccionales |
| Hueso/cuerno | gradación por anillos, puntas oscuras | estrías y pequeñas fracturas |
| Cristal | caras geométricas y núcleo de color | borde luminoso fino, no halo completo |
| Corteza | fibras verticales y nudos | musgo localizado |
| Escamas | placas superpuestas con sombra de contacto | alternancia de tonos por fila |

## Revisión del modelo
- Separar en huesos solo piezas que realmente se mueven: cola, orejas, mandíbula, alas, placas articuladas.
- Añadir volumen a cejas, mejillas, hocico, garras, espinas y puntas de cola solo cuando mejora la silueta.
- Evitar cubos flotantes, intersecciones visibles y piezas decorativas que atraviesen la anatomía.
- Cada cubo nuevo debe reutilizar UV de material compatible o recibir una región UV propia documentada.
- Mantener pivotes en articulaciones y nombres estables para no romper clips GeckoLib.

## Control de calidad de atlas
- La resolución declarada en manifest debe coincidir con el PNG real.
- No escalar texturas pequeñas con interpolación borrosa; usar nearest-neighbor.
- Comprobar costuras, caras espejadas, texels estirados, píxeles transparentes y áreas sin uso.
- Preparar variantes como archivos independientes; nunca sobrescribir la skin base.
- Variantes marmoleadas deben cambiar patrón y distribución de vetas, no solo cambiar el tono global.

## Piloto: Zorrito Susurrante de Jade
- Mantener pecho crema, lomo jade y patas oscuras para lectura inmediata.
- El jade marmoleado debe concentrarse en lomo, placas dorsales y bandas de cola; no cubrir el vientre ni borrar la separación del pelaje.
- Las dos colas deben conservar movimiento independiente y puntas reconocibles.
- La cara debe leerse a escala normal: ojos anime volumétricos con iris verde jade, pupila oscura y brillos marfil; hocico corto, mejillas por capas y orejas expresivas no pueden depender de zoom.
- Mantener cabeza ligeramente sobredimensionada respecto al cuerpo, pero con patas, torso y dos colas claramente reconocibles en silueta Minecraft.
- El primer pase de ojos geométricos usa el hueso `anime_eyes`; sus UV deben recibir iris/pupila/brillos pintados y validarse en Blockbench antes de integrar.
- Las piezas añadidas al modelo requieren revisión de UV y captura en Minecraft antes de aprobación visual.

## Estados de entrega
- `concept`: dirección aprobada, sin assets.
- `modeling`: geometría/rig en producción.
- `texturing`: atlas y variantes en producción.
- `integrating`: integrado en renderer y mod.
- `in_game_verified`: comprobado en Minecraft 1.21.4, incluyendo perspectiva normal y al menos dos clientes.
