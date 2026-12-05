#!/usr/bin/env python3
"""Generate Solaryn's deterministic 128x128 stepped anime-Minecraft pixel atlas."""
from pathlib import Path
import random
import sys
from PIL import Image, ImageDraw

SIZE = 128
rng = random.Random(12051226)
image = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)

# Ivory coat: clear separation between lit planes, warm midtones and cool shadows.
COAT = [(185, 143, 99, 255), (235, 211, 171, 255),
        (255, 239, 207, 255), (211, 180, 133, 255), (130, 99, 77, 255)]
CREAM = [(203, 164, 119, 255), (244, 224, 190, 255),
         (255, 246, 222, 255), (222, 193, 151, 255)]
GOLD = [(126, 66, 34, 255), (190, 111, 35, 255),
        (238, 163, 49, 255), (255, 211, 91, 255), (255, 239, 157, 255)]
FLAME = [(112, 47, 36, 255), (174, 65, 32, 255),
         (226, 105, 35, 255), (255, 166, 48, 255), (255, 224, 112, 255)]
HOOF = [(39, 35, 39, 255), (65, 49, 44, 255),
        (103, 69, 48, 255), (154, 103, 55, 255)]
EYE = [(48, 30, 26, 255), (117, 55, 27, 255),
       (255, 179, 48, 255), (255, 224, 112, 255), (255, 250, 224, 255)]

def rect(box, color):
    draw.rectangle(box, fill=color)

def shaded_patch(box, palette, motif="coat"):
    """Paint hard-edged stepped planes; avoid blur and uniform pixel noise."""
    x0, y0, x1, y1 = box
    if x1 < x0 or y1 < y0:
        return
    width, height = x1 - x0 + 1, y1 - y0 + 1
    rect(box, palette[1])
    rect((x0, y0, x1, min(y1, y0 + max(1, height // 4))), palette[-1])
    rect((x0, max(y0, y1 - max(1, height // 4)), x1, y1), palette[0])
    if motif == "coat":
        # Grouped markings follow a diagonal fur direction, not random speckle.
        for row in range(y0 + 2, y1, 4):
            offset = (row - y0) // 2
            for x in range(x0 + 2 + offset, x1, 7):
                rect((x, row, min(x1, x + 1), min(y1, row + 1)),
                     palette[2 if (x // 7 + row // 4) % 2 else 3])
        if width >= 8:
            draw.line((x0 + 1, y0 + height // 2, x0 + width // 3, y0 + height // 2),
                      fill=palette[min(4, len(palette) - 1)], width=1)
    elif motif in ("mane", "crest", "flame"):
        # Short stepped locks with dark roots and a bright outer edge.
        for index, x in enumerate(range(x0 + 1, x1, 4)):
            start = y0 + (index % 2)
            draw.line((x, start, min(x1, x + 1), min(y1, start + max(1, height // 2))),
                      fill=palette[3], width=1)
            if x + 2 <= x1:
                draw.point((x + 2, min(y1, start + max(1, height // 2) + 1)),
                           fill=palette[0])
        draw.line((x0, y0, x1, y0), fill=palette[-1], width=1)
    elif motif == "hoof":
        draw.line((x0, y0, x1, y0), fill=palette[-1], width=1)
        draw.line((x0, y1, x1, y1), fill=palette[0], width=1)

def eye(box):
    x0, y0, x1, y1 = box
    rect(box, EYE[2])
    # Minecraft-readable anime eye: dark upper lash, amber iris, black pupil,
    # and a single square ivory catchlight.
    draw.line((x0, y0, x1, y0), fill=EYE[0], width=1)
    mid = (x0 + x1) // 2
    rect((mid, y0 + 1, mid, y1), EYE[1])
    if mid + 1 <= x1:
        rect((mid + 1, y0 + 1, mid + 1, y1), EYE[0])
    draw.point((x0 + 1, y0 + 1), fill=EYE[4])

# Main UV islands from model.geo.json. Keep each island's gutters transparent.
shaded_patch((0, 0, 47, 20), COAT, "coat")          # torso
shaded_patch((48, 0, 71, 9), CREAM, "coat")        # chest
shaded_patch((0, 24, 25, 38), COAT, "coat")         # neck
shaded_patch((32, 24, 57, 35), CREAM, "coat")       # head
shaded_patch((88, 24, 101, 28), FLAME, "coat")       # muzzle (actual UV)
shaded_patch((104, 24, 111, 30), GOLD, "crest")     # solar horn
shaded_patch((116, 24, 119, 26), GOLD, "crest")     # horn tip UV

shaded_patch((0, 44, 7, 49), COAT, "coat")         # left ear
shaded_patch((16, 44, 23, 49), COAT, "coat")        # right ear
shaded_patch((32, 44, 39, 51), COAT, "coat")        # front left leg
shaded_patch((48, 44, 55, 51), COAT, "coat")        # front right leg
shaded_patch((64, 44, 71, 51), COAT, "coat")        # back left leg
shaded_patch((80, 44, 87, 51), COAT, "coat")        # back right leg

shaded_patch((96, 44, 103, 46), HOOF, "hoof")
shaded_patch((108, 44, 115, 46), HOOF, "hoof")
shaded_patch((0, 56, 7, 58), HOOF, "hoof")
shaded_patch((12, 56, 19, 58), HOOF, "hoof")

shaded_patch((24, 56, 41, 62), GOLD, "mane")        # upper mane
shaded_patch((48, 56, 63, 61), GOLD, "mane")        # second mane lock
shaded_patch((72, 56, 87, 61), GOLD, "mane")        # chest mane (actual UV)
shaded_patch((88, 56, 103, 63), CREAM, "coat")      # tail shaft
shaded_patch((104, 56, 117, 61), FLAME, "flame")    # tail flame
shaded_patch((120, 56, 127, 59), GOLD, "crest")     # flame tip UV

# Facial features and emblem: eyes, cheek plates, sun sigil.
eye((0, 72, 5, 74))
eye((8, 72, 13, 74))
shaded_patch((16, 72, 21, 75), FLAME, "coat")
shaded_patch((24, 72, 29, 75), FLAME, "coat")
shaded_patch((32, 72, 38, 75), GOLD, "crest")

# Controlled sunrise marbling: a few broken mineral veins on mane/crest only.
# The ivory coat stays readable and does not become a noisy all-over pattern.
for x0, y0, x1, y1 in ((24, 56, 41, 62), (48, 56, 63, 61),
                       (104, 24, 111, 30), (104, 56, 117, 61)):
    for row in range(y0 + 2, y1, 3):
        start = x0 + 2 + ((row - y0) % 4)
        end = min(x1 - 1, start + max(2, (x1 - x0) // 3))
        draw.line((start, row, end, row), fill=(255, 238, 164, 255), width=1)
        if start + 2 < end:
            draw.point((start + 2, min(y1, row + 1)), fill=(255, 199, 82, 255))

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("build/generated/solaryn-resources")
target = out / "assets/aetherium_texturas_3d/textures/entity/solaryn.png"
target.parent.mkdir(parents=True, exist_ok=True)
image.save(target, optimize=True)
print(f"Generated Solaryn stepped pixel atlas: {target} ({SIZE}x{SIZE})")
