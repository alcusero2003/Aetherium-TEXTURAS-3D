#!/usr/bin/env python3
"""Paint the dedicated 8x8 anime eye UV islands over the existing Jade Whisperfox atlas."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "creatures/animals/jade_whisperfox/textures/jade_whisperfox.png"
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "build/generated/jade-whisperfox-resources"
TARGET = OUT / "assets/aetherium_texturas_3d/textures/entity/jade_whisperfox.png"

image = Image.open(SOURCE).convert("RGBA")
if image.size != (128, 128):
    raise SystemExit(f"Expected 128x128 Jade Whisperfox atlas, got {image.size}")
draw = ImageDraw.Draw(image)

# The model reserves two independent 8x8 UV islands at (0,120) and (8,120).
# Each eye uses hard pixel steps: deep mineral rim, warm ivory sclera,
# layered jade iris, dark pupil and two tiny highlights.
def paint_eye(x0: int, mirrored: bool) -> None:
    y0 = 120
    draw.rectangle((x0, y0, x0 + 7, y0 + 7), fill=(105, 137, 111, 255))
    draw.rectangle((x0 + 1, y0 + 1, x0 + 6, y0 + 6), fill=(24, 61, 48, 255))
    draw.rectangle((x0 + 2, y0 + 2, x0 + 5, y0 + 5), fill=(222, 220, 185, 255))
    draw.rectangle((x0 + 3, y0 + 2, x0 + 5, y0 + 5), fill=(42, 133, 91, 255))
    draw.rectangle((x0 + 4, y0 + 3, x0 + 4, y0 + 6), fill=(16, 37, 34, 255))
    highlight_x = x0 + (4 if mirrored else 3)
    draw.point((highlight_x, y0 + 2), fill=(255, 248, 218, 255))
    draw.point((x0 + (3 if mirrored else 5), y0 + 4), fill=(177, 231, 178, 255))
    # Brow and lower shadow create a readable socket without turning the eye into a flat decal.
    draw.line((x0 + 1, y0, x0 + 6, y0), fill=(35, 77, 57, 255), width=1)
    draw.line((x0 + 2, y0 + 7, x0 + 5, y0 + 7), fill=(72, 91, 70, 255), width=1)

paint_eye(0, False)
paint_eye(8, True)

TARGET.parent.mkdir(parents=True, exist_ok=True)
image.save(TARGET, optimize=True)
print(f"Painted Jade Whisperfox eye islands into {TARGET} ({image.width}x{image.height})")
