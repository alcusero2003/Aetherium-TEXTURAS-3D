# Núcleo de Ruina — Creeper visual pass

## Direction
A creeping mineral corruption: mossed jade plates, fractured stone-green hide and a contained arcane core. Keep the iconic upright four-legged creeper silhouette and instantly recognizable face. It should feel like a dangerous Minecraft creature, not a smooth fantasy lizard.

## Materials
- Moss green pixel clusters with stepped lighter patches.
- Deep green-black angular fissures.
- Small jade mineral seams and a nested crystal core.
- Pale green highlights only at the center of the core; avoid a full-body emissive glow.

## Geometry pass
The additive body layer now includes a compact front-facing crystal core, a smaller inset facet and two narrow mineral shoulders framing it. The core remains on the torso, away from the iconic face; it is a decorative overlay and does not add an emissive gameplay state or interact with the fuse. Review its visibility from front/side angles and during vanilla swelling, ensuring it does not clip through the body or obscure armor/equipment.

## Runtime boundaries
The creeper remains the vanilla entity. Fuse timing, swelling, explosion radius, damage, movement, pathfinding, collision and hitbox remain unchanged. The visual animation may echo vanilla swelling but must never drive gameplay. Vanilla clients keep the original creeper appearance.

## Validation
The atlas is generated at 256×256 by the batch generator and packaged through the Fabric client build. CI checks generation, geometry UV bounds, animation references and JAR resources. Blockbench and in-game inspection remain manual follow-up checks.
