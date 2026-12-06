# Revisión técnica — Skyray adulto y cría

Estado: **controlador de vuelo Paper implementado y CI aprobada; prueba en juego pendiente**.

## Adulto — aetherium:skyray
- Portador visual: Allay. Solo se sustituye cuando Paper sincroniza el UUID con el ID exacto aetherium:skyray.
- Silueta: disco romboidal ancho, cabeza corta, lóbulos cefálicos, aletas pectorales articuladas en segmentos y cola estabilizadora segmentada.
- Clips: idle_float, glide, flap_up, turn_left, turn_right, dive, land, alert.
- Debe ser montura aérea nivel 26. El controlador Paper ahora gestiona dueño, WASD, ascenso, descenso, planeo, sprint y energía persistente; CI Paper aprobada en run 47587102289; siguen pendientes pruebas reales de colisiones/estabilidad.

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
1. CI Paper y pruebas unitarias del vector de vuelo: aprobadas en run 47587102289 (commit b1a13ddb7e7f372e6a8d43184282940b0d3bef65).
2. Probar colisiones con paredes/techos, límites de altura y borde del mundo.
3. Verificar persistencia/limpieza en muerte, unload, desconexión, desmontaje y cambio de mundo.
4. Revisar UV, silueta y materiales en Blockbench.
5. Probar Minecraft Java 1.21.4 con clientes Fabric y vanilla, incluyendo tracking tardío.

La compilación confirma integración técnica, no calidad artística ni vuelo funcional.


## Controlador de vuelo Paper — 2026-12-06

El Bestiario ahora incorpora `SkyrayFlightController`: UUID del dueño en PDC, entrada de pasajero mediante `PlayerInputEvent`, WASD horizontal, Espacio asciende, S desciende, sprint acelera, Shift desmonta, energía persistente 0–100 y descenso automático con recuperación al agotar energía. La cría no se registra como montura. La CI de Paper terminó correctamente (run 47587102289; artefacto Paper 0.1.0, SHA-256 149ea0a8cbdfa620f8f458784dc804c16eaa3d33293030b8782cac948bc3d0ca). La prueba de colisiones/estabilidad en servidor real sigue pendiente; no se marca como vuelo verificado.


## Acabado de atlas — 2026-12-06

El generador de atlas ahora incorpora un manto romboidal central por planos escalonados, surcos branquiales en el vientre, rayos de aleta en segmentos y bandas del estabilizador caudal. Se mantiene el pixel art nítido, sin degradados borrosos ni emisión excesiva; adulto y cría comparten lenguaje material con proporciones y coloración juvenil diferenciadas. Las coordenadas se mantienen dentro de las regiones UV documentadas del modelo 128×128. La compilación y la revisión visual en Blockbench/Minecraft deben confirmar el resultado antes de elevar el estado a verificado.

## Refinamiento de animación — 2026-12-06

- Adulto: seguimiento secundario de cabeza, cola segmentada y puntas de aleta en reposo, planeo y aleteo.
- Cría: cabeceo suave, cola en dos segmentos y puntas de aleta articuladas en reposo/nado, con amplitud reducida y ritmo juvenil.
- El clip `flap_up` dura 0,9 s; todos sus keyframes quedan dentro de ese intervalo.
- La validación CI detectó inicialmente cuatro keyframes fuera del intervalo; se corrigieron antes de volver a compilar.
- La geometría y UV continúan sujetas a revisión visual Blockbench; el CI solo valida estructura, referencias de huesos y tiempos.

