#!/usr/bin/env python3
"""Generate a deterministic first-pass 128x128 pixel atlas for Drakeling Onyx."""
import json
import random
import sys
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "creatures/animals/drakeling_onyx/model.geo.json"
SIZE = 128
rng = random.Random(6122026)
image = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
draw = ImageDraw.Draw(image)

PALETTES = {
    "membrane": [(34, 20, 48, 255), (63, 35, 78, 255), (91, 49, 111, 255), (127, 76, 145, 255), (166, 111, 177, 255)],
    "violet": [(35, 20, 55, 255), (67, 39, 100, 255), (105, 65, 151, 255), (151, 104, 190, 255), (197, 158, 222, 255)],
    "eye": [(22, 15, 33, 255), (76, 40, 116, 255), (143, 84, 210, 255), (206, 160, 255, 255), (244, 229, 255, 255)],
    "onyx": [(19, 23, 32, 255), (34, 40, 53, 255), (57, 66, 81, 255), (91, 103, 119, 255), (145, 157, 169, 255)],
}

def palette_for(name):
    if name.startswith("wing"):
        return PALETTES["membrane"]
    if name.startswith("horn") or name in ("tail_spade", "shoulder_crest"):
        return PALETTES["violet"]
    if name.startswith("eye"):
        return PALETTES["eye"]
    return PALETTES["onyx"]

def paint_island(box, palette, bone_name):
    x0, y0, x1, y1 = box
    if x1 < x0 or y1 < y0:
        return
    width, height = x1 - x0 + 1, y1 - y0 + 1
    draw.rectangle(box, fill=palette[1])
    # Hard-edged planes create a faceted, block-compatible surface.
    draw.rectangle((x0, y0, x1, min(y1, y0 + max(1, height // 5))), fill=palette[3])
    draw.rectangle((x0, max(y0, y1 - max(1, height // 4)), x1, y1), fill=palette[0])
    for row in range(y0 + 2, y1, 4):
        offset = (row - y0) // 2
        for x in range(x0 + 2 + offset, x1, 7):
            draw.rectangle((x, row, min(x1, x + 1), min(y1, row + 1)),
                           fill=palette[2 if (x // 7 + row // 4) % 2 else 3])
    if bone_name.startswith("wing"):
        # Membrane struts: broken, stepped violet lines, not smooth gradients.
        for x in range(x0 + 2, x1, 5):
            draw.line((x, y0 + 1, min(x1, x + 2), y1 - 1), fill=palette[3], width=1)
    elif bone_name in ("tail_spade", "shoulder_crest", "horn_left", "horn_right"):
        # Sparse mineral veins; keep the dark base dominant.
        for row in range(y0 + 2, y1, 4):
            start = x0 + 2 + ((row - y0) % 3)
            if start + 3 <= x1:
                draw.line((start, row, start + 3, min(y1, row + 1)), fill=palette[4], width=1)
    elif bone_name.startswith("eye"):
        draw.line((x0, y0, x1, y0), fill=palette[0], width=1)
        draw.point((min(x1, x0 + 1), min(y1, y0 + 1)), fill=palette[4])

def main():
    model = json.loads(MODEL.read_text(encoding="utf-8"))
    geometry = model["minecraft:geometry"][0]
    if geometry["description"]["texture_width"] != SIZE or geometry["description"]["texture_height"] != SIZE:
        raise SystemExit("Drakeling Onyx model must declare a 128x128 atlas")
    for bone in geometry["bones"]:
        for cube in bone.get("cubes", []):
            x, y, z = (abs(float(value)) for value in cube["size"])
            u, v = (int(value) for value in cube["uv"])
            width, height = int(2 * (x + z)), int(y + z)
            if u < 0 or v < 0 or u + width > SIZE or v + height > SIZE:
                raise SystemExit(f"UV out of bounds for {bone['name']}: {(u, v, width, height)}")
            paint_island((u, v, u + width - 1, v + height - 1), palette_for(bone["name"]), bone["name"])
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("build/generated/drakeling-onyx-resources")
    target = output / "assets/aetherium_texturas_3d/textures/entity/drakeling_onyx.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, optimize=True)
    print(f"Generated Drakeling Onyx first-pass atlas: {target} ({SIZE}x{SIZE})")

if __name__ == "__main__":
    main()
