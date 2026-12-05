#!/usr/bin/env python3
"""Validate UV atlas bounds and basic geometry structure for creature models."""
import json
import math
from pathlib import Path

FILES = [
    Path("creatures/animals/jade_whisperfox/model.geo.json"),
    Path("creatures/animals/kirin_jade/model.geo.json"),
]

def validate(path: Path) -> list[str]:
    if not path.exists():
        return [f"{path}: missing geometry file"]
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path}: invalid JSON: {exc}"]
    errors: list[str] = []
    geometries = document.get("minecraft:geometry")
    if not isinstance(geometries, list) or not geometries:
        return [f"{path}: missing minecraft:geometry array"]
    for geometry in geometries:
        desc = geometry.get("description", {})
        width = int(desc.get("texture_width", 0))
        height = int(desc.get("texture_height", 0))
        if width <= 0 or height <= 0:
            errors.append(f"{path}: invalid texture dimensions {width}x{height}")
            continue
        bones = geometry.get("bones", [])
        names = [bone.get("name") for bone in bones]
        if len(names) != len(set(names)):
            errors.append(f"{path}: duplicate bone names")
        known = set(names)
        for bone in bones:
            parent = bone.get("parent")
            if parent and parent not in known:
                errors.append(f"{path}: bone={bone.get('name')} has missing parent={parent}")
            for index, cube in enumerate(bone.get("cubes", [])):
                uv = cube.get("uv")
                size = cube.get("size")
                if not isinstance(uv, list) or len(uv) != 2 or not isinstance(size, list) or len(size) != 3:
                    continue  # Per-face UV maps require visual review in Blockbench.
                try:
                    u, v = (float(value) for value in uv)
                    x, y, z = (abs(float(value)) for value in size)
                except (TypeError, ValueError):
                    errors.append(f"{path}: bone={bone.get('name')} cube={index} has non-numeric UV/size")
                    continue
                if not all(math.isfinite(value) for value in (u, v, x, y, z)) or min(x, y, z) <= 0:
                    errors.append(f"{path}: bone={bone.get('name')} cube={index} has invalid UV/size")
                    continue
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
    print("Creature geometry structure and UV bounds: OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
