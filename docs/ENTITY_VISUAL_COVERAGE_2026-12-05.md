# Cobertura visual del catálogo AETHERIUM — corte 2026-12-05

Fuente del catálogo narrativo: `Aetherium-bestiario/data/species-v1.json` en `feature/jade-whisperfox-paper-pilot`. Ese archivo declara `design_only_not_implemented`; sus entradas son diseños de especies, no mobs runtime ya implementados.

## Resumen de cobertura comprobada

| Recurso | Estado de evidencia |
|---|---|
| Zorrito Susurrante de Jade | Geometría, atlas y animaciones; renderer GeckoLib por identidad Paper; requiere acabado visual y pruebas en juego |
| Kirin de Jade | Blockout, atlas y siete clips prototipo; renderer GeckoLib registrado y ruta por identidad Paper integrada; requiere revisión visual y prueba in-game |
| Otras 18 especies del catálogo de Bestiario | Diseño narrativo; todavía no deben contarse como modelos/skins runtime de este repositorio |

## Monturas — 10 diseños

| ID | Nombre | Dirección visual que debe guiar el futuro modelo | Estado de assets en este repo |
|---|---|---|---|
| `aetherium:solaryn` | Solaryn, Corcel del Alba | Corcel celestial cúbico, crin marfil-dorada por planos, marcas solares discretas y ojos cálidos | `texturing` — blockout de 24 huesos / 29 cubos, siete clips, atlas 128×128 refinado con islas UV alineadas, renderer GeckoLib y Paso del Alba sincronizado; falta revisión Blockbench y validación in-game |
| `aetherium:kirin_jade` | Kirin de Jade | Ciervo-kirin compacto, cuerno facetado, crin de placas jade y rostro sereno | `integrating` — blockout de 20 huesos / 24 cubos, atlas 128×128, siete clips, renderer GeckoLib en ruta de caballo y piloto Paper con species_id; revisión visual/material pendiente |
| `aetherium:umbrafang` | Umbrafang, Lobo de Eclipse | Lobo de silueta angulosa, pelaje oscuro en mechones escalonados y marcas de eclipse; ojos legibles sin brillo excesivo | `integrating` — rig de 27 huesos / 30 cubos, atlas y seis clips, renderer GeckoLib species-gated; piloto Paper con montura, stamina persistente, pounce y howl sincronizado; falta validar aspecto y controles en juego |
| `aetherium:skyray` | Skyray, Mantarraya Celeste | Cuerpo romboidal ancho, alas-aletas articuladas, patrones de corrientes en pixel-art y vientre luminoso controlado | `integrating` — identidad Paper y renderer Fabric adulto integrados; controlador de vuelo Paper implementado y CI aprobada; pruebas de colisión/estabilidad y revisión visual pendientes |
| `aetherium:drakeling_onyx` | Dracónido Ónice | Dragón joven compacto, placas de obsidiana, membranas facetadas y vapor como efecto contextual | `concept` — sin carpeta de modelo |
| `aetherium:mossback` | Mossback, Coloso Musgoso | Cuadrúpedo robusto, caparazón de tierra en capas, musgo y pequeñas plantas como piezas separadas | `concept` — sin carpeta de modelo |
| `aetherium:mirrordeer` | Ciervo Espejo | Ciervo esbelto con astas cristalinas facetadas y placas reflectantes en tonos fríos | `concept` — sin carpeta de modelo |
| `aetherium:thunderstag` | Astado del Trueno | Cérvido atlético, cuernos ramificados de piedra tormentosa y líneas eléctricas solo en habilidades | `concept` — sin carpeta de modelo |
| `aetherium:abyssal_seahorse` | Hipocampo Abisal | Silueta vertical marina, placas de escama, aletas articuladas y bioluminiscencia puntual | `concept` — sin carpeta de modelo |
| `aetherium:clockwork_griffin` | Grifo de Bronce Astral | Grifo mecánico orgánico, pecho emplumado por capas, alas articuladas y uniones de bronce envejecido | `concept` — sin carpeta de modelo |

## Hostiles — 10 diseños

| ID | Nombre | Dirección visual que debe guiar el futuro modelo | Estado de assets en este repo |
|---|---|---|---|
| `aetherium:the_hollow_choir` | El Coro Hueco | Figura coral de varias máscaras y capas flotantes rígidas; animación sincronizada y silueta reconocible | `concept` — sin carpeta de modelo |
| `aetherium:veil_stalker` | Acechante del Velo | Depredador bajo, extremidades largas segmentadas y manto de placas oscuras | `concept` — sin carpeta de modelo |
| `aetherium:starved_oracle` | Oráculo Hambriento | Humanoide delgado, vestiduras por capas, rostro parcialmente velado y reliquias flotantes | `concept` — sin carpeta de modelo |
| `aetherium:riftmaw` | Fauces de la Grieta | Bestia pesada con mandíbula exagerada, placas fracturadas y grietas internas controladas | `concept` — sin carpeta de modelo |
| `aetherium:ashen_colossus` | Coloso de Ceniza | Gigante de roca y ceniza con grandes planos de armadura mineral y juntas incandescentes puntuales | `concept` — sin carpeta de modelo |
| `aetherium:moonless_matron` | Matriarca Sin Luna | Arácnido espectral con abdomen segmentado, patas articuladas y velo textil oscuro | `concept` — sin carpeta de modelo |
| `aetherium:coral_wraith` | Espectro Coralino | Espíritu marino de coral duro y tejido translúcido por capas; paleta coral y azul abisal | `concept` — sin carpeta de modelo |
| `aetherium:iron_psalmist` | Salmista de Hierro | Caballero ritual de placas de hierro, máscara y símbolos grabados; metal con desgaste direccional | `concept` — sin carpeta de modelo |
| `aetherium:many_eyed_pilgrim` | Peregrino de los Mil Ojos | Entidad encapuchada con ojos repartidos en placas separadas, no como ruido pegado a una textura | `concept` — sin carpeta de modelo |
| `aetherium:worldscar_titan` | Titán de la Cicatriz | Jefe colosal con anatomía por grandes bloques, cicatrices minerales y piezas destructibles como sistema aparte | `concept` — sin carpeta de modelo |

## Orden de implementación recomendado

1. Revisar visualmente el Zorrito y estabilizar el pipeline completo de atlas → Blockbench → GeckoLib → Minecraft.
2. Revisar el Kirin como segunda criatura y convertirlo en referencia de monturas.
3. Cerrar la revisión visual de Solaryn y Umbrafang, ya integrados en el cliente, y validar su variación de anatomía y materiales.
4. Crear Skyray y Dracónido Ónice para validar rigs de vuelo y alas.
5. Continuar con Mossback, Ciervo Espejo, Astado del Trueno, Hipocampo Abisal y Grifo de Bronce Astral.
6. Abordar hostiles por complejidad: Acechante del Velo, Fauces de la Grieta, Salmista de Hierro, Espectro Coralino y luego los jefes de gran escala.

## Regla de honestidad de producción

Un nombre en `species-v1.json` no implica que exista una entidad de juego. Una carpeta de diseño no implica que exista un modelo. Un PNG no demuestra UV correctas. Un build verde no demuestra aspecto correcto. Cada fila cambia de `concept` solo cuando se agregan assets reales; solo pasa a `in_game_verified` tras revisión Blockbench y prueba en Minecraft 1.21.4 con al menos dos clientes.

## Actualización de integración Kirin de Jade — 2026-12-05

El Kirin ya no está en la fase de “sin renderer”: se añadieron `KirinJadeModel` y `KirinJadeAnimatable`, y se amplió la ruta del renderer de caballo para seleccionar Solaryn o Kirin por UUID y `species_id`. El cliente acepta `aetherium:kirin_jade` desde Paper. Animaciones conectadas: idle, walk, trot, look, snort, guard y rest.

El piloto Paper correspondiente ya existe en el repositorio Bestiario: `KirinJadePilot`, comando `/eonariskirin spawn|info`, identidad PDC y envío de especie al comenzar el tracking. El registro compartido marca Kirin como `pilot` en Paper y `integrating` en cliente visual.

**Evidencia:** build Fabric exitoso en run [47542412425](https://github.com/alcusero2003/Aetherium-TEXTURAS-3D/actions/runs/47542412425), artefacto `Aetherium-Texturas-3D-client`, SHA-256 `3393024b49c25a3fbbf74059685f78018738ec85f38f20fc7d18c4f583ab46a3`. El build valida registro, UV, animaciones, compilación y recursos empaquetados. La revisión Blockbench y la prueba Minecraft 1.21.4 siguen pendientes; por tanto, Kirin no es `in_game_verified`.


## Solaryn atlas refinement — 2026-12-05
Se corrigieron las regiones pintadas para seguir las dimensiones de los UV de cada cubo del blockout: torso, pecho, cuello, cabeza, hocico, cresta, orejas, patas, pezuñas, crin, cola, llama, ojos, mejillas y emblema solar. El atlas separa pelaje marfil, sombra cálida, oro/ámbar, llama y pezuña oscura mediante planos escalonados, sin degradados borrosos. La compilación Fabric y el verificador del JAR pasaron en el commit `144e02243d8d46a93d1b23eab88ac87ed977a961` (Actions run `47545821023`). Sigue pendiente inspección artística real en Blockbench y prueba Minecraft 1.21.4; CI no valida costuras ni apariencia desde la cámara del juego.


## Sincronización Solaryn + Kirin + Umbrafang — 2026-12-05

Solaryn cuenta con piloto Paper, identidad PDC, renderer GeckoLib condicionado por especie, atlas 128×128 alineado a las islas UV, siete clips y Paso del Alba sincronizado por Paper/Fabric. El controlador Paper persiste inmediatamente el gasto de energía y envía el estado `dawn_step` a nuevos trackers mientras el efecto sigue activo. Kirin ya tiene piloto Paper y renderer cliente registrado en la ruta compartida de caballo, con siete clips propios. Umbrafang conserva su piloto de lobo, controlador de montura, stamina persistente y aullido sincronizado. Los tres siguen marcados como no verificados en juego: la CI no reemplaza la revisión visual en Blockbench ni las pruebas con clientes Fabric y vanilla.

**Evidencia Fabric más reciente:** run [47546719902](https://github.com/alcusero2003/Aetherium-TEXTURAS-3D/actions/runs/47546719902), commit `a345944c7c7f36038ed2fc0fb052c7570b9bbf88`, artefacto `Aetherium-Texturas-3D-client`, 160352 bytes, SHA-256 `90ab846b5eb7d59cdf02e83d76f5d2411b0cb070f1604904b538f7c0371e0958`.


## Auditoría estática de geometría y animaciones — 2026-12-05

Se parsearon los JSON vigentes de Kirin, Solaryn y Umbrafang y se contrastaron jerarquías, referencias de huesos y límites UV calculados para atlas 128×128:

| Especie | Huesos | Cubos | Clips | Referencias de huesos | Padres | UV fuera del atlas |
|---|---:|---:|---:|---|---|---:|
| Kirin de Jade | 20 | 24 | 7 | Todas resuelven | Todas resuelven | 0 |
| Solaryn | 24 | 29 | 7 | Todas resuelven | Todas resuelven | 0 |
| Umbrafang | 27 | 30 | 6 | Todas resuelven | Todas resuelven | 0 |

Esta es una auditoría estática de JSON, no una inspección de Blockbench: no certifica costuras, orientación visual de caras, intersecciones, pivotes percibidos ni calidad artística. Kirin ya dispone de `creatures/animals/kirin_jade/REVIEW.md` con los gates de revisión visual y prueba multicliente.

### Skyray — blockout inicial coordinado

- Adulto `aetherium:skyray`: geometría 3D inicial con disco romboidal aplanado, cabeza corta, aletas pectorales articuladas en tres segmentos por lado, cola segmentada y núcleo dorsal.
- Cría `aetherium:skyray_calf`: geometría y rig propios, proporciones juveniles y clips independientes; no se considera montura.
- Se añadieron clips GeckoLib prototipo para flotación, planeo, aleteo, giros, descenso, aterrizaje y alerta; la cría tiene `juvenile_idle` y `juvenile_swim`.
- Atlas 128×128 para adulto y cría se genera en build mediante `tools/generate_skyray_atlas.py` y se empaqueta en el mod.
- Validadores de geometría/UV y referencias de huesos/animaciones ahora incluyen ambas especies.
- Estado de ambos: `modeling`. No hay renderer Fabric, runtime Paper ni validación in-game. Requiere revisión Blockbench, costuras/UV y prueba Minecraft 1.21.4 con clientes Fabric y vanilla.


## Política corregida para criaturas vanilla — 2026-12-05

La fauna y los mobs base de Minecraft no forman parte de las 40 especies personalizadas del bestiario AETHERIUM: son entidades normales del juego y conservan sus mecánicas sin recreación ni configuración desde cero. Solo se autoriza rediseño visual para cinco familias hostiles: zombis, esqueletos, creepers, arañas y ahogados. No se altera IA, atributos, hitboxes, navegación, ataques, efectos, drops ni tipos de entidad. El resto de criaturas vanilla conserva sus modelos y texturas originales.

La implementación será visual-only en Fabric, con fallback vanilla para clientes sin el mod. Las variantes (husk, stray, bogged, wither skeleton y cave spider, entre otras enumeradas en la política) deben mantener sus diferencias funcionales. No se añaden como especies AETHERIUM ni como huevos del Zoológico. Fuente canónica: `data/vanilla-mob-visual-policy-v1.json`.

Esta regla reemplaza cualquier indicación anterior que sugiera rediseñar todos los animales, fauna o mobs vanilla.


## Lote conjunto de cinco familias vanilla + Skyray — 2026-12-05

Se trabaja como un solo lote de producción para compartir atlas, validadores y ciclos de CI. Las cinco familias vanilla son rediseños visuales del cliente, no nuevas especies AETHERIUM:
- Zombis: zombie, husk y zombie villager; armaduras rotas, piel por planos, costuras y ojos expresivos.
- Esqueletos: skeleton, stray, bogged y wither skeleton; anatomía ósea articulada, costillas, cráneo y piezas de equipo.
- Creepers: placas cúbicas, grietas y núcleo visual; sin alterar la lógica ni el radio de explosión.
- Arañas: abdomen y cefalotórax diferenciados, patas segmentadas y ojos en piezas separadas.
- Ahogados: anatomía undead marina, algas, coral, conchas y equipo oxidado.

El generador tools/generate_vanilla_hostile_batch.py produce rigs GeckoLib, animaciones y atlas pixel-art 256×256 para las cinco familias. La CI ejecuta generación y validación de geometría/UV y tracks antes del build. Estado actual: **assets generados en CI; renderer por variante aún pendiente**. Hasta entonces los modelos no se consideran visibles en juego.

Skyray se cierra en el mismo lote: su identidad Paper y los renderers Fabric adulto/cría están integrados, pero el vuelo real de montura, energía, colisiones, persistencia y prueba in-game siguen pendientes. El piloto Paper de identidad ha pasado CI; no equivale a vuelo funcional.

Regla común: los cinco grupos vanilla conservan IA, navegación, ataques, hitboxes, drops, equipo, sonidos y entidades originales. Clientes sin Fabric ven los mobs vanilla. Las criaturas AETHERIUM conservan su pipeline propio Paper + GeckoLib.

## Ajuste de animaciones del lote hostil

- Se reemplazó la pista genérica compartida por movimientos específicos por familia: marcha alternada y desplazamiento segmentado de araña, braceo de ataque del zombi, apuntado/disparo del esqueleto, expansión de hinchado del creeper y movimiento de nado/alga del ahogado.
- El validador ahora exige el conjunto de clips propio de cada familia y rechaza clips sin huesos animados.
- Esto mejora la calidad estructural de los recursos, pero no certifica la sincronización con estados vanilla ni el aspecto final en pantalla.
- La integración de renderizado sigue bloqueada hasta disponer de una capa compatible que conserve las capas vanilla de equipo, armadura, objetos en mano y variantes. No se aplica reemplazo global de renderizadores.


## Verificación CI del lote de cinco hostiles + Skyray — 2026-12-06

La ejecución GitHub Actions [47586151068](https://github.com/alcusero2003/Aetherium-TEXTURAS-3D/actions/runs/47586151068) terminó con `success` en los 14 pasos, incluyendo generación de las cinco familias, validación del registro, geometría/UV, animaciones, compilación Fabric y verificación de recursos dentro del JAR. Artefacto `Aetherium-Texturas-3D-client`, ID `15960876677`, 186363 bytes, SHA-256 `b7a6736d393c85427014d284cf83df3778165ca7342e627774f5b7fe690083b5`. Commit validado: `4b6adcc0daddcd4a6864f9458961a41a1a3cb266`.

Esta ejecución valida que los assets generados y los validadores se integran y empaquetan. No valida renderizadores runtime para zombis, esqueletos, creepers, arañas o ahogados: sus modelos todavía no se muestran en juego. Tampoco sustituye revisión visual en Blockbench ni pruebas Minecraft 1.21.4. Skyray adulto/cría conserva sus renderers de identidad ya registrados, pero el vuelo real continúa pendiente.


## Skyray — controlador de vuelo Paper incorporado — 2026-12-06

El repositorio `Aetherium-bestiario` ahora contiene `SkyrayFlightController`: dueño persistente por UUID, entrada del pasajero procesada en Paper, movimiento WASD, ascenso, descenso, aceleración, energía 0–100 persistida y descenso seguro al agotarse. La cría permanece como fauna no montable. La CI Paper 1.21.4 y las pruebas unitarias están en curso; todavía no se declara vuelo verificado ni estabilidad de colisiones. La revisión Blockbench y las pruebas con clientes Fabric/vanilla siguen pendientes.


## Skyray — CI Paper del controlador de vuelo aprobada — 2026-12-06

El repositorio `Aetherium-bestiario` ya integra `SkyrayFlightController`: el servidor controla pasajero/propietario, entrada de vuelo, WASD, ascenso, descenso, sprint, energía persistente y sincronización de estados; la cría permanece no montable. En el commit `b1a13ddb7e7f372e6a8d43184282940b0d3bef65`, las tres ejecuciones Paper, validación del Bestiario y build del piloto finalizaron correctamente; run principal `47587102289`, artefacto `AetheriumBestiary-Paper-0.1.0`, SHA-256 `149ea0a8cbdfa620f8f458784dc804c16eaa3d33293030b8782cac948bc3d0ca`.

Esto confirma compilación y pruebas automatizadas, no vuelo certificado en juego. Siguen pendientes colisiones con paredes/techos, límites del mundo, desconexión, cambio de dimensión, recarga de chunks y prueba con clientes Fabric y vanilla. La cría sigue siendo fauna/compañía, no montura.
