# AETHERIUM — Biblioteca de modelos 3D y texturas

Repositorio central de arte 3D para las entidades del universo AETHERIUM. Aquí se conservan modelos, rigs, animaciones, skins y variantes visuales para su integración en los mods Fabric y plugins Paper.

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

## Primer recurso integrado

El Zorrito Susurrante de Jade se incorpora como piloto de referencia. Su arte original y sus archivos GeckoLib se copian desde Aetherium-bestiario; esta biblioteca será la fuente central de assets 3D a partir de ahora. La integración final en cliente/servidor se valida en el repositorio de runtime, no solo por la presencia de archivos aquí.

## Próximas familias

Fauna de bosque y bambú, criaturas domésticas, bestias neutrales, monturas, guardianes aliados, NPC civiles, NPC de facción, enemigos, demonios y jefes.
