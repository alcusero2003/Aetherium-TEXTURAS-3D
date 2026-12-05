#!/usr/bin/env python3
"""Generate Umbrafang's 128x128 faceted pixel-art atlas deterministically."""
from pathlib import Path
import random
import sys
from PIL import Image, ImageDraw

OUT = Path(sys.argv[1]) / "assets/aetherium_texturas_3d/textures/entity/umbrafang.png"
OUT.parent.mkdir(parents=True, exist_ok=True)
rng = random.Random(0xA37E)
img = Image.new("RGBA", (128, 128), (0, 0, 0, 0))
px = img.load()
# Material swatches are deliberately separated into readable pixel-art regions.
swatches = [
    (0, 0, 32, 32, [(17, 20, 34, 255), (24, 27, 47, 255), (35, 35, 62, 255), (49, 43, 76, 255)]),
    (32, 0, 64, 32, [(29, 24, 47, 255), (48, 34, 68, 255), (68, 45, 87, 255), (89, 61, 105, 255)]),
    (64, 0, 96, 32, [(72, 78, 99, 255), (103, 111, 132, 255), (142, 151, 168, 255), (184, 190, 199, 255)]),
    (96, 0, 128, 32, [(20, 22, 36, 255), (35, 37, 54, 255), (54, 57, 76, 255), (83, 85, 104, 255)]),
    (0, 32, 32, 64, [(24, 25, 40, 255), (39, 37, 57, 255), (60, 50, 73, 255), (85, 68, 89, 255)]),
    (32, 32, 64, 64, [(37, 38, 53, 255), (59, 61, 78, 255), (88, 91, 111, 255), (124, 130, 147, 255)]),
    (64, 32, 96, 64, [(25, 22, 39, 255), (43, 32, 60, 255), (65, 44, 81, 255), (94, 58, 102, 255)]),
    (96, 32, 128, 64, [(35, 36, 48, 255), (62, 63, 76, 255), (95, 96, 111, 255), (139, 140, 151, 255)]),
    (0, 64, 32, 96, [(28, 29, 40, 255), (47, 48, 62, 255), (73, 74, 89, 255), (106, 108, 123, 255)]),
    (32, 64, 64, 96, [(19, 18, 31, 255), (37, 29, 52, 255), (60, 40, 76, 255), (91, 54, 105, 255)]),
    (64, 64, 96, 96, [(39, 36, 47, 255), (70, 61, 73, 255), (111, 91, 98, 255), (154, 126, 121, 255)]),
    (96, 64, 128, 96, [(31, 33, 46, 255), (54, 57, 73, 255), (85, 90, 107, 255), (123, 129, 145, 255)]),
]
for x0, y0, x1, y1, palette in swatches:
    for y in range(y0, y1):
        for x in range(x0, x1):
            shade = (x // 8 + y // 8 + rng.randrange(0, 3)) % len(palette)
            px[x, y] = palette[shade]
# Fine stepped marbling and eclipse streaks across the coat plates.
draw = ImageDraw.Draw(img)
for row in range(7):
    y = 6 + row * 16
    start = 4 + (row % 3) * 5
    draw.line([(start, y), (start + 5, y), (start + 5, y + 2), (start + 12, y + 2)],
              fill=(118, 111, 139, 255), width=1)
    draw.point((start + 13, y + 3), fill=(173, 169, 186, 255))
# Silver crescent/chest sigil swatch.
draw.polygon([(78, 74), (84, 70), (90, 74), (88, 82), (82, 85), (77, 81)],
             fill=(151, 161, 184, 255))
draw.polygon([(82, 74), (87, 73), (85, 80), (81, 81)],
             fill=(44, 38, 64, 255))
# Two dedicated 8x8 anime eye islands, each with a dark rim, scarlet iris and glints.
for ox in (0, 8):
    draw.rectangle((ox, 120, ox + 7, 127), fill=(17, 13, 24, 255))
    draw.rectangle((ox + 1, 121, ox + 6, 126), fill=(197, 195, 203, 255))
    draw.rectangle((ox + 2, 121, ox + 5, 126), fill=(155, 44, 68, 255))
    draw.rectangle((ox + 3, 122, ox + 4, 126), fill=(42, 17, 34, 255))
    draw.point((ox + 2, 122), fill=(255, 218, 218, 255))
    draw.point((ox + 5, 123), fill=(255, 111, 132, 255))
img.save(OUT)
print(f"Generated Umbrafang atlas: {OUT} (128x128)")
