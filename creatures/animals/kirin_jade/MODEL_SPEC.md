# Kirin de Jade — especificación de modelo anime 3D Minecraft

Estado: `texturing`. Existe un blockout geométrico, atlas inicial y clips prototipo en el repositorio. Esta especificación sigue siendo la guía de aprobación; no representa un modelo GeckoLib terminado ni una criatura disponible en el juego.

## Identidad visual
- Guardián/montura de los bosques de jade, elegante y poderoso, con lectura inmediata a escala normal de Minecraft.
- Silueta cuadrúpeda de ciervo-kirin: torso compacto, cuello elevado, cabeza estilizada, patas articuladas y cuerno facetado de jade.
- Proporción anime 3D: cabeza y ojos algo mayores que los de un animal vanilla, hocico corto, expresión noble y serena; no convertirlo en caballo realista ni en personaje humanoide.
- Geometría formada por cubos escalonados, prismas facetados y placas superpuestas compatibles con estética Minecraft. Evitar esferas lisas y pelo realista.

## Paleta y materiales
- Pelaje marfil cálido como material dominante.
- Jade profundo y verde mineral en cuerno, placas del cuello, lomo y pequeñas marcas.
- Oro viejo solo en uniones ornamentales pequeñas.
- Ojos verde jade: iris en 2–3 tonos, pupila oscura y dos brillos pixelados; ojos volumétricos construidos con capas geométricas.
- Marmoleado opaco: vetas principales de 2–5 px, ramas de 1–2 px e inclusiones de 1 px. Dejar más del 60% de cada superficie como color base.
- No aplicar emisión al jade completo; reservarla para una pequeña inclusión del cuerno o runa central.

## Bloques de geometría previstos
1. `root`: centro de masa y desplazamiento general.
2. `body`: torso marfil compacto.
3. `neck`: cuello articulado elevado, con placas de jade en capas.
4. `head`: cabeza estilizada y hocico corto.
5. `horn_main`: cuerno central facetado, separado para animación/efecto.
6. `ear_left`, `ear_right`: orejas expresivas con pivotes independientes.
7. `front_left_leg`, `front_right_leg`, `back_left_leg`, `back_right_leg`: cuatro patas articuladas.
8. `mane_jade`: mechones/placas escalonadas sobre cuello y pecho.
9. `tail`: cola segmentada con punta mineral.

## Animaciones GeckoLib previstas
- `idle`: respiración leve, parpadeo y movimiento de orejas.
- `walk` y `run`: ciclos cuadrúpedos con desfase entre patas.
- `look`: giro de cabeza y orejas hacia un objetivo.
- `snort`: breve movimiento de hocico y cuello.
- `guard`: postura firme, elevación del cuello y brillo sutil del cuerno.
- `rest`: flexión de patas y cuello en reposo.

## Reglas técnicas
- Cada cubo debe tener UV propio documentado o compartir solo una región de material deliberadamente.
- No reutilizar nombres de huesos de otras criaturas si sus pivotes o semántica difieren.
- Mantener pivotes en articulaciones; evitar animar geometría rígida desde `root`.
- Validar UV bounds y solapamientos, inspeccionar costuras en Blockbench y revisar todas las animaciones con el renderer GeckoLib.
- Crear un `manifest.json` con estado `modeling` solo cuando exista geometría real. Hasta entonces conservar `concept`.
- No marcar `in_game_verified` sin prueba en Minecraft 1.21.4 con dos clientes.

## Criterios de aprobación artística
- Debe leerse como criatura de Minecraft desde lejos y como criatura anime 3D al acercarse.
- Ojos, cuerno, placas del cuello y silueta de patas deben distinguirse sin depender de partículas.
- El marmoleado debe seguir el volumen y no parecer ruido aleatorio ni una capa plana.
- La criatura debe seguir siendo reconocible sin efectos, armadura ni montura.
