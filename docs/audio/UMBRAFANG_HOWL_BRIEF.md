# Umbrafang — brief de audio del Aullido del Eclipse

## Identidad sonora
- Evento semántico: `umbrafang.howl`.
- Reproducción posicional centrada en la entidad, no en el jugador que pulsa la tecla.
- Carácter: aullido grave, resonante y sobrenatural; ascenso tonal progresivo y caída suave, con aire y armónicos ásperos.
- Duración objetivo: aproximadamente 2 segundos.
- El archivo OGG se genera de forma determinista durante el build desde `tools/generate_audio.py`; no se distribuye WAV temporal.

## Contrato Paper → Fabric
- Paper autoriza el evento únicamente si el propietario está montado en su Umbrafang.
- F (intercambiar manos) activa el aullido con enfriamiento de 100 ticks.
- El canal `aetherium:entity_audio` transmite UUID y `umbrafang.howl` solo a clientes que siguen a la entidad.
- El cliente valida UUID, especie `aetherium:umbrafang`, cooldown y disponibilidad del mundo antes de reproducirlo.
- El evento de audio tiene prioridad alta para no quedar oculto por cues ambientales de menor prioridad.
- La animación `animation.umbrafang.howl` se sincroniza mediante el estado de conducta `howl`.

## Revisión pendiente
- Ajustar mezcla, distancia y volumen escuchando en Minecraft con y sin otros sonidos de criaturas.
- Confirmar sincronización en clientes con distinta latencia y durante cambios de dimensión.
- No marcar audio in-game verified hasta realizar la prueba real.
