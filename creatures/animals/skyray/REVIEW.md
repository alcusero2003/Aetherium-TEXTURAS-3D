# Revisión técnica — Skyray y cría

Estado: modeling. Este pase crea blockout geométrico y clips iniciales; no equivale a aprobación artística ni integración runtime.

## Adulto
- Disco corporal aplanado y ancho; cabeza corta orientada al frente.
- Aletas pectorales continuas en tres segmentos articulados por lado.
- Cola estabilizadora de tres segmentos.
- Núcleo dorsal y ojos como piezas separadas.
- Clips: idle_float, glide, flap_up, turn_left, turn_right, dive, land, alert.

## Cría
- Rig y geometría propios a escala reducida.
- Disco más compacto y redondeado, aletas cortas y cola reducida.
- Clips propios juvenile_idle y juvenile_swim.
- No hereda rol de montura.

## Límites de esta entrega
- Atlas 128x128 generado por script durante build; la textura generada requiere inspección visual.
- UV usa regiones reservadas por hueso y debe revisarse en Blockbench antes de aprobación.
- No hay renderer Fabric ni identidad Paper/runtime.
- No se han probado colisiones, vuelo, red ni visualización en Minecraft.

## Gate siguiente
Revisar silueta y pivotes en Blockbench, comprobar UV/costuras y capturar cinco ángulos. Después integrar renderer y protocolo solo cuando exista entidad Paper y estados autoritativos.
