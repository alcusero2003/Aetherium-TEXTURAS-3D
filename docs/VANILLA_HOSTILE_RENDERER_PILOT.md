# Vanilla hostile renderer pilot — Minecraft 1.21.4

## Scope
This is a client-only visual enhancement for selected vanilla hostile families. Paper and vanilla Minecraft remain authoritative for entity type, AI, combat, equipment, movement, collision and hitboxes. Players without the Fabric client mod keep the original vanilla appearance.

## Current additive feature-layer pilots
- Zombie: `ZombieVisualFeature`, registered only for `minecraft:zombie`.
- Skeleton: `BipedHostileDetailFeature`, registered only for `minecraft:skeleton`.
- Drowned: `BipedHostileDetailFeature`, registered only for `minecraft:drowned`.

The feature layers copy the vanilla head/body transforms and render decorative geometry with the generated AETHERIUM atlas. They do not replace the base renderer. Armor and held-item features remain owned by the vanilla renderer.

## Not yet registered
- Creeper: needs a model-specific feature that follows the head/body and vanilla swelling transform without changing fuse behavior.
- Spider and cave spider: need a model-specific feature following thorax/abdomen transforms without changing leg animation or collision.
- Zombie variants (husk and zombie villager), skeleton variants (stray, bogged, wither skeleton), and cave spider require separate compatibility checks before registration. Do not assume renderer/state inheritance solely from visual similarity.

## Validation gates
1. Generator, visual registry, UV and animation validators pass.
2. Fabric 1.21.4 Java 21 build passes.
3. Packaged JAR contains all five generated family atlases, geometry and animations.
4. Manual review in Blockbench and in Minecraft 1.21.4 checks alignment, armor, held items, baby/adult states, overlays and vanilla animation parity.

CI passing does not imply gate 4 is complete. Do not label the full hostile batch finished until all intended variants and both client-with-mod / vanilla-client views have been checked.
