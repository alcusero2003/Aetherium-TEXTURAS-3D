# Catálogo de entidades 3D AETHERIUM

Este catálogo organiza el arte por naturaleza y función dentro del mundo. La categoría visual no determina por sí sola la IA ni la facción: esos datos pertenecen al sistema de entidades del servidor.

| Familia | Ruta | Ejemplos |
|---|---|---|
| Animales | `creatures/animals/` | zorros, aves, ciervos, mascotas, ganado |
| Neutrales | `creatures/neutral/` | espíritus territoriales, gólems pasivos, bestias cautelosas |
| Aliados | `creatures/allies/` | guardianes, familiares, compañeros invocables |
| Hostiles | `creatures/hostile/` | depredadores, demonios, monstruos, jefes |
| NPC civiles | `npcs/civilian/` | aldeanos, comerciantes, artesanos, viajeros |
| NPC de facción | `npcs/faction/` | guardias, soldados, exploradores, sacerdotes |
| NPC heroicos | `npcs/heroic/` | líderes, héroes, campeones y personajes de lore |
| NPC hostiles | `npcs/hostile/` | bandidos, cultistas, asesinos, rivales |

## Estructura recomendada por entidad

```
<category>/<entity_id>/
  model.geo.json
  animations.animation.json
  manifest.json
  textures/
    <skin>.png
  preview/
    front.png
    side.png
    back.png
```

## Contrato de integración

- El ID de especie debe coincidir con el registrado por el plugin y el cliente.
- El manifest indica la ruta de modelo, textura, animaciones, rol y estado.
- Los clientes Fabric cargan los modelos GeckoLib y sus texturas.
- Paper conserva la autoridad sobre spawn, facción, alineamiento, atributos, objetivos y conducta.
- Un NPC humanoide puede usar un rig humanoide propio o un rig compatible con su renderer; no asumir que todas las entidades deben compartir el modelo de jugador.
- Las skins de jugador clásico/slim se gestionan por separado.
- No marcar `in_game_verified` hasta probar el recurso en Minecraft con al menos dos clientes.

## Estados de producción

- `concept`: diseño aprobado, sin modelo final.
- `modeling`: geometría y rig en construcción.
- `texturing`: UV y skins en producción.
- `integrating`: assets listos para conectarse al runtime.
- `in_game_verified`: comprobado en cliente real y multijugador.

## Calidad de materiales y acabado

Aplicar el estándar `docs/TEXTURE_MATERIAL_FINISH_STANDARD.md` a todas las familias. El marmoleado no es un filtro de color: debe seguir la anatomía, tener vetas principales y ramificaciones, reservar la mayor parte de la superficie para el material base y evitar ruido uniforme. Jade, mármol, piedra, cristal, metal, hueso y pelaje deben tener lenguaje de píxel distinto.

Toda modificación de geometría exige revisar UV, costuras, escala, pivotes y clips GeckoLib. Los cambios del Zorrito Susurrante de Jade están en estado `modeling` hasta completar esa revisión.

## Prioridad inicial

1. Completar el Zorrito Susurrante de Jade (modelo, renderer, skins y sonidos).
2. Animales domésticos y fauna neutral de los biomas colisionados.
3. NPC civiles y comerciantes con variantes de ropa y profesión.
4. NPC de facciones: aliados, guardias y soldados.
5. Enemigos, demonios, élites y jefes.
6. Monturas, guardianes y criaturas especiales.

Las variantes de skin deben conservar el mismo rig cuando solo cambia el aspecto. Si una variante necesita cuernos, alas, armadura o accesorios articulados, agregar huesos/cubos al rig y actualizar las animaciones en el mismo cambio.
