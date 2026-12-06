# Sepulcro Real — Skeleton visual pass

## Direction
The AETHERIUM skeleton is an ancient royal sentinel rather than a clean white bone mannequin. The silhouette remains recognizably Minecraft: narrow skeletal limbs, rib cage, skull and bow-compatible proportions. The added pass is crisp anime-3D Minecraft geometry and pixel-painted materials, not a photorealistic creature.

## Palette and materials
- Aged ivory bone with pale raised planes and warm grey fracture shadows.
- Obsidian-dark marrow recesses to separate the ribs and vertebrae.
- Restrained old-bronze bindings on the spine and joints.
- Small jade-green runic seals; glow is an accent, never a full emissive wash.

## Atlas treatment
The generated 256×256 atlas adds distinct skull planes and sockets, separated rib arcs, segmented vertebrae, joint bindings, angular fractures and tiny jade marks. All edges remain hard pixel clusters; no blur, smooth gradients or plastic specular finish.

## Runtime boundaries
- This is a client visual asset pass only.
- Skeleton, stray, bogged and wither skeleton gameplay remains vanilla.
- Bow use, held items, armor, damage, navigation, hitboxes and AI must not be altered.
- Vanilla clients retain the original appearance.
- Do not register a broad living-entity renderer override. Any future renderer integration must preserve vanilla feature layers and be tested on each distinct skeleton renderer before rollout.

## Validation
The generator runs as part of the Fabric client build. CI must validate generated geometry/UV bounds, animation references and packaged JAR resources. CI does not replace a Blockbench visual inspection or an in-game comparison on Minecraft 1.21.4; those remain explicit manual checks.
