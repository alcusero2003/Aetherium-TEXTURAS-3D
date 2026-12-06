# Lote sincronizado de seis entidades — 2026-12-06

## Alcance

Este lote coordina un único cliente Fabric 1.21.4 con seis objetivos visuales:

1. Zombi — Plaga Antigua (minecraft:zombie).
2. Esqueleto — Sepulcro Real (minecraft:skeleton).
3. Creeper — Núcleo de Ruina (minecraft:creeper).
4. Araña — Viuda de Obsidiana (minecraft:spider).
5. Ahogado — Abisal de Sal (minecraft:drowned).
6. Skyray — Mantarraya Celeste (aetherium:skyray; la cría aetherium:skyray_calf usa identidad/render separado).

Las cinco familias vanilla son capas visuales opcionales. No son especies AETHERIUM, no se agregan al conteo de 40 especies ni reciben huevos del Zoológico. Se conservan tipos de entidad, IA, atributos, navegación, hitboxes, ataques, drops, equipo, estados y comportamiento originales. Los clientes sin Fabric mantienen el render vanilla.

## Estado técnico actual

| Objetivo | Integración existente | Pendiente |
|---|---|---|
| Zombi | Capa aditiva registrada para zombie base; corona ósea rota, placas de mejilla/mandíbula, collar corroído, hombreras asimétricas, costillas y espina dorsal superpuestas | Variantes husk/zombie villager, revisión UV/Blockbench y juego |
| Esqueleto | Capa aditiva registrada para skeleton base; geometría específica de Sepulcro Real | stray/bogged/wither skeleton, revisión UV/Blockbench y juego |
| Creeper | Capa aditiva registrada; placas de jade/musgo y grietas, más núcleo cristalino frontal compacto con faceta interior y dos hombros minerales; copia transformaciones del modelo vanilla | revisar visibilidad frontal/lateral, swelling, clipping, prueba de fuse/charged y juego |
| Araña | Capa aditiva registrada; placas de cefalotórax/abdomen, brazalete por articulación y dos bandas de quitina por pata siguiendo dirección local de las ocho patas vanilla | revisar simetría, poses walk/scuttle, clipping, cave spider, UV y juego |
| Ahogado | Capa aditiva registrada para drowned base; geometría marina diferenciada de la del esqueleto | revisión de equipo/tridente, overlays y juego |
| Skyray | Identidad Paper, controlador de vuelo autoritativo, renderer Fabric por UUID/especie y sincronización de comportamiento | colisiones, chunks, desconexión/dimensiones, revisión Blockbench y prueba multicliente |

Los cinco renderers hostiles son feature layers decorativas sobre renderers vanilla; no sustituyen la geometría vanilla completa. Las capas de zombi, esqueleto y ahogado siguen transformaciones de cabeza/torso; creeper sigue cabeza/cuerpo (incluida la transformación vanilla de swelling); araña sigue cabeza, tórax, abdomen y las ocho patas. La capa actual de patas de araña es un primer pase segmentado (brazalete + dos bandas por pata), todavía no aprobado visualmente. Ninguna de estas capas amplía deliberadamente la hitbox ni modifica gameplay.

## Dirección artística

- Zombi: piel enferma por planos pixelados, vendas/costuras, hueso expuesto, cuero corroído y pequeños focos de corrupción jade.
- Esqueleto: hueso marfil, médula oscura, bronce gastado y runas jade; silueta ósea limpia.
- Creeper: musgo/jade, placas cúbicas, grietas de obsidiana y núcleo arcano contenido; rostro reconocible.
- Araña: cefalotórax y abdomen separados, quitina carbón/rojo, articulaciones segmentadas y ojos puntuales.
- Ahogado: armadura marina teal, algas, percebes, coral/conchas y equipo oxidado.
- Skyray: disco romboidal ancho, aletas pectorales articuladas, cola segmentada, índigo/cian/ivorio y núcleo luminoso discreto.

## CI y aceptación

- Último commit con CI previamente validado: `6c15e1b097e6aa58c9d8ee43f49ec7a4c9c7ac24`. Los cambios posteriores de segmentación de araña y núcleo del creeper están en validación y no heredan automáticamente ese resultado.
- Pull request Actions run **47609743520**: `completed / success` para el commit anterior. Pasaron generación de cinco sets hostiles, validación de registro, geometría/UV, animaciones, build Fabric y verificación de recursos empaquetados en el JAR. El código nuevo requiere una nueva ejecución.
- Artefacto generado: `Aetherium-Texturas-3D-client`, ID `15970138392`, SHA-256 `0716236490ded765f51d42b29aaa13df72e9f0891765f0c9bb76847c71087b24`.
- Push run **47609738949** seguía `pending` en la última consulta; no se marca como completado.
- El build anterior del lote, run 47586151068, es histórico y no sustituye la validación del commit actual.

Gates obligatorios: generar assets, validar registro/jerarquías/UV/animaciones, compilar Fabric, verificar recursos dentro del JAR, revisar Blockbench y probar Minecraft 1.21.4 con cliente Fabric y cliente vanilla. CI verde confirma compilación y empaquetado, no inspección visual ni prueba dentro del juego. No declarar remasterización final ni `in_game_verified` hasta completar esas comprobaciones manuales.


## Nueva especie en producción — Dracónido Ónice

- ID: `aetherium:drakeling_onyx`; montura neutral de Aeralith.
- Se creó el primer blockout de 23 huesos con cuerpo cuadrúpedo, cuello/cabeza/mandíbula, alas articuladas en raíz y punta, cola segmentada, cuatro patas, cuernos y cresta pectoral.
- Se añadieron siete clips: idle, walk, gallop, glide, flap, land y roar.
- Se documentó la dirección visual: basalto/obsidiana carbón, vetas amatista contenidas, membranas ciruela y reflejos plata fría; anime 3D cúbico/facetado dentro de Minecraft.
- Estado del registro: `modeling`; no hay PNG final, renderer, identidad Paper, huevo de Zoológico ni validación in-game. No habilitar como montura todavía.
- Se incorporó el modelo y sus animaciones a los validadores automáticos de geometría/UV y referencias de huesos/timestamps.

### Build de base verificado

El commit base `bc86ded84aeea01efb133c0c8f18bb8fd3c39403` pasó el workflow de PR `47610818433`: generación de cinco familias vanilla, registro visual, geometría/UV, animaciones, compilación Fabric, verificación del JAR y subida de artefacto. Esta evidencia no equivale a revisión Blockbench ni prueba de juego.


## Actualización de puente Paper/Fabric — 2026-12-06

- Mod cliente: commit base de integración visual 0478f1c71dcbfc6ad5bcddae6ff1623ee86542da; los Actions Push 47615827270 y PR 47615831783 finalizaron success, incluyendo build Fabric y verificador de recursos JAR.
- Runtime Paper: implementación piloto en [Aetherium-bestiario PR #2](https://github.com/alcusero2003/Aetherium-bestiario/pull/2), rama feature/paper-visual-identity-bridge.
- Canales acordados: aetherium:entity_species y aetherium:entity_behavior; los payloads llevan UUID + ID/estado como strings UTF-8 con longitud VarInt.
- Cinco hostiles vanilla: renderer layers aditivas locales, sin cambiar entidades ni gameplay.
- Skyray adulto/cría: el plugin Paper emite identidad para portadores Allay/Bat; el cliente activa renderer solo cuando coincide UUID + species ID.
- El runtime Paper incluye comandos piloto /abestiary spawn skyray <jugador> y /abestiary spawn calf <jugador>.

**Límite:** el plugin recién añadido sincroniza identidad/animación y permite pruebas visuales. No contiene aún el controlador de vuelo/montura, stamina, colisiones especiales ni la progresión de EÓNARIS. Los clientes vanilla deben conservar Allay/Bat y los cinco mobs vanilla originales. No declarar el lote in_game_verified hasta completar la prueba multicliente.
