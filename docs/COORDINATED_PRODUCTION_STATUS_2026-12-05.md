# AETHERIUM — estado coordinado de producción visual
Fecha de corte: 2026-12-05

Este documento complementa el plan de despliegue visual. Para el estado de implementación prevalece el registro compartido por `species_id`; los builds prueban empaquetado y validación automática, no calidad visual en juego.

## Pilotos sincronizados

| Especie | Bestiario / Paper | Mod Fabric | Assets | Estado |
|---|---|---|---|---|
| `aetherium:jade_whisperfox` | Identidad Paper, conducta piloto y EÓNARIS | Renderer GeckoLib condicionado por identidad Paper | 20 huesos, 42 cubos, 6 clips, atlas 128×128 | `texturing`; repintado de contraste/rostro y prueba in-game pendientes |
| `aetherium:kirin_jade` | Aún sin entidad Paper runtime | Sin renderer runtime | Blockout 20 huesos/24 cubos, atlas 128×128 y 7 clips prototipo | `texturing`; necesita pase visual, renderer y piloto Paper |
| `aetherium:solaryn` | Piloto de spawn/identidad Paper; sincroniza estados básicos | Renderer GeckoLib sobre caballo, limitado a UUID reconocido por Paper | Geometría inicial 24 huesos, atlas 128×128 y 7 clips | `texturing`; falta completar conducta, vínculo EÓNARIS y habilidad Paso del Alba |
| `aetherium:umbrafang` | Piloto Paper con identidad y controlador de montura; stamina persistente, salto/embestida y aullido | Renderer GeckoLib sobre lobo, limitado a UUID reconocido por Paper | Geometría 27 huesos/30 cubos, atlas 128×128, 6 clips y aullido | `integrating`; falta validación visual y pruebas reales de control |

## Evidencia de compilación

- Texturas 3D: commit `11a3a97c3c2f52f262cf33ad586b815d4cc953ea`, GitHub Actions run [47540976117](https://github.com/alcusero2003/Aetherium-TEXTURAS-3D/actions/runs/47540976117), todos los pasos completados correctamente: registro visual, UV, referencias de huesos/animaciones, build Fabric, verificación de recursos del JAR y subida del artefacto.
- Artefacto: `Aetherium-Texturas-3D-client`, SHA-256 `03c9895dd7da71988dea6d01d3f0a86de1b54c2f7f70cc2a719a16d9dd67ea54`.
- Bestiario: validación del registro y build Paper completados correctamente en los runs 47540887381 y 47540887345.

## Correcciones de estado

- Umbrafang ya no está pendiente de identidad Paper ni de registro de renderer: ambos existen. El piloto Paper incluye controlador de montura; no describirlo como un simple lobo cosmético.
- Solaryn tiene renderer registrado y piloto Paper de identidad/spawn; su comportamiento avanzado y Paso del Alba siguen pendientes.
- Kirin tiene blockout y recursos prototipo, pero no renderer ni runtime Paper. No confundirlo con una montura lista para usar.
- Zorrito tiene renderer y piloto Paper, pero su atlas todavía necesita más contraste en pelaje, jade, rostro y colas.

## Siguiente secuencia de trabajo

1. **Cerrar el lote visual existente:** repintar Zorrito y Kirin, corregir lectura de materiales y documentar UV/pivotes. No rehacer geometría útil.
2. **Completar Kirin de punta a punta:** renderer GeckoLib condicionado por species ID, piloto Paper y contrato de identidad/animaciones; después build y pruebas.
3. **Completar Solaryn:** sincronizar la habilidad Paso del Alba desde Paper con coste y cooldown autoritativos, terminar conducta/ecología y vínculo EÓNARIS.
4. **Pulir Umbrafang:** revisar anatomía y atlas, probar montura, stamina, salto y aullido con clientes conectados.
5. **Expandir el catálogo por familias:** Skyray y Dracónido Ónice (rigs de vuelo/alas), luego monturas terrestres/restantes; después fauna pequeña, NPCs y hostiles/jefes. Cada especie recibe identidad visual propia, no un recolor genérico.

## Requisitos globales

- Estilo anime 3D dentro de Minecraft: pixel-art nítido, geometría cúbica/facetada, volumen por capas, rostros expresivos y materiales pintados por planos.
- Aplicar a fauna, domésticos, salvajes, neutrales, monturas, hostiles, demonios, jefes y NPC de facciones, tanto existentes como futuros.
- Paper es autoridad de identidad, IA, conducta, combate y persistencia. Fabric es opcional y solo mejora la representación.
- Jugadores sin Fabric conservan el fallback vanilla; nunca exigir el mod para entrar al servidor.
- `in_game_verified` exige revisión real en Blockbench y pruebas Minecraft Java 1.21.4 con cliente Fabric y cliente vanilla. No se infiere de un build verde.
