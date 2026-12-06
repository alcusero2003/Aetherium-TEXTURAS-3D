# Revisión técnica — Skyray adulto y cría

Estado: **controlador de vuelo Paper implementado; CI y prueba en juego pendientes**.

## Adulto — aetherium:skyray
- Portador visual: Allay. Solo se sustituye cuando Paper sincroniza el UUID con el ID exacto aetherium:skyray.
- Silueta: disco romboidal ancho, cabeza corta, lóbulos cefálicos, aletas pectorales articuladas en segmentos y cola estabilizadora segmentada.
- Clips: idle_float, glide, flap_up, turn_left, turn_right, dive, land, alert.
- Debe ser montura aérea nivel 26. El controlador Paper ahora gestiona dueño, WASD, ascenso, descenso, planeo, sprint y energía persistente; requiere CI y pruebas reales de colisiones/estabilidad.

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
1. CI Paper 1.21.4 y pruebas unitarias del vector de vuelo.
2. Probar colisiones con paredes/techos, límites de altura y borde del mundo.
3. Verificar persistencia/limpieza en muerte, unload, desconexión, desmontaje y cambio de mundo.
4. Revisar UV, silueta y materiales en Blockbench.
5. Probar Minecraft Java 1.21.4 con clientes Fabric y vanilla, incluyendo tracking tardío.

La compilación confirma integración técnica, no calidad artística ni vuelo funcional.


## Controlador de vuelo Paper — 2026-12-06

El Bestiario ahora incorpora `SkyrayFlightController`: UUID del dueño en PDC, entrada de pasajero mediante `PlayerInputEvent`, WASD horizontal, Espacio asciende, S desciende, sprint acelera, Shift desmonta, energía persistente 0–100 y descenso automático con recuperación al agotar energía. La cría no se registra como montura. La implementación está pendiente de CI y prueba de colisiones/estabilidad en servidor real; no se marca como vuelo verificado.
