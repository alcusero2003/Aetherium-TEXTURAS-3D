# Kirin de Jade — atlas 128×128

Estado: **primer PNG real cargado** en `textures/kirin_jade.png`. Este mapa documenta las islas previstas por el blockout actual; no sustituye la revisión de cada cara en Blockbench.

| Región UV base | Pieza | Material / intención |
|---|---|---|
| x0–40, y0–18 | torso | pelaje marfil, sombras cálidas bajo el vientre |
| x48–68, y0–12 | cuello | pelaje marfil con sombra fría |
| x72–94, y0–11 | cabeza | marfil; máscara suave jade en sienes |
| x96–110, y0–6 | hocico | marfil cálido, nariz verde oscuro |
| x112–120, y0–7 | cuerno | jade profundo, vetas menta, inclusión clara |
| x64–70, y24–28 | oreja izquierda | interior rosa arcilla apagado |
| x72–78, y24–28 | oreja derecha | interior rosa arcilla apagado |
| x0–8, y24–31 | pata delantera izquierda | marfil con sombra de articulación |
| x16–24, y24–31 | pata delantera derecha | marfil con sombra de articulación |
| x32–40, y24–31 | pata trasera izquierda | marfil con sombra de articulación |
| x48–56, y24–31 | pata trasera derecha | marfil con sombra de articulación |
| x80–90, y24–28 | melena 1 | jade medio, veta diagonal |
| x96–106, y24–28 | melena 2 | jade profundo, veta ramificada |
| x112–122, y24–28 | melena 3 | jade medio, inclusión oro viejo mínima |
| x0–16, y40–48 | cola | marfil; penacho jade en punta |
| x24–36, y40–44 | punta de cola | jade y marfil |
| x48–54, y40–43 | pezuña delantera izquierda | piedra verde oscura |
| x64–70, y40–43 | pezuña delantera derecha | piedra verde oscura |
| x80–86, y40–43 | pezuña trasera izquierda | piedra verde oscura |
| x96–102, y40–43 | pezuña trasera derecha | piedra verde oscura |
| x0–8, y56–59 | ojo izquierdo | iris, pupila y brillo de lectura frontal |
| x8–16, y56–59 | ojo derecho | simétrico, con variación mínima de brillo |
| x16–20, y56–58 | mejilla izquierda | rubor/sombra cálida |
| x24–28, y56–58 | mejilla derecha | rubor/sombra cálida |

## Reglas de pintura

- Pixel-art con bordes limpios y sombreado por planos; sin blur ni ruido aleatorio.
- Jade opaco y mineral: vetas principales de 2–5 px, ramas de 1–2 px e inclusiones aisladas de 1 px.
- Ojos expresivos de lectura clara a distancia: iris jade/ámbar, pupila oscura y un brillo pequeño; evitar ojos planos estilo anime 2D.
- Mantener continuidad en costuras entre caras del mismo cubo; validar en Blockbench con checker temporal.
- No usar emisión general. Reservar brillo para inclusiones y efectos activados por habilidad.
- Mantener más del 60% de cada pieza como color base para legibilidad desde lejos.

## Animaciones incluidas en el primer set

`idle`, `walk`, `trot`, `look`, `snort`, `guard`, `rest`.

Los clips usan keyframes temporales explícitos (no expresiones MoLang en valores de rotación). Falta revisar pivotes, interpolación y transiciones en GeckoLib real.

## Pendientes antes de integrar

1. Confirmar despliegue UV por cara en Blockbench.
2. Revisar iris/pupilas/brillos y costuras del PNG real.
3. Ajustar pivotes e interpolación de los siete clips en Blockbench/GeckoLib.
4. Capturar vistas frontal, lateral y trasera.
5. Integrar renderer/entidad solo después de validar compatibilidad.
6. Probar escala y movimiento junto al jugador y al Zorrito Susurrante de Jade.

**Estado honesto:** atlas y blockout están en el repositorio; el Kirin aún no está integrado ni verificado dentro del juego.


## Pase de contraste generado durante build

El script `tools/generate_kirin_jade_atlas.py` parte del PNG base y genera una variante de producción para el JAR:
- Cuerno: jade profundo → jade medio → inclusión menta y veta facetada.
- Tres placas de melena: valores distintos y vetas escalonadas no idénticas.
- Cuatro pezuñas: piedra verde carbón con plano superior de luz.
- Ojos: dos islas `anime_eyes` de 8×8 con esclerótica cálida, iris jade, pupila oscura y brillos.
- Mejillas: sombra cálida con borde frío discreto.

El PNG generado, la geometría y las animaciones se incluyen en el JAR como recursos preparados. **El renderer del Kirin todavía no está registrado**: empaquetar recursos no significa integración runtime. La validación automática comprueba que el JAR contiene los recursos y que las islas oculares tienen detalle cromático; Blockbench y la prueba dentro de Minecraft siguen pendientes.
