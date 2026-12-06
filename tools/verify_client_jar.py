#!/usr/bin/env python3
"""Fail the client build if critical creature assets are missing from the distributable JAR."""
from pathlib import Path
import json
import sys
import zipfile
from PIL import Image
from io import BytesIO

jars = sorted(p for p in Path("client/build/libs").glob("*.jar") if not p.name.endswith("-sources.jar"))
if not jars:
    raise SystemExit("No distributable client JAR found")

required = {
    "fabric.mod.json",
    "assets/aetherium_texturas_3d/geo/jade_whisperfox.geo.json",
    "assets/aetherium_texturas_3d/animations/jade_whisperfox.animation.json",
    "assets/aetherium_texturas_3d/textures/entity/jade_whisperfox.png",
    "assets/aetherium_texturas_3d/geo/solaryn.geo.json",
    "assets/aetherium_texturas_3d/animations/solaryn.animation.json",
    "assets/aetherium_texturas_3d/textures/entity/solaryn.png",
    "assets/aetherium_texturas_3d/geo/kirin_jade.geo.json",
    "assets/aetherium_texturas_3d/animations/kirin_jade.animation.json",
    "assets/aetherium_texturas_3d/textures/entity/kirin_jade.png",
    "assets/aetherium_texturas_3d/geo/umbrafang.geo.json",
    "assets/aetherium_texturas_3d/animations/umbrafang.animation.json",
    "assets/aetherium_texturas_3d/textures/entity/umbrafang.png",
    "assets/aetherium_texturas_3d/geo/skyray.geo.json",
    "assets/aetherium_texturas_3d/animations/skyray.animation.json",
    "assets/aetherium_texturas_3d/textures/entity/skyray.png",
    "assets/aetherium_texturas_3d/geo/drakeling_onyx.geo.json",\n    "assets/aetherium_texturas_3d/animations/drakeling_onyx.animation.json",\n    "assets/aetherium_texturas_3d/textures/entity/drakeling_onyx.png",\n    "assets/aetherium_texturas_3d/geo/skyray_calf.geo.json",
    "assets/aetherium_texturas_3d/animations/skyray_calf.animation.json",
    "assets/aetherium_texturas_3d/textures/entity/skyray_calf.png",
    "assets/aetherium_texturas_3d/sounds.json",
    "assets/aetherium_texturas_3d/sounds/umbrafang_howl.ogg",
    *[f"assets/aetherium_texturas_3d/geo/vanilla_{name}.geo.json" for name in ("zombie", "skeleton", "creeper", "spider", "drowned")],
    *[f"assets/aetherium_texturas_3d/animations/vanilla_{name}.animation.json" for name in ("zombie", "skeleton", "creeper", "spider", "drowned")],
    *[f"assets/aetherium_texturas_3d/textures/entity/vanilla_{name}.png" for name in ("zombie", "skeleton", "creeper", "spider", "drowned")],
}

for jar in jars:
    with zipfile.ZipFile(jar) as archive:
        names = set(archive.namelist())
        missing = sorted(required - names)
        if missing:
            raise SystemExit(f"{jar.name}: missing required resources: " + ", ".join(missing))
        drakeling_geo = json.loads(archive.read("assets/aetherium_texturas_3d/geo/drakeling_onyx.geo.json"))\n        drakeling_animations = json.loads(archive.read("assets/aetherium_texturas_3d/animations/drakeling_onyx.animation.json"))\n        if not drakeling_geo.get("minecraft:geometry") or not drakeling_animations.get("animations"):\n            raise SystemExit(f"{jar.name}: Drakeling Onyx model or animation data is incomplete")\n        required_drakeling_clips = {"idle", "walk", "gallop", "glide", "flap", "land", "roar"}\n        present_drakeling_clips = {name.rsplit(".", 1)[-1] for name in drakeling_animations["animations"]}\n        if not required_drakeling_clips.issubset(present_drakeling_clips):\n            raise SystemExit(f"{jar.name}: Drakeling Onyx missing clips: {sorted(required_drakeling_clips - present_drakeling_clips)}")\n        print("OK Drakeling Onyx blockout geometry and seven animation clips")\n        for family in ("zombie", "skeleton", "creeper", "spider", "drowned"):
            geo_path = f"assets/aetherium_texturas_3d/geo/vanilla_{family}.geo.json"
            anim_path = f"assets/aetherium_texturas_3d/animations/vanilla_{family}.animation.json"
            geo = json.loads(archive.read(geo_path))
            animations = json.loads(archive.read(anim_path))
            if not geo.get("minecraft:geometry") or not animations.get("animations"):
                raise SystemExit(f"{jar.name}: incomplete 3D model or animation data for {family}")
            texture_path = f"assets/aetherium_texturas_3d/textures/entity/vanilla_{family}.png"
            image = Image.open(BytesIO(archive.read(texture_path)))
            image.verify()
            image = Image.open(BytesIO(archive.read(texture_path)))
            if image.size != (256, 256):
                raise SystemExit(f"{jar.name}: {family} atlas must be 256x256, got {image.size}")
            print(f"OK vanilla {family}: geometry, animation and {image.width}x{image.height} atlas")
        sound_manifest = json.loads(archive.read("assets/aetherium_texturas_3d/sounds.json"))
        if "umbrafang_howl" not in sound_manifest:
            raise SystemExit(f"{jar.name}: sounds.json is missing umbrafang_howl")
        if len(archive.read("assets/aetherium_texturas_3d/sounds/umbrafang_howl.ogg")) < 1024:
            raise SystemExit(f"{jar.name}: Umbrafang howl OGG is unexpectedly small")
        print("OK Umbrafang howl OGG and sound manifest")
        for texture in (
            "assets/aetherium_texturas_3d/textures/entity/jade_whisperfox.png",
            "assets/aetherium_texturas_3d/textures/entity/solaryn.png",
            "assets/aetherium_texturas_3d/textures/entity/kirin_jade.png",
            "assets/aetherium_texturas_3d/textures/entity/umbrafang.png",
            "assets/aetherium_texturas_3d/textures/entity/skyray.png",
            "assets/aetherium_texturas_3d/textures/entity/skyray_calf.png",\n            "assets/aetherium_texturas_3d/textures/entity/drakeling_onyx.png",
        ):
            image = Image.open(BytesIO(archive.read(texture)))
            image.verify()
            image = Image.open(BytesIO(archive.read(texture)))
            if image.width < 64 or image.height < 64:
                raise SystemExit(f"{jar.name}: texture unexpectedly small: {texture} ({image.size})")
            if texture.endswith("drakeling_onyx.png") and image.size != (128, 128):\n                raise SystemExit(f"{jar.name}: Drakeling Onyx atlas must be 128x128, got {image.size}")\n            if texture.endswith("jade_whisperfox.png"):
                # The model's dedicated anime_eyes UV islands must contain the generated pixel treatment.
                for island in ((0, 120, 8, 128), (8, 120, 16, 128)):
                    colors = set(image.crop(island).convert("RGBA").getdata())
                    if len(colors) < 6:
                        raise SystemExit(
                            f"{jar.name}: Jade Whisperfox eye island {island} lacks painted detail "
                            f"({len(colors)} colors)"
                        )
                print("OK Jade Whisperfox anime_eyes UV islands: two painted 8x8 regions")
            if texture.endswith("umbrafang.png"):
                for island in ((0, 120, 8, 128), (8, 120, 16, 128)):
                    colors = set(image.crop(island).convert("RGBA").getdata())
                    if len(colors) < 6:
                        raise SystemExit(
                            f"{jar.name}: Umbrafang anime_eyes UV island {island} lacks painted detail "
                            f"({len(colors)} colors)"
                        )
                print("OK Umbrafang anime_eyes UV islands: two painted 8x8 regions")
            if texture.endswith("kirin_jade.png"):
                for island in ((0, 56, 8, 64), (8, 56, 16, 64)):
                    colors = set(image.crop(island).convert("RGBA").getdata())
                    if len(colors) < 6:
                        raise SystemExit(
                            f"{jar.name}: Kirin eye island {island} lacks painted detail "
                            f"({len(colors)} colors)"
                        )
                print("OK Kirin anime_eyes UV islands: two painted 8x8 regions")
            print(f"OK texture {texture}: {image.width}x{image.height}")
        print(f"OK packaged resources: {jar}")
print("Client JAR resource verification passed.")
