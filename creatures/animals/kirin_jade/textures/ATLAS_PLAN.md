# Kirin de Jade — atlas 128×128

Estado: planificación de pintura. El PNG aún no existe. Este mapa acompaña al primer blockout de `model.geo.json`; comprobar cada cara en Blockbench antes de pintar detalles finales.

| Región UV inicial | Pieza | Material / intención |
|---|---|---|
| x0–40, y0–18 | torso | pelaje marfil, sombras cálidas bajo el vientre |
| x48–68, y0–12 | cuello | pelaje marfil con sombra fría |
| x72–94, y0–11 | cabeza | marfil; máscara suave jade en sienes |
| x96–110, y0–6 | hocico | marfil más cálido, nariz verde oscuro |
| x112–120, y0–7 | cuerno | jade profundo, vetas menta, una inclusión clara |
| x64–70, y24–28 | oreja izquierda | interior rosa arcilla apagado |
| x72–78, y24–28 | oreja derecha | interior rosa arcilla apagado |
| x0–8, y24–31 | pata delantera izquierda | marfil con sombra de articulación |
| x16–24, y24–31 | pata delantera derecha | marfil con sombra de articulación |
| x32–40, y24–31 | pata trasera izquierda | marfil con sombra de articulación |
| x48–56, y24–31 | pata trasera derecha | marfil con sombra de articulación |
| x80–90, y24–28 | placa de melena 1 | jade medio, veta diagonal |
| x96–106, y24–28 | placa de melena 2 | jade profundo, veta ramificada |
| x112–122, y24–28 | placa de melena 3 | jade medio, inclusión oro viejo mínima |
| x0–16, y40–48 | cola | marfil; penacho jade en punta |
| x24–36, y40–44 | punta de cola | jade y marfil |
| x48–54, y40–43 | pezuña delantera izquierda | piedra verde oscura |
| x64–70, y40–43 | pezuña delantera derecha | piedra verde oscura |
| x80–86, y40–43 | pezuña trasera izquierda | piedra verde oscura |
| x96–102, y40–43 | pezuña trasera derecha | piedra verde oscura |

## Reglas de pintura
- Pixel-art con bordes limpios y sombreado por planos; sin blur ni ruido de píxeles aleatorio.
- El jade debe ser opaco y mineral. Vetas principales de 2–5 px, ramas de 1–2 px e inclusiones aisladas de 1 px.
- Los ojos anime volumétricos se añadirán en una pasada de geometría y UV posterior; no dibujar ojos en una cara que no esté orientada hacia cámara.
- Mantener continuidad en las costuras entre caras del mismo cubo; validar en Blockbench con checker temporal.
- No usar emisión general. Reservar brillo para una pequeña inclusión del cuerno y efectos activados por habilidad.
- Mantener más del 60% de cada pieza como color base para que la criatura siga legible desde lejos.

## Pendientes antes de integrar
1. Confirmar despliegue real de UV por cara en Blockbench.
2. Pintar y exportar `textures/kirin_jade.png` a 128×128.
3. Añadir clips GeckoLib y revisar pivotes.
4. Capturar vista frontal, lateral y trasera.
5. Probar escala y movimiento junto al jugador y al Zorrito Susurrante de Jade.
