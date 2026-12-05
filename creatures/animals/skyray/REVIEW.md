# Revisión técnica — Skyray adulto y cría

Estado: **renderer_integrated_pending_paper_runtime**. El blockout, los rigs, las animaciones y los renderers Fabric están registrados. No equivale a aprobación artística ni a entidad Paper funcional.

## Adulto — `aetherium:skyray`
- Entidad visual portadora: Allay; el renderer GeckoLib sustituye su aspecto solo si Paper sincroniza el UUID con el ID exacto `aetherium:skyray`.
- Disco corporal romboidal, cabeza corta, aletas pectorales articuladas en tres segmentos por lado y cola estabilizadora segmentada.
- Clips: `idle_float`, `glide`, `flap_up`, `turn_left`, `turn_right`, `dive`, `land`, `alert`.
- El cliente selecciona clips por estado semántico Paper; el movimiento real no debe depender del cliente.

## Cría — `aetherium:skyray_calf`
- Entidad visual portadora: Bat; el renderer GeckoLib sustituye su aspecto solo si Paper sincroniza `aetherium:skyray_calf`.
- Rig y geometría propios, disco redondeado, aletas cortas y cola reducida.
- Clips: `juvenile_idle` y `juvenile_swim`.
- Es fauna/compañía, **no montura**.

## Arquitectura y seguridad
- Paper debe controlar spawn, identidad PDC, IA de la entidad portadora, movimiento, vuelo, energía, colisiones, pasajero, dueño y persistencia.
- Fabric solo dibuja modelo/atlas y reproduce animaciones según los estados recibidos.
- Allays y murciélagos normales conservan sus renderers vanilla; no deben cambiar de aspecto ni comportamiento.
- Los clientes vanilla deben recibir una entidad base segura y jugable sin depender del mod.

## Gates pendientes
1. Implementar piloto Paper adulto y cría con IDs estables y PDC.
2. Sincronizar especie al comenzar tracking y al entrar tarde a la zona; enviar estados de comportamiento.
3. Implementar controlador de vuelo server-authoritative: despegue, ascenso, planeo, giro, descenso, aterrizaje, energía, límites de altura y colisiones.
4. Persistir energía/propietario y limpiar pasajeros/estado ante muerte, unload, cambio de mundo y desconexión.
5. Generar atlas en build y revisar UV/costuras, silueta y pivotes en Blockbench.
6. Probar Minecraft Java 1.21.4 con cliente Fabric y cliente vanilla, incluyendo tracking tardío y límites de vuelo.

## Evidencia actual
- Renderers `SkyrayRenderer` y `SkyrayCalfRenderer` registrados en `AetheriumTexturas3DClient`.
- El renderer adulto usa Allay y la cría Bat como portadores; la sustitución visual está protegida por UUID + species ID.
- Build Fabric exitoso: Actions run [47570643883](https://github.com/alcusero2003/Aetherium-TEXTURAS-3D/actions/runs/47570643883), commit `b377462c36ac1656878eaf1227cda272ca48a43c`.
- La CI confirma compilación y empaquetado, no calidad visual. No hay revisión Blockbench ni prueba in-game registrada.
