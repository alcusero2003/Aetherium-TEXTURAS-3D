# Solaryn — revisión estática inicial

Fecha: 2026-12-05  
Estado: `modeling` — blockout inicial, no aprobado visualmente.

## Comprobaciones realizadas
- Geometría JSON parseable.
- 24 huesos, con nombres únicos.
- Referencias de padres resueltas.
- UV box dentro del atlas declarado de 128×128 según cálculo estático del blockout.
- Siete clips: `idle`, `walk`, `gallop`, `look`, `rear`, `rest`, `dawn_step`.
- Las referencias de huesos de los clips existen en el modelo y los timestamps revisados están dentro de la duración.

## Pendiente
- El PNG de textura `textures/solaryn.png` todavía no existe.
- No se abrió Blockbench; no se certifican costuras, orientación de caras, pivotes ni lectura visual real.
- No hay renderer GeckoLib ni entidad Paper implementados.
- No hay prueba en Minecraft ni multiplayer.

## Criterio para aprobar
Pintar el atlas, inspeccionar frontal/lateral/trasera y UV por cara en Blockbench, ajustar pivotes y transiciones, conectar renderer por `aetherium:solaryn`, implementar comportamiento Paper y ejecutar pruebas con cliente Fabric y vanilla.
