# Pase artístico correctivo — Zorrito y Kirin de Jade

Este documento convierte los hallazgos de la revisión estática del 5 de diciembre de 2026 en tareas de producción. No reemplaza una revisión de viewport en Blockbench.

## Prioridad 1 — Zorrito Susurrante de Jade

### Problema observado
El atlas de 128×128 tiene mucha superficie crema y pequeñas regiones jade. En la vista de atlas la distribución parece ordenada, pero el contraste de materiales debe reforzarse para que la criatura no se lea como un zorro pálido con adornos verdes.

### Cambios de pintura requeridos
- Separar tres masas cromáticas: pelaje marfil cálido, sombras de pelaje gris-beige/frías y jade verde mineral profundo.
- En el lomo y las placas dorsales, crear un gradiente por planos con al menos tres valores de jade: sombra profunda, medio mineral y reflejo menta apagado.
- Añadir vetas marmoleadas ramificadas siguiendo cada placa; no usar ruido uniforme ni repetir la misma veta en todas las piezas.
- Aumentar la separación de las dos colas con sombras de contacto entre segmentos y puntas minerales más oscuras.
- En cara, reservar valores oscuros para nariz/pupila; ojos con iris jade de 2–3 tonos y brillos pixelados pequeños. No dejar que el marfil de mejillas y hocico se funda en una sola mancha.
- Orejas: interior más oscuro y borde de pelaje iluminado para que la silueta se lea desde perfil.

### Revisión geométrica en Blockbench
- Verificar que el hueso anime_eyes quede delante de la cabeza y no se oculte al girar.
- Comprobar separación visual de tail_left y tail_right en frontal, perfil y tres cuartos.
- Revisar placas dorsales, espinas y bandas de cola para evitar intersecciones o píxeles estirados.

## Prioridad 2 — Kirin de Jade

### Problema observado
El atlas se ve demasiado pálido: marfil domina y las superficies de jade ocupan poca área visual. Se corre el riesgo de que cuerno, crin, hocico y pezuñas se confundan.

### Cambios de pintura requeridos
- Mantener marfil como material dominante, pero introducir sombras beige frías bajo cuello, vientre y articulaciones.
- Reforzar el jade profundo en cuerno y crin escalonada; cada placa debe tener sombra, tono medio y plano de luz.
- Dar al cuerno una lectura mineral: base verde profunda, banda media jade y punta más clara, con dos o tres vetas facetadas.
- Diferenciar pezuñas con tono carbón verdoso o piedra oscura, no con el mismo marfil del pelaje.
- Definir hocico con sombra suave pixelada y nariz oscura pequeña.
- Asegurar que los ojos tengan iris, pupila y brillos legibles; mejillas con un tono intermedio para que sobresalgan sin parecer maquillaje plano.
- Añadir pequeñas sombras de contacto entre mechones de la crin y cuello.

### Revisión geométrica en Blockbench
- Comprobar que horn_main no atraviese la frente y que su pivote permita la animación sin separarse.
- Inspeccionar mane_jade desde ambos lados y vista superior; las placas deben tener volumen y no parecer una línea delgada.
- Revisar los cuatro cascos y que los huesos hijos acompañen correctamente las patas.
- Revisar ojos y mejillas en frontal y tres cuartos.

## Parámetros de acabado compartidos
- Mantener textura pixel-art con nearest-neighbor; nada de blur ni degradado suave.
- Conservar lectura Minecraft: planos escalonados, cubos y facetas; evitar superficies lisas tipo plástico.
- Reservar brillos muy claros para puntos pequeños; no iluminar toda la superficie jade.
- Las vetas deben ocupar menos del 40% de cada superficie marmoleada y seguir la anatomía.
- Evaluar primero a escala de juego (no solo zoom de atlas).

## Criterios de aprobación
1. Silueta reconocible sin partículas ni efectos.
2. Tres materiales distinguibles a distancia normal.
3. Ojos y hocico legibles en vista frontal y tres cuartos.
4. Sin costuras UV visibles, estiramientos, caras sin textura ni intersecciones.
5. Clips idle/walk/look/guard reproducidos sin saltos de pivote.
6. Capturas Blockbench: frontal, perfil, espalda, tres cuartos y UV layout.
7. Prueba GeckoLib dentro de Minecraft 1.21.4 antes de marcar in_game_verified.

## Estado actual
El primer subpaso de pintura del Zorrito ya está automatizado: `tools/generate_jade_whisperfox_atlas.py` conserva el atlas base y pinta las dos islas UV `anime_eyes` (8×8 cada una) con borde mineral, esclerótica marfil, iris jade por capas, pupila y brillos pixelados. El script se ejecuta durante `processResources` y el PNG generado se empaqueta en el JAR. Esto corrige únicamente los ojos; no equivale al repintado completo del pelaje, placas dorsales y colas. El Kirin sigue pendiente de repintado de contraste. No se ha validado visualmente en Blockbench ni dentro de Minecraft.