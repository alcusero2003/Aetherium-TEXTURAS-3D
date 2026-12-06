#!/usr/bin/env python3
"""Apply a deterministic jade/ivory contrast pass to the Kirin's existing 128x128 atlas."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "creatures/animals/kirin_jade/textures/kirin_jade.png"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "build/generated/kirin-jade-resources"
TARGET = OUT / "assets/aetherium_texturas_3d/textures/entity/kirin_jade.png"

image = Image.open(SOURCE).convert("RGBA")
if image.size != (128, 128):
    raise SystemExit(f"Expected 128x128 Kirin atlas, got {image.size}")
draw = ImageDraw.Draw(image)

DEEP = (22, 82, 65, 255)
JADE = (48, 139, 100, 255)
MID = (91, 177, 129, 255)
MINT = (166, 218, 170, 255)
INK = (25, 42, 39, 255)
IVORY = (241, 226, 194, 255)
SCLERA = (231, 229, 197, 255)
GOLD = (179, 137, 66, 255)

# Horn: a stepped mineral gradient, not a smooth glow.
draw.rectangle((112, 0, 127, 7), fill=DEEP)
draw.rectangle((114, 0, 124, 2), fill=JADE)
draw.rectangle((116, 1, 122, 4), fill=MID)
draw.rectangle((118, 0, 120, 1), fill=MINT)
draw.line((113, 5, 116, 2), fill=MINT, width=1)
draw.line((120, 6, 123, 3), fill=GOLD, width=1)
draw.point((126, 1), fill=MINT)

# Three mane plates receive separate values and non-identical stepped veins.
for index, x0 in enumerate((80, 96, 112)):
    base = (DEEP, JADE, MID)[index]
    highlight = (JADE, MID, MINT)[index]
    draw.rectangle((x0, 24, x0 + 7, 27), fill=base)
    draw.rectangle((x0 + 1, 24, x0 + 5, 24), fill=highlight)
    draw.line((x0 + 1, 26, x0 + 3, 25), fill=MINT, width=1)
    draw.point((x0 + 5, 27), fill=GOLD if index == 2 else DEEP)

# Four separate dark mineral hoof islands, with a thin upper light plane.
for x0 in (48, 64, 80, 96):
    draw.rectangle((x0, 40, x0 + 7, 43), fill=INK)
    draw.rectangle((x0 + 1, 40, x0 + 6, 40), fill=DEEP)
    draw.line((x0 + 1, 42, x0 + 5, 42), fill=(72, 112, 83, 255), width=1)

# Dedicated 8x8 eyes: warm sclera, jade iris, dark pupil and two pixel highlights.
def paint_eye(x0: int, mirrored: bool) -> None:
    y0 = 56
    draw.rectangle((x0, y0, x0 + 7, y0 + 7), fill=DEEP)
    draw.rectangle((x0 + 1, y0 + 1, x0 + 6, y0 + 6), fill=SCLERA)
    draw.rectangle((x0 + 3, y0 + 1, x0 + 5, y0 + 6), fill=JADE)
    draw.rectangle((x0 + 4, y0 + 2, x0 + 4, y0 + 6), fill=INK)
    draw.point((x0 + (4 if mirrored else 3), y0 + 2), fill=(255, 249, 222, 255))
    draw.point((x0 + (3 if mirrored else 5), y0 + 4), fill=MINT)
    draw.line((x0 + 1, y0, x0 + 6, y0), fill=INK, width=1)

paint_eye(0, False)
paint_eye(8, True)

# Cheeks: restrained warm blush with a cool shadow edge, not flat makeup.
for x0 in (16, 24):
    draw.rectangle((x0, 56, x0 + 7, 63), fill=(218, 177, 148, 255))
    draw.rectangle((x0 + 1, 57, x0 + 6, 60), fill=(237, 202, 165, 255))
    draw.line((x0 + 1, 62, x0 + 6, 62), fill=(164, 128, 111, 255), width=1)

TARGET.parent.mkdir(parents=True, exist_ok=True)
image.save(TARGET, optimize=True)
print(f"Painted Kirin jade horn, mane, hooves, eyes and cheeks: {TARGET} ({image.width}x{image.height})")
