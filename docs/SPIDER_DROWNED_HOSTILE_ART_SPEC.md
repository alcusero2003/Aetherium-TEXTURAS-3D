# Spider and Drowned — hostile visual pass

## Viuda de Obsidiana (spider)
A low, predatory silhouette with layered charcoal-red chitin, segmented abdomen plates, angular armored leg joints and small ember-red eye clusters. The abdomen uses hard-edged bands and restrained scarlet silk seams. Preserve the vanilla spider body proportions, leg count, movement and collision.

The current additive pass now places a raised cuff at each vanilla leg pivot and two short armor bands along each leg's local direction. Left-side bands extend along positive local X and right-side bands along negative local X, so the plates follow the existing eight animated limbs instead of floating as isolated joint cubes. This is a first segmented armor pass; verify mirrored placement and clipping at multiple walk/scuttle poses before acceptance.

## Abisal de Sal (drowned)
A drowned relic with salt-worn teal plates, torn kelp drapes, oxidised coral seams and chunky barnacle growth. The palette combines deep ocean teal, algae green, muted coral and pale shell. Keep the recognizable drowned silhouette and do not add loose trailing geometry that expands the vanilla hitbox.

## Shared constraints
- Client-side appearance only; vanilla entity types and server behavior remain authoritative.
- Spider/cave spider and drowned mechanics, attacks, pathfinding, hitboxes and equipment remain vanilla.
- Vanilla clients see their original mobs.
- Generated 256×256 atlases are packaged by the Fabric client build; CI checks generator execution, geometry UVs, animation references and packaged resources.
- CI cannot substitute for Blockbench review or an in-game Minecraft 1.21.4 comparison. Those manual checks remain pending.
