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
