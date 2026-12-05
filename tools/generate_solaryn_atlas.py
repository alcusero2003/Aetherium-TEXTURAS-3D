#!/usr/bin/env python3
"""Generate a deterministic 128x128 pixel-art Solaryn atlas for the Fabric client build."""
from pathlib import Path
import random
import sys
from PIL import Image, ImageDraw

SIZE = 128
rng = random.Random(12051226)
image = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)

IVORY = [(244, 225, 184, 255), (226, 199, 151, 255), (255, 239, 207, 255), (190, 151, 105, 255)]
GOLD = [(215, 151, 47, 255), (247, 194, 76, 255), (255, 220, 112, 255), (151, 91, 35, 255)]
AMBER = [(181, 91, 37, 255), (224, 135, 48, 255), (255, 184, 66, 255), (116, 55, 35, 255)]
DARK = [(53, 42, 38, 255), (91, 62, 43, 255), (130, 86, 51, 255)]
EYE = [(255, 183, 53, 255), (255, 220, 112, 255), (94, 43, 24, 255), (255, 248, 220, 255)]

def patch(box, palette, motif="coat"):
    x0, y0, x1, y1 = box
    if x1 <= x0 or y1 <= y0:
        return
    draw.rectangle(box, fill=palette[0])
    # Large stepped planes create a faceted, block-built volume rather than blur.
    w, h = x1 - x0 + 1, y1 - y0 + 1
    draw.rectangle((x0, y0, x1, y0 + max(0, h // 4)), fill=palette[min(2, len(palette)-1)])
    draw.rectangle((x0, y0 + (h * 3)//4, x1, y1), fill=palette[min(1, len(palette)-1)])
    if motif in ("mane", "flame", "horn"):
        for x in range(x0 + 1, x1, 4):
            top = y0 + rng.randint(0, max(0, h // 4))
            draw.line((x, top, min(x + 1, x1), min(y1, top + h // 2)), fill=palette[min(2, len(palette)-1)], width=1)
            if x + 2 <= x1:
                draw.point((x + 2, min(y1, top + h // 2 + 1)), fill=palette[-1])
    elif motif == "coat":
        for _ in range(max(1, w * h // 30)):
            x, y = rng.randint(x0, x1), rng.randint(y0, y1)
            c = palette[rng.randrange(len(palette))]
            draw.rectangle((x, y, min(x1, x + rng.choice((0, 1))), min(y1, y + rng.choice((0, 1)))), fill=c)
    elif motif == "hoof":
        draw.line((x0, y0 + 1, x1, y0 + 1), fill=palette[-1], width=1)
        draw.rectangle((x0, y1 - 1, x1, y1), fill=palette[0])
    elif motif == "eye":
        cy = (y0 + y1) // 2
        draw.rectangle((x0, y0, x1, y1), fill=EYE[0])
        draw.line((x0, cy, x1, cy), fill=EYE[2], width=1)
        draw.point((x0 + 1, y0), fill=EYE[3])

# Atlas islands follow the blockout's UV anchors. Regions are intentionally compact,
# with spare transparent pixels left as gutters to reduce mip bleed.
patch((0, 0, 43, 18), IVORY, "coat")             # torso
patch((48, 0, 69, 10), IVORY, "coat")            # chest
patch((0, 24, 25, 37), IVORY, "coat")            # neck
patch((32, 24, 57, 35), IVORY, "coat")           # head
patch((64, 24, 75, 29), AMBER, "coat")           # muzzle
patch((104, 24, 125, 32), GOLD, "horn")          # solar crest
patch((0, 44, 13, 52), IVORY, "coat")            # left ear
patch((16, 44, 29, 52), IVORY, "coat")           # right ear
patch((32, 44, 45, 52), IVORY, "coat")           # front legs
patch((48, 44, 61, 52), IVORY, "coat")
patch((64, 44, 77, 52), IVORY, "coat")           # rear legs
patch((80, 44, 93, 52), IVORY, "coat")
patch((96, 44, 105, 48), DARK, "hoof")
patch((108, 44, 117, 48), DARK, "hoof")
patch((0, 56, 9, 60), DARK, "hoof")
patch((12, 56, 21, 60), DARK, "hoof")
patch((24, 56, 43, 62), GOLD, "mane")            # crown mane
patch((48, 56, 65, 62), GOLD, "mane")
patch((72, 56, 83, 61), GOLD, "mane")            # chest mane
patch((88, 56, 101, 62), IVORY, "coat")          # tail
patch((104, 56, 125, 64), AMBER, "flame")        # flame tuft
patch((0, 72, 7, 75), EYE, "eye")                # eyes
patch((8, 72, 15, 75), EYE, "eye")
patch((16, 72, 23, 75), AMBER, "coat")           # cheek
patch((24, 72, 31, 75), AMBER, "coat")
patch((32, 72, 39, 76), GOLD, "horn")            # chest sun emblem

# A restrained sunrise marbling accent: short stepped veins, never a smooth gradient.
for box in ((24, 56, 43, 62), (48, 56, 65, 62), (104, 24, 125, 32), (104, 56, 125, 64)):
    x0, y0, x1, y1 = box
    for row in range(y0 + 2, y1, 3):
        start = x0 + rng.randint(1, max(1, (x1 - x0) // 3))
        end = min(x1, start + rng.randint(2, max(3, (x1 - x0) // 2)))
        draw.line((start, row, end, row), fill=(255, 232, 151, 255), width=1)

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("build/generated/solaryn-resources")
target = out / "assets/aetherium_texturas_3d/textures/entity/solaryn.png"
target.parent.mkdir(parents=True, exist_ok=True)
image.save(target, optimize=True)
print(f"Generated Solaryn pixel atlas: {target} ({SIZE}x{SIZE})")
