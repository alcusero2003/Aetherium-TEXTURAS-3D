#!/usr/bin/env python3
"""Generate deterministic 128x128 pixel atlases for Skyray adult and juvenile."""
from pathlib import Path
import sys
from PIL import Image, ImageDraw

SIZE = 128
DEEP = (24, 37, 91, 255)
MID = (39, 91, 165, 255)
LIGHT = (83, 174, 220, 255)
CYAN = (117, 231, 231, 255)
IVORY = (221, 235, 235, 255)
SHADOW = (15, 25, 57, 255)
GOLD = (190, 176, 117, 255)
EYE = (8, 19, 37, 255)

def build(path, juvenile=False):
    image = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    d = ImageDraw.Draw(image)
    def rect(box, color): d.rectangle(box, fill=color)
    # Regions follow the documented per-bone UV layout; hard pixel edges only.
    rect((0,0,47,23), MID); rect((0,0,47,5), DEEP); rect((0,19,47,23), SHADOW)
    for x in range(3,46,8):
        d.line((x,7,x+3,10,x+6,10), fill=LIGHT, width=1)
    rect((0,24,47,35), IVORY); rect((0,24,47,26), LIGHT)
    for x in range(4,45,9):
        d.point((x,30), fill=(126,157,184,255)); d.point((x+2,32), fill=(126,157,184,255))
    rect((48,0,71,15), MID); rect((48,0,71,3), CYAN)
    rect((72,0,95,11), IVORY); rect((72,0,95,13), IVORY)
    rect((96,0,111,7), LIGHT); rect((112,0,127,7), LIGHT)
    # Left/right fins: layered blue facets with pale leading edge and dark underside.
    for x0,y0,x1,y1 in ((0,40,27,51),(32,40,59,51),(64,40,87,51),
                        (0,56,27,67),(32,56,59,67),(64,56,87,67)):
        rect((x0,y0,x1,y1), MID)
        rect((x0,y0,x1,y0+2), LIGHT)
        rect((x0,y1-2,x1,y1), DEEP)
        for x in range(x0+3,x1,6):
            d.line((x,y0+3,min(x+4,x1),y1-3), fill=CYAN, width=1)
    rect((96,40,111,42), DEEP); rect((96,43,111,45), MID)
    rect((96,56,111,58), LIGHT); rect((96,59,111,61), MID); rect((112,56,127,59), CYAN)
    # Eyes and crystal core; emission is intentionally tiny.
    rect((0,80,5,83), DEEP); rect((8,80,13,83), DEEP)
    rect((1,80,2,81), CYAN); rect((9,80,10,81), CYAN)
    rect((32,80,39,85), GOLD); rect((34,81,37,84), CYAN)
    # Constellation marks: sparse, connected pixel stars, not random noise.
    for x,y in ((5,12),(15,15),(25,9),(35,16),(42,11),(9,28),(20,31),(33,27),(41,32)):
        d.point((x,y), fill=CYAN)
    if juvenile:
        # Softer, brighter belly and more rounded juvenile markings.
        rect((0,24,47,35), (235,244,239,255))
        for x,y in ((8,9),(18,13),(29,8),(38,14)):
            rect((x,y,x+1,y+1), (151,239,234,255))
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    image.save(target, optimize=True)
    print(f"Generated {target} ({SIZE}x{SIZE})")

out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("build/generated/skyray-resources")
build(out / "assets/aetherium_texturas_3d/textures/entity/skyray.png")
build(out / "assets/aetherium_texturas_3d/textures/entity/skyray_calf.png", True)
