# Kirin de Jade — revisión de producción

Fecha: 2026-12-05  
Estado: `integrating` — blockout, atlas 128×128, siete clips y renderer de caballo species-gated integrados; revisión artística y prueba en juego pendientes.

## Identidad visual objetivo
- Especie: `aetherium:kirin_jade`.
- Silueta: montura equina de inspiración qilin, cuerpo compacto y noble, cuello elevado, cuerno central, orejas expresivas, crin por placas y cola articulada.
- Materiales: jade verde con marmoleado por planos, vientre y hocico más claros, cuerno/crin con acentos minerales, pezuñas oscuras y ojos expresivos. Evitar que el verde se convierta en una masa plana uniforme.
- Dirección: anime 3D dentro de Minecraft, volúmenes cúbicos/facetados y pixel-art nítido.

## Auditoría estática realizada
- JSON de geometría y animaciones parseables.
- Rig: 20 huesos y 24 cubos; nombres de huesos únicos.
- Todas las referencias de padres resuelven.
- Las cajas UV calculadas para el atlas 128×128 quedan dentro de sus límites; no se detectaron islas fuera del atlas.
- Siete clips: `idle`, `walk`, `trot`, `look`, `snort`, `guard`, `rest`.
- Los diez huesos animados referenciados existen en el rig.
- `KirinJadeModel` y `KirinJadeAnimatable` están registrados en la ruta compartida de renderer de caballo, con selección por UUID e identidad Paper.
- Paper incluye `KirinJadePilot`, identidad `aetherium:kirin_jade` y comando `/eonariskirin spawn|info`.

## Revisión visual todavía pendiente
- No se abrió Blockbench en esta sesión: no se certifican costuras, orientación visual de caras, pivotes ni proporciones desde viewport.
- Inspeccionar frontal, perfil, espalda y tres cuartos; confirmar que el cuerno no se mezcla con la crin y que las patas/pezuñas se leen separadas.
- Revisar el atlas en Blockbench y aumentar contraste entre jade base, vetas, sombras, hocico, cuerno y crin si hace falta.
- Reproducir los siete clips y corregir cualquier penetración entre cuerno, orejas, crin, cuello y patas.
- Probar en Minecraft 1.21.4 con cliente Fabric y cliente vanilla simultáneos; confirmar que solo la entidad con species_id Kirin usa el renderer custom.

## Criterio de salida
No cambiar a `in_game_verified` hasta completar revisión Blockbench, guardar capturas reales en `preview/` y superar la prueba multicliente. La validación estática y CI no equivalen a aprobación artística.
