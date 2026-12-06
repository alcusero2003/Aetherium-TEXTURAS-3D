#!/usr/bin/env python3
"""Validate creature geometry structure and every supported UV representation.

This is a static asset check. It does not replace opening the model in Blockbench
or rendering it in Minecraft.
"""
import json
import math
from pathlib import Path

FILES = [
    Path("creatures/animals/jade_whisperfox/model.geo.json"),
    Path("creatures/animals/kirin_jade/model.geo.json"),
    Path("creatures/animals/solaryn/model.geo.json"),
    Path("creatures/animals/umbrafang/model.geo.json"),
    Path("creatures/animals/skyray/model.geo.json"),
    Path("creatures/animals/skyray_calf/model.geo.json"),
    Path("creatures/animals/drakeling_onyx/model.geo.json"),
    *[Path(f"creatures/vanilla_hostiles/{name}/model.geo.json") for name in ("zombie", "skeleton", "creeper", "spider", "drowned")],
]

def finite_vector(value, length, label, errors):
    if not isinstance(value, list) or len(value) != length:
        errors.append(f"{label}: expected {length}-component array")
        return False
    try:
        numbers = [float(component) for component in value]
    except (TypeError, ValueError):
        errors.append(f"{label}: contains non-numeric component")
        return False
    if not all(math.isfinite(component) for component in numbers):
        errors.append(f"{label}: contains non-finite component")
        return False
    return True

def check_uv_rect(path, bone_name, cube_index, face_name, uv, size, width, height, errors):
    label = f"{path}: bone={bone_name} cube={cube_index} face={face_name}"
    if not finite_vector(uv, 2, label + " uv", errors):
        return
    if not finite_vector(size, 2, label + " uv_size", errors):
        return
    u, v = (float(value) for value in uv)
    du, dv = (float(value) for value in size)
    if du < 0 or dv < 0:
        errors.append(f"{label}: negative UV rectangle size")
    elif u < 0 or v < 0 or u + du > width or v + dv > height:
        errors.append(
            f"{label}: UV=({u},{v}) size=({du},{dv}) exceeds atlas {width}x{height}"
        )

def validate(path: Path) -> list[str]:
    if not path.exists():
        return [f"{path}: missing geometry file"]
    try:
        document = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"{path}: invalid JSON: {exc}"]
    errors = []
    geometries = document.get("minecraft:geometry")
    if not isinstance(geometries, list) or not geometries:
        return [f"{path}: missing minecraft:geometry array"]

    geometry_ids = []
    for geometry_index, geometry in enumerate(geometries):
        if not isinstance(geometry, dict):
            errors.append(f"{path}: geometry[{geometry_index}] is not an object")
            continue
        desc = geometry.get("description", {})
        if not isinstance(desc, dict):
            errors.append(f"{path}: geometry[{geometry_index}] has invalid description")
            continue
        width, height = desc.get("texture_width"), desc.get("texture_height")
        if not isinstance(width, int) or not isinstance(height, int) or width <= 0 or height <= 0:
            errors.append(f"{path}: invalid texture dimensions {width}x{height}")
            continue
        identifier = desc.get("identifier")
        if identifier:
            geometry_ids.append(identifier)
        bones = geometry.get("bones", [])
        if not isinstance(bones, list) or not bones:
            errors.append(f"{path}: geometry[{geometry_index}] has no bones")
            continue
        names = [bone.get("name") for bone in bones if isinstance(bone, dict)]
        if len(names) != len(bones):
            errors.append(f"{path}: geometry[{geometry_index}] contains a malformed bone")
        if len(names) != len(set(names)):
            errors.append(f"{path}: duplicate bone names")
        known = set(names)
        for bone in bones:
            if not isinstance(bone, dict):
                continue
            name = bone.get("name", "<unnamed>")
            parent = bone.get("parent")
            if parent and parent not in known:
                errors.append(f"{path}: bone={name} has missing parent={parent}")
            for field in ("pivot", "rotation"):
                if field in bone:
                    finite_vector(bone[field], 3, f"{path}: bone={name} {field}", errors)
            cubes = bone.get("cubes", [])
            if not isinstance(cubes, list):
                errors.append(f"{path}: bone={name} cubes must be an array")
                continue
            for index, cube in enumerate(cubes):
                if not isinstance(cube, dict):
                    errors.append(f"{path}: bone={name} cube={index} is not an object")
                    continue
                origin, size = cube.get("origin"), cube.get("size")
                if not finite_vector(origin, 3, f"{path}: bone={name} cube={index} origin", errors):
                    continue
                if not finite_vector(size, 3, f"{path}: bone={name} cube={index} size", errors):
                    continue
                dims = [abs(float(value)) for value in size]
                if min(dims) <= 0:
                    errors.append(f"{path}: bone={name} cube={index} has non-positive dimensions")
                    continue
                if "pivot" in cube:
                    finite_vector(cube["pivot"], 3, f"{path}: bone={name} cube={index} pivot", errors)
                if "rotation" in cube:
                    finite_vector(cube["rotation"], 3, f"{path}: bone={name} cube={index} rotation", errors)
                if "uv" not in cube:
                    errors.append(f"{path}: bone={name} cube={index} has no UV mapping")
                    continue
                uv = cube["uv"]
                if isinstance(uv, list):
                    if len(uv) != 2:
                        errors.append(f"{path}: bone={name} cube={index} has malformed box UV")
                        continue
                    u, v = (float(value) for value in uv)
                    x, y, z = dims
                    uv_width, uv_height = math.ceil(2 * (x + z)), math.ceil(y + z)
                    if not all(math.isfinite(value) for value in (u, v)):
                        errors.append(f"{path}: bone={name} cube={index} has non-finite box UV")
                    elif u < 0 or v < 0 or u + uv_width > width or v + uv_height > height:
                        errors.append(
                            f"{path}: bone={name} cube={index} "
                            f"UV=({u},{v}) size=({uv_width},{uv_height}) "
                            f"exceeds atlas {width}x{height}"
                        )
                elif isinstance(uv, dict):
                    face_dims = {
                        "north": (dims[0], dims[1]), "south": (dims[0], dims[1]),
                        "east": (dims[2], dims[1]), "west": (dims[2], dims[1]),
                        "up": (dims[0], dims[2]), "down": (dims[0], dims[2]),
                    }
                    for face_name, face in uv.items():
                        if face_name not in face_dims or not isinstance(face, dict):
                            errors.append(f"{path}: bone={name} cube={index} has invalid face {face_name}")
                            continue
                        face_uv = face.get("uv")
                        face_size = face.get("uv_size", face_dims[face_name])
                        check_uv_rect(path, name, index, face_name, face_uv, face_size, width, height, errors)
                else:
                    errors.append(f"{path}: bone={name} cube={index} has unsupported UV mapping")
    if len(geometry_ids) != len(set(geometry_ids)):
        errors.append(f"{path}: duplicate geometry identifiers")
    return errors

def main() -> int:
    errors = [error for path in FILES for error in validate(path)]
    if errors:
        print("\\n".join(errors))
        return 1
    print("Creature geometry structure and supported UV bounds: OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
