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
  "colors": [(67,100,65,255),(115,145,83,255),(30,48,42,255),(91,65,50,255),(191,164,112,255)],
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
    """Build crisp, family-specific pixel materials; no blurred gradients or plastic shine."""
    image = Image.new("RGBA", (256, 256), colors[0])
    d = ImageDraw.Draw(image)

    # Broad UV-safe material fields with stepped shading and restrained pixel grain.
    for y in range(256):
        band = min(4, y // 48)
        base = colors[band]
        shade = colors[max(0, band - 1)]
        accent = colors[min(4, band + 1)]
        for x in range(256):
            # Deterministic 4-pixel clusters create a hand-painted Minecraft texture.
            cell = ((x // 4) * 7 + (y // 4) * 11 + (x // 16) * 3) % 13
            color = base if cell not in (0, 1, 7) else accent
            if cell in (4, 10):
                color = shade
            d.point((x, y), fill=color)

    # Material breaks and edge highlights are deliberately stepped, never smooth.
    for y in range(0, 256, 32):
        d.line((0, y, 255, y), fill=colors[2], width=2)
        d.line((0, y + 2, 255, y + 2), fill=colors[1], width=1)
    for x in range(0, 256, 32):
        d.line((x, 0, x, 255), fill=colors[2], width=1)
        d.line((x + 1, 0, x + 1, 255), fill=colors[1], width=1)

    # Family-specific silhouettes, scars and material signatures; Plaga Antigua atlas is deliberately pixel-layered.
    if name == "zombie":
        # "Plaga Antigua": diseased hide, broken bone, corroded leather and restrained jade infection.
        skin = (111, 139, 79, 255)
        skin_light = (157, 174, 105, 255)
        bruise = (48, 67, 51, 255)
        leather = (76, 53, 43, 255)
        leather_edge = (137, 98, 63, 255)
        bone = (190, 171, 126, 255)
        bone_shadow = (111, 95, 70, 255)
        jade = (92, 207, 142, 255)
        jade_light = (170, 238, 171, 255)

        # Head UV island: split brow, scarred cheek, cracked crown and diseased eye socket.
        d.rectangle((0, 0, 112, 27), fill=skin)
        d.polygon([(3, 2), (18, 0), (25, 5), (17, 9), (9, 7)], fill=skin_light)
        d.line((8, 10, 14, 14, 12, 20, 20, 24), fill=bruise, width=3)
        d.line((38, 3, 34, 9, 42, 13, 39, 20), fill=bone_shadow, width=2)
        d.rectangle((54, 4, 61, 9), fill=bone)
        d.rectangle((57, 9, 60, 15), fill=bone_shadow)
        d.rectangle((76, 5, 84, 12), fill=bruise)
        d.rectangle((79, 7, 82, 10), fill=jade)
        d.line((91, 1, 86, 8, 92, 13, 88, 21), fill=bone_shadow, width=2)
        d.rectangle((98, 18, 105, 23), fill=skin_light)

        # Crown ridge and cheek plates use bone with dark chipped edges.
        d.rectangle((0, 28, 35, 31), fill=bone_shadow)
        d.line((2, 28, 9, 25, 17, 28, 25, 24, 34, 28), fill=bone, width=2)
        d.rectangle((48, 26, 65, 31), fill=bone)
        d.rectangle((52, 29, 61, 31), fill=bone_shadow)

        # Collar / shoulders: cracked leather plates, rivets, seams and torn cloth.
        d.rectangle((0, 32, 255, 46), fill=leather)
        d.rectangle((0, 32, 255, 34), fill=leather_edge)
        for x in range(6, 252, 12):
            d.rectangle((x, 36, x + 2, 38), fill=bone_shadow)
            d.rectangle((x + 3, 42, x + 5, 43), fill=leather_edge)
        d.polygon([(8, 47), (26, 44), (35, 55), (30, 65), (13, 62)], fill=bruise)
        d.polygon([(194, 45), (218, 43), (236, 54), (226, 67), (205, 61)], fill=leather_edge)
        d.line((18, 48, 22, 54, 18, 60), fill=bone, width=2)
        d.line((211, 47, 218, 54, 214, 62), fill=bone_shadow, width=2)

        # Exposed ribs: individual ivory plates over a dark, recessed wound.
        d.rectangle((80, 48, 151, 72), fill=bruise)
        for y in (50, 56, 62, 68):
            d.line((85, y, 101, y + 2, 116, y, 130, y + 2, 146, y), fill=bone, width=3)
            d.line((86, y + 3, 101, y + 5, 116, y + 3, 130, y + 5), fill=bone_shadow, width=1)
        # Diagonal leather binding and stitch marks.
        d.line((154, 48, 178, 72), fill=leather_edge, width=7)
        d.line((154, 48, 178, 72), fill=leather, width=3)
        for offset in range(0, 20, 5):
            d.rectangle((157 + offset, 50 + offset, 159 + offset, 52 + offset), fill=bone)

        # Back shackle / vertebral ridge and jade infection nodes.
        d.rectangle((184, 48, 207, 72), fill=leather)
        for y in (50, 57, 64):
            d.rectangle((190, y, 200, y + 3), fill=bone_shadow)
            d.rectangle((193, y, 197, y + 2), fill=bone)
        for x, y in ((224, 16), (234, 21), (219, 59), (240, 66), (71, 17)):
            d.rectangle((x, y, x + 4, y + 4), fill=jade)
            d.point((x + 1, y + 1), fill=jade_light)

        # Tiny chipped pixels and stitches; every mark stays hard-edged and Minecraft-scaled.
        for x in range(4, 252, 16):
            d.point((x, 76 + (x % 7)), fill=bone_shadow)
            d.rectangle((x + 3, 84 + (x % 9), x + 5, 85 + (x % 9)), fill=leather_edge)
    elif name == "skeleton":
        # "Sepulcro Real": ivory bone, obsidian marrow, old bronze fittings and restrained runic jade.
        bone = (226, 220, 198, 255)
        bone_light = (244, 237, 211, 255)
        bone_shadow = (111, 104, 91, 255)
        marrow = (45, 43, 43, 255)
        bronze = (119, 82, 49, 255)
        bronze_light = (183, 139, 78, 255)
        rune = (89, 190, 151, 255)
        rune_light = (169, 231, 180, 255)

        # Skull plates: aged ivory planes, fractured temple and dark eye sockets.
        d.rectangle((0, 0, 119, 38), fill=bone)
        d.polygon([(4, 4), (24, 1), (35, 8), (29, 15), (9, 13)], fill=bone_light)
        d.rectangle((42, 7, 57, 20), fill=marrow)
        d.rectangle((46, 10, 53, 16), fill=rune)
        d.rectangle((72, 7, 88, 20), fill=marrow)
        d.rectangle((76, 10, 84, 16), fill=rune)
        d.line((34, 1, 30, 9, 38, 15, 33, 24, 42, 31), fill=bone_shadow, width=2)
        d.line((94, 4, 89, 12, 96, 18, 91, 26), fill=bone_shadow, width=2)
        d.rectangle((54, 27, 65, 34), fill=bone_light)
        d.line((48, 35, 57, 32, 66, 35, 75, 32), fill=bone_shadow, width=2)

        # Rib cage: separated ivory ribs over a deep marrow cavity.
        d.rectangle((0, 40, 126, 83), fill=marrow)
        for y in (43, 52, 61, 70):
            d.line((5, y, 24, y + 2, 39, y, 52, y + 2), fill=bone, width=4)
            d.line((67, y + 2, 82, y, 98, y + 2, 119, y), fill=bone, width=4)
            d.line((7, y + 4, 24, y + 6, 39, y + 4), fill=bone_shadow, width=1)
        d.rectangle((57, 45, 63, 76), fill=bronze)
        d.rectangle((58, 49, 62, 72), fill=bronze_light)

        # Spine: vertebrae, cracked edges and jade seals embedded in the marrow.
        d.rectangle((132, 40, 153, 83), fill=marrow)
        for y in (42, 51, 60, 69, 78):
            d.rectangle((137, y, 148, y + 4), fill=bone)
            d.rectangle((140, y + 1, 145, y + 3), fill=bone_shadow)
        for x, y in ((158, 8), (170, 18), (182, 8), (194, 18), (206, 8)):
            d.rectangle((x, y, x + 5, y + 5), fill=rune)
            d.point((x + 1, y + 1), fill=rune_light)

        # Arm and leg bones: joint sockets, fracture bands and bronze bindings.
        for x in range(8, 248, 24):
            d.rectangle((x, 96, x + 9, 103), fill=bone_light)
            d.line((x + 2, 104, x + 7, 112, x + 3, 120), fill=bone_shadow, width=2)
            d.rectangle((x + 10, 124, x + 15, 129), fill=bronze)
            d.line((x + 12, 132, x + 18, 138, x + 13, 145), fill=bone, width=2)
        for y in (160, 176, 192, 208, 224):
            d.line((8, y, 24, y + 5, 40, y), fill=bone_shadow, width=2)
            d.line((72, y + 7, 88, y + 1, 104, y + 7), fill=bone_light, width=3)
            d.rectangle((118, y, 125, y + 4), fill=bronze_light)
        # Fine cracks are angular and hard-edged to retain the Minecraft pixel scale.
        for x in range(6, 250, 20):
            d.line((x, 240, x + 4, 234, x + 2, 229), fill=bone_shadow, width=1)
    elif name == "creeper":
        # "Nucleo de Ruina": mossed jade plates, obsidian fissures and a contained arcane core.
        moss = (71, 139, 87, 255)
        moss_light = (128, 183, 111, 255)
        jade = (78, 190, 133, 255)
        jade_light = (167, 236, 164, 255)
        deep = (15, 43, 39, 255)
        stone = (49, 91, 70, 255)
        crack = (20, 38, 34, 255)

        # Face plane: iconic creeper silhouette remains readable, with fractured sockets.
        d.rectangle((0, 0, 112, 48), fill=moss)
        d.rectangle((12, 8, 34, 24), fill=deep)
        d.rectangle((17, 12, 27, 20), fill=jade)
        d.rectangle((76, 8, 98, 24), fill=deep)
        d.rectangle((81, 12, 91, 20), fill=jade)
        d.rectangle((42, 25, 70, 43), fill=deep)
        d.rectangle((48, 29, 64, 39), fill=stone)
        d.line((8, 2, 14, 8, 10, 16), fill=crack, width=2)
        d.line((101, 3, 94, 12, 101, 19, 95, 28), fill=crack, width=2)

        # Moss and stone plates: stepped patches with hard pixel edges.
        for x in range(4, 252, 20):
            d.rectangle((x, 52, x + 8, 59), fill=moss_light)
            d.rectangle((x + 5, 61, x + 13, 67), fill=stone)
            d.rectangle((x + 11, 70, x + 16, 75), fill=moss)
        # Deep angular fissures radiate toward the crystal spine.
        for x in (18, 54, 90, 166, 202, 238):
            d.line((x, 82, x + 7, 91, x + 2, 103, x + 11, 113), fill=crack, width=3)
            d.line((x + 2, 84, x + 8, 91, x + 4, 102), fill=jade, width=1)
        # Core: nested jade facets, not a large glowing wash.
        d.rectangle((112, 152, 143, 215), fill=deep)
        d.polygon([(127, 158), (139, 174), (134, 199), (127, 210), (119, 198), (115, 174)], fill=jade)
        d.polygon([(127, 163), (134, 176), (130, 194), (125, 200), (121, 184)], fill=jade_light)
        d.rectangle((124, 178, 129, 187), fill=(211, 247, 184, 255))
        # Tiny moss clumps and mineral pixels keep the surface organic.
        for x, y in ((16, 132), (38, 142), (72, 126), (184, 136), (218, 148), (240, 128)):
            d.rectangle((x, y, x + 4, y + 3), fill=moss_light)
            d.point((x + 1, y + 1), fill=jade)
    elif name == "spider":
        # "Viuda de Obsidiana": layered chitin, ember eyes, red silk seams and segmented abdomen.
        chitin = (26, 24, 31, 255)
        chitin_light = (87, 45, 54, 255)
        chitin_mid = (51, 35, 44, 255)
        ember = (225, 75, 61, 255)
        ember_light = (255, 174, 112, 255)
        silk = (139, 61, 70, 255)
        shadow = (12, 12, 18, 255)

        # Head and thorax: hard carapace planes with paired ember eye clusters.
        d.rectangle((0, 0, 127, 52), fill=chitin)
        d.polygon([(8, 8), (34, 1), (58, 10), (50, 28), (24, 34)], fill=chitin_light)
        d.polygon([(72, 8), (98, 1), (120, 12), (105, 33), (82, 28)], fill=chitin_mid)
        for x, y in ((34, 24), (44, 27), (82, 27), (92, 24), (56, 34), (72, 34)):
            d.rectangle((x, y, x + 5, y + 5), fill=ember)
            d.point((x + 1, y + 1), fill=ember_light)
        d.line((61, 5, 55, 16, 64, 24, 58, 37), fill=shadow, width=3)
        d.line((67, 5, 73, 16, 64, 24, 70, 37), fill=silk, width=2)

        # Abdomen: overlapping shell plates, segmented bands and scarlet silk seams.
        d.rectangle((0, 56, 255, 112), fill=shadow)
        for y in (58, 70, 82, 94, 106):
            d.polygon([(8, y + 3), (42, y), (72, y + 4), (104, y), (136, y + 4),
                       (168, y), (202, y + 4), (244, y)], fill=chitin_light)
            d.line((8, y + 7, 42, y + 5, 72, y + 8, 104, y + 5,
                    136, y + 8, 168, y + 5, 202, y + 8, 244, y + 5), fill=chitin, width=3)
        d.line((18, 62, 52, 78, 84, 64, 116, 82, 148, 66, 180, 80, 214, 64, 240, 77), fill=silk, width=2)

        # Leg armor and joints: repeated angular plates, not smooth insect tubes.
        for x in range(4, 252, 20):
            d.polygon([(x, 124), (x + 10, 119), (x + 16, 128), (x + 7, 135)], fill=chitin_light)
            d.rectangle((x + 4, 138, x + 12, 143), fill=chitin_mid)
            d.line((x + 3, 148, x + 13, 154, x + 6, 162), fill=silk, width=2)
        # Fine ember flecks around the thorax and abdomen edge.
        for x, y in ((12, 178), (32, 188), (54, 174), (190, 181), (218, 191), (240, 176)):
            d.rectangle((x, y, x + 3, y + 3), fill=ember)
            d.point((x + 1, y + 1), fill=ember_light)
    elif name == "drowned":
        # "Abisal de Sal": oxidised teal armor, kelp fronds, barnacles and drowned-coral seams.
        deep = (25, 69, 72, 255)
        teal = (57, 132, 126, 255)
        teal_light = (117, 183, 164, 255)
        algae = (66, 112, 70, 255)
        algae_light = (133, 164, 91, 255)
        coral = (166, 111, 91, 255)
        shell = (199, 190, 155, 255)

        # Face and head: salt-worn teal plates with pale barnacle growth.
        d.rectangle((0, 0, 126, 48), fill=deep)
        d.rectangle((8, 6, 116, 42), fill=teal)
        d.polygon([(10, 8), (36, 4), (49, 14), (40, 25), (14, 24)], fill=teal_light)
        d.polygon([(78, 7), (110, 12), (116, 29), (91, 25)], fill=algae)
        d.rectangle((42, 20, 57, 30), fill=deep)
        d.rectangle((76, 20, 91, 30), fill=deep)
        d.line((61, 3, 56, 14, 64, 21, 59, 34), fill=coral, width=2)
        for x, y in ((18, 31), (27, 35), (98, 32), (107, 36)):
            d.rectangle((x, y, x + 4, y + 4), fill=shell)

        # Torn algae drapes and oxidised shell plates across torso and limbs.
        d.rectangle((0, 52, 255, 120), fill=deep)
        for x in range(8, 248, 24):
            d.line((x, 54, x + 4, 70, x - 1, 86, x + 3, 102), fill=algae, width=4)
            d.line((x + 7, 56, x + 10, 72, x + 6, 88), fill=algae_light, width=2)
            d.polygon([(x + 12, 60), (x + 22, 57), (x + 25, 68), (x + 16, 75)], fill=coral)
            d.rectangle((x + 15, 78, x + 21, 84), fill=shell)

        # Barnacle clusters: chunky ivory shells with dark undersides.
        for x, y in ((12, 132), (28, 138), (48, 128), (174, 136), (194, 130), (220, 142), (238, 132)):
            d.rectangle((x, y + 3, x + 8, y + 9), fill=deep)
            d.polygon([(x, y + 4), (x + 3, y), (x + 7, y + 2), (x + 9, y + 6), (x + 4, y + 8)], fill=shell)
            d.point((x + 3, y + 2), fill=teal_light)

        # Coral-like mineral ridges and small cold highlights.
        for y in (168, 184, 200, 216, 232):
            d.line((8, y, 22, y - 6, 36, y + 1, 50, y - 5), fill=coral, width=2)
            d.line((72, y + 4, 88, y - 3, 104, y + 3), fill=teal_light, width=2)
            d.rectangle((128, y, 134, y + 4), fill=shell)
        for x in range(8, 248, 24):
            d.line((x, 16, x + 3, 30, x - 1, 44), fill=algae_light, width=2)
        for y in (188, 204, 220, 236):
            d.line((8, y, 24, y - 4, 40, y), fill=colors[3], width=2)
            d.line((72, y, 88, y + 4, 104, y), fill=colors[4], width=2)

    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)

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
            "renderer": "species_safe_additive_vanilla_feature_layer_registered_pending_visual_game_review",
            "status": "assets_generated_base_entity_feature_layer_registered_pending_blockbench_and_game_review",
            "variants": {
                "zombie": ["minecraft:zombie"],
                "skeleton": ["minecraft:skeleton"],
                "creeper": ["minecraft:creeper"],
                "spider": ["minecraft:spider"],
                "drowned": ["minecraft:drowned"]
            }[name],
            "pending_variants": {
                "zombie": ["minecraft:husk", "minecraft:zombie_villager"],
                "skeleton": ["minecraft:stray", "minecraft:bogged", "minecraft:wither_skeleton"],
                "creeper": [],
                "spider": ["minecraft:cave_spider"],
                "drowned": []
            }[name],
            "clips": spec["clips"],
            "notes": "Visual-only client asset. Preserve vanilla AI, attacks, movement, hitboxes, drops, equipment, sounds and server entity type. Vanilla clients retain original visuals."
        }
        (ROOT/name/"manifest.json").write_text(json.dumps(manifest,indent=2)+"\n",encoding="utf-8")
        (ROOT/name/"REVIEW.md").write_text(
            "# Visual review gate\n\n"
            f"Family: {name}\n\n"
            "- Geometry and 256x256 pixel atlas are generated by tools/generate_vanilla_hostile_batch.py.\n"
            "- A species-safe additive Fabric feature layer is registered for the base vanilla entity; the vanilla renderer remains authoritative.\n"
            "- Variant registrations are listed separately in manifest.json; pending variants are not enabled.\n"
            "- Open the model in Blockbench and inspect silhouette, pivots, UV seams and material readability.\n"
            "- Test the exact registered entity in Minecraft Java 1.21.4 with Fabric and vanilla clients.\n"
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
