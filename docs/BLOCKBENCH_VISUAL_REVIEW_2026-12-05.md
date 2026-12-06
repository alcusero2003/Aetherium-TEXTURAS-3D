# Revisión visual previa a Blockbench — 2026-12-05

Rama auditada: `feature/fabric-visual-client-foundation`

## Alcance y limitación

Esta revisión inspecciona los PNG de atlas y los JSON de geometría/animación directamente desde el repositorio. **No es una sesión de Blockbench**: no se abrió la aplicación, no se renderizaron los modelos en su viewport y no se guardó un archivo `.bbmodel`. Por tanto, no se certifican costuras visibles, normales, caras ocultas, pivotes en movimiento ni aspecto final en perspectiva.

## Resultados estructurales

| Especie | Huesos | Cubos | Animaciones | UV fuera de atlas | Padres inexistentes | Huesos animados inexistentes |
|---|---:|---:|---:|---:|---:|---:|
| Zorrito Susurrante de Jade | 20 | 42 | 6 | 0 | 0 | 0 |
| Kirin de Jade | 20 | 24 | 7 | 0 | 0 | 0 |

- Ambos modelos declaran atlas de 128×128.
- Los rectángulos UV calculados con el esquema de caja estándar quedan dentro del atlas y no presentan intersecciones entre las cajas UV comprobadas.
- Todos los padres de huesos existen.
- Todos los huesos referenciados por las pistas de animación existen en sus geometrías.
- Esto es una comprobación estática; no sustituye la importación real en Blockbench ni la reproducción de animaciones en GeckoLib.

## Inspección visual de los atlas PNG

### Zorrito Susurrante de Jade

- El atlas tiene una base clara marfil/crema con zonas pequeñas de jade y detalles oscuros.
- La distribución se ve ordenada a escala de atlas, pero el color claro domina mucho la lectura general.
- Pendiente en Blockbench: comprobar que el pelaje no parezca una superficie plana; reforzar sombras por planos, transiciones de volumen en hocico/mejillas y contraste entre pelaje, jade mineral y zonas oscuras.
- Revisar especialmente ojos, orejas, placas dorsales y anillos de cola desde frente, perfil y tres cuartos.
- Verificar que las vetas de jade sigan la forma de las placas y no se corten en las costuras UV.

### Kirin de Jade

- El atlas está dominado por tonos marfil muy claros; las zonas verdes aparecen pequeñas y separadas.
- La lectura preliminar es demasiado pálida para distinguir con claridad pelaje, crin, cuerno y pezuñas a distancia normal de juego.
- Pendiente en Blockbench: aumentar contraste de materiales sin oscurecer toda la criatura; reservar jade profundo para cuerno, crin y placas; diferenciar pezuñas y hocico con tonos propios.
- Revisar que los ojos volumétricos y mejillas no queden ocultos por la cabeza/cuello desde el ángulo frontal y tres cuartos.
- Comprobar que la crin escalonada se lea como placas minerales superpuestas y no como una línea fina.

## Verificación manual requerida en Blockbench

1. Importar cada `model.geo.json` como geometría Bedrock y asignar el PNG correspondiente.
2. Inspeccionar frente, perfil, espalda, vista superior y tres cuartos.
3. Activar la visualización UV y revisar cada isla, costuras y caras pequeñas; confirmar que el atlas corresponde a la versión exacta del modelo.
4. Revisar pivotes de cabeza, orejas, patas, cola, cuerno y crin.
5. Reproducir todos los clips y comprobar deformaciones, intersecciones y saltos de pivote.
6. Exportar una captura del modelo y del UV layout para aprobar el acabado artístico.
7. Después, probar el renderer GeckoLib en Minecraft 1.21.4.

## Estado

- Geometría y UV: **preflight estático aprobado** para límites y estructura básica.
- Compatibilidad de referencias de animación: **preflight estático aprobado**.
- Acabado visual: **pendiente de revisión real en Blockbench**.
- Integración y verificación en juego: **pendiente**.
- Ninguna de las dos criaturas debe marcarse como `in_game_verified`.
