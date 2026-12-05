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
    "assets/aetherium_texturas_3d/geo/skyray_calf.geo.json",
    "assets/aetherium_texturas_3d/animations/skyray_calf.animation.json",
    "assets/aetherium_texturas_3d/textures/entity/skyray_calf.png",
    "assets/aetherium_texturas_3d/sounds.json",
    "assets/aetherium_texturas_3d/sounds/umbrafang_howl.ogg",
}

for jar in jars:
    with zipfile.ZipFile(jar) as archive:
        names = set(archive.namelist())
        missing = sorted(required - names)
        if missing:
            raise SystemExit(f"{jar.name}: missing required resources: " + ", ".join(missing))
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
            "assets/aetherium_texturas_3d/textures/entity/skyray_calf.png",
        ):
            image = Image.open(BytesIO(archive.read(texture)))
            image.verify()
            image = Image.open(BytesIO(archive.read(texture)))
            if image.width < 64 or image.height < 64:
                raise SystemExit(f"{jar.name}: texture unexpectedly small: {texture} ({image.size})")
            if texture.endswith("jade_whisperfox.png"):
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
