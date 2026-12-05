# Revisión técnica — Skyray adulto y cría

Estado: **Paper identity pilot + Fabric renderer integrado; vuelo real pendiente**.

## Adulto — aetherium:skyray
- Portador visual: Allay. Solo se sustituye cuando Paper sincroniza el UUID con el ID exacto aetherium:skyray.
- Silueta: disco romboidal ancho, cabeza corta, lóbulos cefálicos, aletas pectorales articuladas en segmentos y cola estabilizadora segmentada.
- Clips: idle_float, glide, flap_up, turn_left, turn_right, dive, land, alert.
- Debe ser montura aérea nivel 26. El vuelo real aún no está implementado.

## Cría — aetherium:skyray_calf
- Portador visual: Bat, con renderer por UUID + species ID.
- Rig juvenil independiente, disco redondeado, aletas cortas y cola reducida.
- Clips: juvenile_idle y juvenile_swim.
- Fauna/compañía, no montura.

## Implementación ya integrada
- Paper: SkyrayPilot, PDC de identidad, /eonarisskyray info y spawn [adult|calf] [jugador].
- Adulto y cría tienen identidades separadas; el comando de spawn es de prueba.
- Paper sincroniza especie y estado de comportamiento al comenzar tracking.
- Fabric: SkyrayRenderer y SkyrayCalfRenderer registrados; Allays y murciélagos normales conservan su apariencia vanilla.
- CI del Bestiario: runs 47578914792, 47578914681 y 47578907170 completados correctamente para el commit bf86c53a7df0feb3f1b441eb586747702957e214.

## Pendiente para cerrar Skyray
1. Controlador de vuelo autoritativo Paper: despegue, ascenso, planeo, giro, descenso y aterrizaje.
2. Energía, velocidad, colisiones, límites de altura, pasajero y propietario.
3. Persistencia y limpieza en muerte, unload, desconexión y cambio de mundo.
4. Revisar UV, silueta y materiales en Blockbench.
5. Probar Minecraft Java 1.21.4 con clientes Fabric y vanilla, incluyendo tracking tardío.

La compilación confirma integración técnica, no calidad artística ni vuelo funcional.
