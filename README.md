# AETHERIUM — Biblioteca de modelos 3D y texturas

Repositorio central de arte 3D para las entidades del universo AETHERIUM. Este repositorio también contiene el proyecto del **mod cliente Fabric AETHERIUM Texturas 3D**: no es solamente un almacén de PNG.

## Mod cliente

- Minecraft 1.21.4, Java 21, Fabric Loader y Fabric API.
- GeckoLib para modelos articulados y animaciones.
- El cliente representa modelos, texturas, animaciones y efectos; Paper conserva la autoridad sobre IA, combate, facciones, atributos e identidad.
- La instalación es opcional para cada jugador. El servidor no necesita Fabric.
- GitHub Actions compila el JAR del cliente y publica el artefacto de cada build.

## Clasificación de contenido

- `creatures/animals/`: fauna doméstica, salvaje y monturas.
- `creatures/neutral/`: criaturas neutrales y territoriales.
- `creatures/allies/`: guardianes, compañeros y criaturas aliadas.
- `creatures/hostile/`: enemigos, demonios, jefes y amenazas.
- `npcs/civilian/`: aldeanos, comerciantes, artesanos y habitantes.
- `npcs/faction/`: soldados, guardias, miembros de clanes y facciones.
- `npcs/heroic/`: héroes, líderes, personajes importantes y aliados.
- `npcs/hostile/`: bandidos, cultistas, rivales y NPC enemigos.
- `shared/materials/`: materiales reutilizables, máscaras y mapas auxiliares.

## Formato por entidad

Cada entidad debe tener, cuando corresponda:
- `model.geo.json`: geometría y huesos del modelo GeckoLib.
- `animations.animation.json`: clips de animación.
- `textures/<skin>.png`: textura UV.
- `manifest.json`: ID, categoría, rol, resolución, rig, variantes, licencia y estado de integración.
- `preview/`: capturas o renders de frente, lateral y espalda.

## Reglas

1. ID estable con namespace: `aetherium:<entity_id>`.
2. No mezclar skins de jugador con texturas UV de criaturas.
3. No declarar una variante si no existe su PNG y su entrada de manifest.
4. No sobrescribir los originales; las variantes van en archivos separados.
5. Cada textura debe corresponder exactamente a las UV y dimensiones del geo.
6. Conservar autoría y licencia de cada recurso externo.
7. Estados: `concept`, `modeling`, `texturing`, `integrating`, `in_game_verified`.

## Primer recurso piloto

El Zorrito Susurrante de Jade es la primera entidad del catálogo. Su geometría, animación y textura se empaquetan desde `creatures/animals/jade_whisperfox/` hacia los recursos del mod cliente durante el build. EÓNARIS utilizará su ID estable para enlazar descubrimientos y ficha.

## Filosofía visual

El objetivo es un **Minecraft 3D mejorado**, no realismo ajeno al juego: siluetas cúbicas legibles, pixel-art UV, volúmenes y articulaciones expresivas, materiales con detalle y animaciones fluidas. Los modelos no deben parecer personajes lisos importados de otro estilo.

## Estado de implementación

La rama `feature/fabric-visual-client-foundation` ya registra el renderer GeckoLib del Zorrito, sincroniza identidad/conducta desde Paper, genera cinco cues OGG originales durante el build y presenta un lector inicial de EÓNARIS accesible con J. El lector ya consulta a Paper al abrirse y muestra el estado personal de descubrimiento del Zorrito Susurrante de Jade y las evidencias registradas. La respuesta procede de `discoveries.yml` del jugador; todavía falta ampliar el protocolo al catálogo completo de especies y categorías. No marcar entidades como `in_game_verified` hasta probarlas en juego; siguen pendientes las pruebas reales de render, animaciones, audio y multiplayer.

## Próximas familias

Fauna de bosque y bambú, criaturas domésticas, bestias neutrales, monturas, guardianes aliados, NPC civiles, NPC de facción, enemigos, demonios y jefes.

## Estándar visual global — obligatorio para TODAS las entidades

Este estándar aplica a cada criatura, animal, montura, aliado, neutral, hostil, jefe y NPC que exista o se incorpore al universo AETHERIUM. No se limita a los dos pilotos actuales.

- El mod cliente Fabric es la capa visual común: modelos 3D, atlas UV, variantes de textura, animaciones, materiales y efectos.
- Paper conserva la autoridad del juego: identidad, IA, atributos, combate, facciones, estados, persistencia y descubrimientos.
- Cada especie o NPC debe tener identidad visual propia. No se aceptan recolores simples como sustituto de un modelo/atlas distintivo cuando la anatomía o el rol sean diferentes.
- Dirección obligatoria: anime 3D dentro de Minecraft; geometría cúbica/facetada, pixel-art nítido, volúmenes por capas, rostros expresivos y materiales pintados por planos. Evitar anime plano, realismo liso externo y apariencia plástica.
- Mejorar en cada entidad la silueta, lectura a distancia, contraste de materiales, rostro, ojos, anatomía, UV, animaciones y acabado de superficie según su especie.
- Los materiales se diferencian por tratamiento: pelaje, plumas, escamas, jade/mármol, piedra, metal, hueso/cuerno, cristal, madera, corteza, cuero y tela.
- Variantes de color, edad, rareza o bioma deben tener entradas explícitas en manifest y archivos separados. No sobrescribir el atlas base.
- Todas las categorías del repositorio siguen el mismo pipeline: `creatures/animals`, `neutral`, `allies`, `hostile`, `npcs/civilian`, `npcs/faction`, `npcs/heroic` y `npcs/hostile`.
- Una entidad sin modelo cliente propio puede usar fallback temporal; debe quedar marcada como pendiente y nunca presentarse como visualmente terminada.

### Puertas de calidad para cada entidad

1. **Identidad:** ID estable de Paper y Fabric, nombre, categoría y función documentados.
2. **Modelo:** proporciones y silueta propias; rig y pivotes coherentes.
3. **Textura:** atlas de resolución declarada, UV comprobadas, materiales legibles y costuras inspeccionadas.
4. **Animación:** clips adecuados a locomoción, reposo, alerta, interacción y habilidades cuando apliquen.
5. **Blockbench:** revisión de frente, perfil, espalda, tres cuartos y UV layout; guardar capturas en `preview/`.
6. **Integración:** renderer GeckoLib y sincronización de identidad desde Paper sin alterar la lógica autoritativa del servidor.
7. **Juego real:** comprobar Minecraft 1.21.4, perspectiva normal, rendimiento y al menos dos clientes antes de usar `in_game_verified`.

El catálogo se trabajará por lotes, pero la calidad no se rebaja en entidades secundarias. Los pilotos actuales son el Zorrito Susurrante de Jade y el Kirin de Jade; su estado sigue siendo `texturing` hasta completar revisión artística, Blockbench e integración real.


## Registro visual coordinado

`data/species-visual-registry-v1.json` refleja los mismos **40 IDs únicos** del registro maestro `Aetherium-bestiario/data/production-registry-v1.json`. Para cada especie lleva el estado visual y los recursos exigidos. Actualizar ambos registros cuando una entidad avance de concepto a modelado, texturizado, integración o verificación real. No crear un segundo ID ni declarar runtime por tener assets.

### Validar el registro visual

Desde la raíz del repositorio, ejecutar `python tools/validate_visual_registry.py`. Comprueba IDs únicos, campos mínimos, checklist de recursos y que ninguna entidad se declare verificada en juego sin evidencia. La integración de este comando como paso obligatorio de GitHub Actions queda pendiente de incorporarlo al workflow existente.

## Puente Paper para las seis remasterizaciones

El runtime Paper de identidad visual se desarrolla en [Aetherium-bestiario PR #2](https://github.com/alcusero2003/Aetherium-bestiario/pull/2). Sus canales `aetherium:entity_species` y `aetherium:entity_behavior` coinciden con `EntitySpeciesPayload` y `EntityBehaviorPayload` de este cliente: dos cadenas UTF-8 con longitud VarInt.

- Zombi, esqueleto, creeper, araña y ahogado se remasterizan mediante capas aditivas registradas por su EntityType vanilla; no requieren reemplazo de entidad ni paquetes de identidad.
- Skyray adulto y cría usan UUID + species ID enviados por Paper para activar los renderers GeckoLib sobre los portadores Allay/Bat.
- Allays y murciélagos ordinarios mantienen su renderer vanilla si no reciben una identidad AETHERIUM.
- El servidor sigue siendo autoridad de gameplay; el cliente solo representa.

El puente de servidor actual es un piloto de identidad y animación. No declara vuelo, montura ni gameplay de Skyray completo. Las pruebas de cliente Fabric y cliente vanilla en Paper 1.21.4 siguen siendo obligatorias.
