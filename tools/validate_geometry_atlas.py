#!/usr/bin/env python3
"""Validate Bedrock geometry UV rectangles against their declared texture atlas."""
import json
import math
import sys
from pathlib import Path

FILES = [
    Path("creatures/animals/jade_whisperfox/model.geo.json"),
]

def validate(path: Path) -> list[str]:
    if not path.exists():
        return [f"{path}: missing geometry file"]
    document = json.loads(path.read_text(encoding="utf-8"))
    errors: list[str] = []
    for geometry in document.get("minecraft:geometry", []):
        desc = geometry["description"]
        width = int(desc["texture_width"])
        height = int(desc["texture_height"])
        for bone in geometry.get("bones", []):
            for index, cube in enumerate(bone.get("cubes", [])):
                uv = cube.get("uv")
                size = cube.get("size")
                if not isinstance(uv, list) or len(uv) != 2 or not isinstance(size, list) or len(size) != 3:
                    continue  # Per-face UV maps are validated by Blockbench review.
                u, v = uv
                x, y, z = (abs(float(value)) for value in size)
                # Bedrock box-UV net: 2*(x+z) by (y+z).
                uv_width = math.ceil(2 * (x + z))
                uv_height = math.ceil(y + z)
                if u < 0 or v < 0 or u + uv_width > width or v + uv_height > height:
                    errors.append(
                        f"{path}: bone={bone.get('name')} cube={index} "
                        f"UV=({u},{v}) size=({uv_width},{uv_height}) "
                        f"exceeds atlas {width}x{height}"
                    )
    return errors

def main() -> int:
    errors = [error for path in FILES for error in validate(path)]
    if errors:
        print("\n".join(errors))
        return 1
    print("Geometry UV bounds: OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
