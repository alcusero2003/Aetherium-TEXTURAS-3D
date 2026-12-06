#!/usr/bin/env python3
"""Generate first-pass articulated GeckoLib geometry and pixel atlases for five vanilla hostile families.
Visual-only assets: no entity types, hitboxes, AI, combat, or server mechanics are changed.
"""
from pathlib import Path
import json, sys
from PIL import Image, ImageDraw

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("build/generated/vanilla-hostiles")
ROOT = Path("creatures/vanilla_hostiles")
# Each part is a bone with one or more Minecraft-style cubes. Coordinates are deliberately blocky.
FAMILIES = {
 "zombie": {
  "colors": [(58,91,66,255),(92,126,77,255),(39,58,47,255),(105,79,61,255),(161,128,84,255)],
  "bones": [
   ("root",None,(0,12,0),[]),("torso","root",(0,12,0),[(-4,6,-2,8,12,4,0,0),(-4,14,-2,8,4,4,32,0),(-4,8,-3,8,2,1,64,0)]),
   ("head","root",(0,24,0),[(-4,24,-4,8,8,8,0,32),(-3,25,-5,6,2,1,32,32)]),
   ("jaw","head",(0,24,-4),[(-3,23,-5,6,2,2,64,32)]),
   ("eye_left","head",(-2,27,-4),[(-2,27,-4.5,1,1,1,96,32)]),("eye_right","head",(2,27,-4),[(1,27,-4.5,1,1,1,104,32)]),
   ("arm_left","root",(-5,20,0),[(-7,10,-2,3,12,4,0,48),(-7,8,-2,3,3,4,24,48)]),
   ("arm_right","root",(5,20,0),[(4,10,-2,3,12,4,48,48),(4,8,-2,3,3,4,72,48)]),
   ("leg_left","root",(-2,12,0),[(-4,0,-2,4,12,4,0,72)]),("leg_right","root",(2,12,0),[(0,0,-2,4,12,4,32,72)]),
   ("back_shackle","torso",(0,16,2),[(-4,13,2,8,5,1,64,72)])
  ], "clips":["idle","walk","attack","hurt"]
 },
 "skeleton": {
  "colors":[(211,207,183,255),(155,151,137,255),(89,83,76,255),(112,84,59,255),(226,220,198,255)],
  "bones":[
   ("root",None,(0,12,0),[]),("ribcage","root",(0,14,0),[(-4,13,-2,8,2,4,0,0),(-3,10,-2,6,2,4,32,0),(-3,17,-2,6,2,4,64,0),(-4,12,-2,1,6,4,0,16),(3,12,-2,1,6,4,16,16)]),
   ("skull","root",(0,24,0),[(-4,24,-4,8,8,8,0,40),(-3,25,-5,2,2,1,32,40),(1,25,-5,2,2,1,40,40)]),
   ("jaw","skull",(0,24,-3),[(-3,23,-5,6,2,2,56,40)]),
   ("spine","root",(0,20,1),[(-1,12,1,2,10,2,72,40)]),
   ("arm_left","root",(-5,20,0),[(-7,10,-1,2,12,2,0,64),(-8,9,-1,3,2,2,16,64)]),
   ("arm_right","root",(5,20,0),[(5,10,-1,2,12,2,32,64),(5,9,-1,3,2,2,48,64)]),
   ("leg_left","root",(-2,12,0),[(-3,0,-1,2,12,2,64,64)]),("leg_right","root",(2,12,0),[(1,0,-1,2,12,2,80,64)]),
   ("pauldron_left","arm_left",(-6,20,0),[(-8,19,-2,4,3,4,96,64)]),("pauldron_right","arm_right",(6,20,0),[(4,19,-2,4,3,4,112,64)])
  ], "clips":["idle","walk","aim","shoot","hurt"]
 },
 "creeper": {
  "colors":[(40,112,73,255),(71,159,101,255),(24,68,55,255),(124,185,117,255),(13,38,38,255)],
  "bones":[
   ("root",None,(0,8,0),[]),("body","root",(0,12,0),[(-4,6,-3,8,12,6,0,0),(-3,8,-4,6,8,1,32,0),(-5,10,-2,1,5,4,56,0)]),
   ("head","root",(0,24,0),[(-4,22,-4,8,8,8,0,32),(-3,25,-5,2,2,1,32,32),(1,25,-5,2,2,1,40,32)]),
   ("jaw","head",(0,23,-3),[(-3,22,-5,6,2,2,56,32)]),
   ("crystal_spine","body",(0,14,2),[(-2,12,2,4,5,2,72,32)]),
   ("crack_left","body",(-3,14,-3),[(-4,12,-4,1,5,1,88,32)]),("crack_right","body",(3,14,-3),[(3,14,-4,1,4,1,96,32)]),
   ("leg_front_left","root",(-2,8,-2),[(-4,0,-4,4,8,4,0,56)]),("leg_front_right","root",(2,8,-2),[(0,0,-4,4,8,4,24,56)]),
   ("leg_back_left","root",(-2,8,2),[(-4,0,0,4,8,4,48,56)]),("leg_back_right","root",(2,8,2),[(0,0,0,4,8,4,72,56)])
  ], "clips":["idle","walk","swell","hurt"]
 },
 "spider": {
  "colors":[(38,34,43,255),(91,48,55,255),(18,18,25,255),(146,65,67,255),(226,87,72,255)],
  "bones":[
   ("root",None,(0,8,0),[]),("abdomen","root",(0,9,3),[(-5,5,0,10,7,9,0,0),(-4,6,1,8,5,10,40,0)]),
   ("thorax","root",(0,9,-3),[(-4,6,-7,8,6,7,0,32),(-3,7,-8,6,4,2,32,32)]),
   ("head","thorax",(0,10,-8),[(-3,8,-12,6,5,5,64,32)]),
   ("eye_cluster","head",(0,10,-11),[(-2,10,-13,1,1,1,88,32),(1,10,-13,1,1,1,96,32),(-3,9,-12,1,1,1,104,32),(2,9,-12,1,1,1,112,32)]),
   ("leg_front_left","thorax",(-3,9,-5),[(-10,7,-6,7,2,2,0,56),(-12,4,-6,3,4,2,24,56)]),
   ("leg_front_right","thorax",(3,9,-5),[(3,7,-6,7,2,2,48,56),(9,4,-6,3,4,2,72,56)]),
   ("leg_mid_left","thorax",(-3,9,-2),[(-11,8,-2,8,2,2,0,72),(-12,4,-2,3,5,2,24,72)]),
   ("leg_mid_right","thorax",(3,9,-2),[(3,8,-2,8,2,2,48,72),(9,4,-2,3,5,2,72,72)]),
   ("leg_back_left","abdomen",(-4,8,5),[(-10,8,4,7,2,2,96,56),(-12,4,4,3,5,2,96,72)]),
   ("leg_back_right","abdomen",(4,8,5),[(3,8,4,7,2,2,112,56),(9,4,4,3,5,2,112,72)])
  ], "clips":["idle","crawl","scuttle","attack","hurt"]
 },
 "drowned": {
  "colors":[(42,89,91,255),(73,137,128,255),(25,54,67,255),(119,153,129,255),(170,132,91,255)],
  "bones":[
   ("root",None,(0,12,0),[]),("torso","root",(0,12,0),[(-4,6,-2,8,12,4,0,0),(-4,14,-2,8,4,4,32,0),(-5,8,-3,10,2,1,64,0)]),
   ("head","root",(0,24,0),[(-4,24,-4,8,8,8,0,32),(-3,25,-5,2,2,1,32,32),(1,25,-5,2,2,1,40,32)]),
   ("jaw","head",(0,24,-4),[(-3,23,-5,6,2,2,56,32)]),
   ("coral_left","head",(-3,28,0),[(-5,27,-1,2,5,2,72,32)]),("coral_right","head",(3,28,0),[(3,26,-1,2,6,2,88,32)]),
   ("algae_back","torso",(0,16,2),[(-4,14,2,8,5,2,0,56)]),
   ("arm_left","root",(-5,20,0),[(-7,10,-2,3,12,4,32,56)]),("arm_right","root",(5,20,0),[(4,10,-2,3,12,4,56,56)]),
   ("leg_left","root",(-2,12,0),[(-4,0,-2,4,12,4,80,56)]),("leg_right","root",(2,12,0),[(0,0,-2,4,12,4,0,80)]),
   ("barnacle_pauldron","arm_left",(-6,19,0),[(-8,17,-2,4,4,4,32,80)]),("shell_pauldron","arm_right",(6,19,0),[(4,17,-2,4,4,4,56,80)])
  ], "clips":["idle","walk","swim","attack","hurt"]
 }
}

def make_geometry(name, spec):
    bones=[]
    for bone,parent,pivot,cubes in spec["bones"]:
        entry={"name":bone,"pivot":list(pivot)}
        if parent: entry["parent"]=parent
        if cubes:
            entry["cubes"]=[{"origin":[x,y,z],"size":[sx,sy,sz],"uv":[u,v]} for x,y,z,sx,sy,sz,u,v in cubes]
        bones.append(entry)
    return {"format_version":"1.12.0","minecraft:geometry":[{"description":{
        "identifier":f"geometry.aetherium.vanilla.{name}","texture_width":256,"texture_height":256,
        "visible_bounds_width":3.2,"visible_bounds_height":3.0,"visible_bounds_offset":[0,0.6]},
        "bones":bones}]}

def make_animations(name, clips, bones):
    """Create family-specific motion tracks; all poses remain client-side cosmetics."""
    animations = {}
    def track(bone, channel, keys):
        animations_current["bones"].setdefault(bone, {})[channel] = {
            str(time): list(vector) for time, vector in keys
        }
    for clip in clips:
        length = 1.0 if clip in ("attack", "swell", "shoot", "hurt") else 2.0
        animations_current = {
            "loop": clip not in ("attack", "swell", "shoot", "hurt"),
            "animation_length": length,
            "bones": {}
        }
        half = length / 2
        if clip == "idle":
            for bone in bones:
                if bone in ("root", "body", "torso", "ribcage", "abdomen", "thorax"):
                    track(bone, "position", [(0,[0,0,0]), (half,[0,0.15,0]), (length,[0,0,0])])
                if bone in ("head", "skull"):
                    track(bone, "rotation", [(0,[0,-2,0]), (half,[0,2,0]), (length,[0,-2,0])])
        elif clip in ("walk", "crawl", "scuttle", "swim"):
            moving = [b for b in bones if b.startswith(("leg", "arm"))]
            for index, bone in enumerate(moving):
                phase = 1 if index % 2 == 0 else -1
                amplitude = 22 if name == "spider" else 18
                if clip == "swim":
                    amplitude = 28
                track(bone, "rotation", [(0,[phase*amplitude,0,phase*5]), (half,[-phase*amplitude,0,-phase*5]), (length,[phase*amplitude,0,phase*5])])
            if name == "spider":
                for bone in ("abdomen", "thorax"):
                    if bone in bones:
                        track(bone, "rotation", [(0,[0,0,-3]), (half,[0,0,3]), (length,[0,0,-3])])
            elif name == "drowned" and "algae_back" in bones:
                track("algae_back", "rotation", [(0,[0,0,-8]), (half,[0,0,8]), (length,[0,0,-8])])
        elif clip in ("attack", "shoot"):
            target = "arm_right" if "arm_right" in bones else "leg_front_right"
            if target in bones:
                track(target, "rotation", [(0,[0,0,0]), (0.35,[-65,0,12]), (0.7,[18,0,-5]), (1,[0,0,0])])
            if "head" in bones:
                track("head", "rotation", [(0,[0,0,0]), (0.35,[12,0,0]), (1,[0,0,0])])
            if name == "spider" and "head" in bones:
                track("head", "position", [(0,[0,0,0]), (0.35,[0,0,-2]), (1,[0,0,0])])
        elif clip == "aim":
            for bone in ("arm_left", "arm_right"):
                if bone in bones:
                    track(bone, "rotation", [(0,[0,0,0]), (0.5,[-72,0,0]), (2,[-72,0,0])])
            if "head" in bones:
                track("head", "rotation", [(0,[0,0,0]), (2,[-5,0,0])])
        elif clip == "swell":
            if "body" in bones:
                track("body", "scale", [(0,[1,1,1]), (0.5,[1.18,1.12,1.18]), (1,[1.32,1.22,1.32])])
            if "head" in bones:
                track("head", "position", [(0,[0,0,0]), (0.5,[0,0.5,0]), (1,[0,1,0])])
            if "crystal_spine" in bones:
                track("crystal_spine", "rotation", [(0,[0,0,0]), (1,[0,0,16])])
        elif clip == "hurt":
            for bone in ("root", "body", "torso", "ribcage", "abdomen"):
                if bone in bones:
                    track(bone, "rotation", [(0,[0,0,0]), (0.2,[0,0,12]), (1,[0,0,0])])
        animations[f"animation.{name}.{clip}"] = animations_current
    return {"format_version":"1.8.0","animations":animations}

def make_atlas(name, colors, path):
    image=Image.new("RGBA",(256,256),colors[0]); d=ImageDraw.Draw(image)
    # Hard-edged material bands and pixel clusters; each region is reserved for model UV islands.
    for i,c in enumerate(colors):
        y=i*42
        d.rectangle((0,y,255,y+41),fill=c)
        d.rectangle((0,y,255,y+5),fill=colors[max(0,i-1)])
        for x in range(4,252,12):
            d.rectangle((x,y+12,x+3,y+15),fill=colors[(i+1)%len(colors)])
            d.point((x+6,y+28),fill=colors[(i+2)%len(colors)])
    # Signature accents per family.
    if name in ("zombie","drowned"):
        for x in range(8,120,16): d.line((x,218,x+7,228,x+14,218),fill=colors[3],width=2)
    elif name=="skeleton":
        for x in range(8,120,16): d.line((x,218,x+12,230),fill=colors[2],width=2)
    elif name=="creeper":
        for x in range(8,120,16): d.line((x,218,x+6,224,x+12,218),fill=colors[3],width=2)
    else:
        for x in range(12,120,20):
            d.rectangle((x,218,x+5,223),fill=colors[4]); d.point((x+8,228),fill=colors[3])
    path.parent.mkdir(parents=True,exist_ok=True); image.save(path,optimize=True)

def main():
    for name,spec in FAMILIES.items():
        model=make_geometry(name,spec)
        bones=[b[0] for b in spec["bones"]]
        animations=make_animations(name,spec["clips"],bones)
        model_path=ROOT/name/"model.geo.json"; anim_path=ROOT/name/"animations.animation.json"
        model_path.parent.mkdir(parents=True,exist_ok=True)
        model_path.write_text(json.dumps(model,indent=2)+"\n",encoding="utf-8")
        anim_path.write_text(json.dumps(animations,indent=2)+"\n",encoding="utf-8")
        manifest = {
            "id": f"minecraft:{name}",
            "display_name": f"Vanilla hostile visual: {name}",
            "category": "vanilla_visual_override",
            "gameplay": "unchanged_vanilla",
            "model": "model.geo.json",
            "texture": f"textures/{name}.png",
            "animations": "animations.animation.json",
            "texture_resolution": [256, 256],
            "renderer": "pending_species_safe_vanilla_renderer_integration",
            "status": "assets_generated_pending_renderer_integration_and_game_review",
            "variants": {
                "zombie": ["minecraft:zombie", "minecraft:husk", "minecraft:zombie_villager"],
                "skeleton": ["minecraft:skeleton", "minecraft:stray", "minecraft:bogged", "minecraft:wither_skeleton"],
                "creeper": ["minecraft:creeper"],
                "spider": ["minecraft:spider", "minecraft:cave_spider"],
                "drowned": ["minecraft:drowned"]
            }[name],
            "clips": spec["clips"],
            "notes": "Visual-only client asset. Preserve vanilla AI, attacks, movement, hitboxes, drops, equipment, sounds and server entity type. Vanilla clients retain original visuals."
        }
        (ROOT/name/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
        (ROOT/name/"REVIEW.md").write_text(
            "# Visual review gate\n\n"
            f"Family: {name}\n\n"
            "- Geometry and 256x256 pixel atlas are generated by tools/generate_vanilla_hostile_batch.py.\n"
            "- GeckoLib renderer registration is still pending.\n"
            "- Open the model in Blockbench and inspect silhouette, pivots, UV seams and material readability.\n"
            "- Test the exact vanilla variants in Minecraft Java 1.21.4 with Fabric and vanilla clients.\n"
            "- Do not change server AI, hitboxes, attacks, drops, sounds or entity types.\n",
            encoding="utf-8")
        make_atlas(name,spec["colors"],ROOT/name/"textures"/f"{name}.png")
        for asset,relative in ((model_path,Path("geo")/f"vanilla_{name}.geo.json"),(anim_path,Path("animations")/f"vanilla_{name}.animation.json")):
            target=OUT/"assets/aetherium_texturas_3d"/relative
            target.parent.mkdir(parents=True,exist_ok=True); target.write_bytes(asset.read_bytes())
        texture=ROOT/name/"textures"/f"{name}.png"
        target=OUT/"assets/aetherium_texturas_3d"/"textures/entity"/f"vanilla_{name}.png"
        target.parent.mkdir(parents=True,exist_ok=True); target.write_bytes(texture.read_bytes())
        print(f"{name}: {len(bones)} bones, {sum(len(b[3]) for b in spec['bones'])} cubes, {len(spec['clips'])} clips")
if __name__=="__main__": main()
