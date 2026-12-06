# Vanilla hostile renderer pilot — Minecraft 1.21.4

## Scope
This is a client-only visual enhancement for selected vanilla hostile families. Paper and vanilla Minecraft remain authoritative for entity type, AI, combat, equipment, movement, collision and hitboxes. Players without the Fabric client mod keep the original vanilla appearance.

## Current additive feature-layer pilots
- Zombie: `ZombieVisualFeature`, registered only for `minecraft:zombie`.
- Skeleton: `BipedHostileDetailFeature`, registered only for `minecraft:skeleton`; family-specific Sepulcro Real geometry adds fractured crown plates, separated rib bands, a visible spine and bronze seals.
- Drowned: `BipedHostileDetailFeature`, registered only for `minecraft:drowned`; family-specific Abisal de Sal geometry adds shell/barnacle crown growth, coral cheek ridges, oxidised collar plates and a hanging kelp mantle.
- Creeper: `CreeperVisualFeature`, registered only for `minecraft:creeper`; copies the vanilla head/body transforms so the renderer's swelling scale remains authoritative.
- Spider: `SpiderVisualFeature`, registered only for `minecraft:spider`; copies the vanilla head, thorax, abdomen and eight leg-part transforms before drawing small carapace/joint details.

The feature layers copy the vanilla head/body transforms and render decorative geometry with the generated AETHERIUM atlas. They do not replace the base renderer. Armor and held-item features remain owned by the vanilla renderer.

## Not yet registered
- Cave spider: still requires a separate compatibility and texture pass before registration.
- Zombie variants (husk and zombie villager), skeleton variants (stray, bogged, wither skeleton), and cave spider require separate compatibility checks before registration. Do not assume renderer/state inheritance solely from visual similarity.

## Validation gates
1. Generator, visual registry, UV and animation validators pass.
2. Creeper and spider feature layers compile and load without replacing their vanilla renderer; creeper fuse/swelling and spider leg animation remain driven by vanilla model state.
3. Fabric 1.21.4 Java 21 build passes.
4. Packaged JAR contains all five generated family atlases, geometry and animations.
5. Manual review in Blockbench and in Minecraft 1.21.4 checks alignment, armor, held items, baby/adult states, overlays and vanilla animation parity.

CI passing does not imply gate 4 is complete. Do not label the full hostile batch finished until all intended variants and both client-with-mod / vanilla-client views have been checked.


## Family silhouette refinement — 2026-12-06
The shared biped feature now selects distinct decorative geometry by atlas family. Skeleton and drowned no longer share the same generic shoulder/rib overlay. Both remain additive and follow the vanilla head/body transforms; this is a visual-only refinement, not a new entity model or gameplay change. Re-run CI and inspect in Minecraft before accepting final alignment.
