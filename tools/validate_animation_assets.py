#!/usr/bin/env python3
"""Validate GeckoLib animation JSON shape, keyframe values, and bone references."""
import json
import math
from pathlib import Path

ASSETS = [
    (Path("creatures/animals/kirin_jade/model.geo.json"),
     Path("creatures/animals/kirin_jade/animations.animation.json")),
    (Path("creatures/animals/jade_whisperfox/model.geo.json"),
     Path("creatures/animals/jade_whisperfox/animations.animation.json")),
]

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path}: cannot read valid JSON: {exc}") from exc

def validate(model_path, animation_path):
    errors = []
    if not model_path.exists():
        return [f"{model_path}: missing model"]
    if not animation_path.exists():
        return [f"{animation_path}: missing animation file"]
    model = load(model_path)
    animation_doc = load(animation_path)
    geometries = model.get("minecraft:geometry", [])
    if not geometries:
        return [f"{model_path}: missing minecraft:geometry"]
    known_bones = {bone.get("name") for geo in geometries for bone in geo.get("bones", [])}
    animations = animation_doc.get("animations")
    if not isinstance(animations, dict) or not animations:
        return [f"{animation_path}: missing animations object"]
    for name, animation in animations.items():
        length = animation.get("animation_length")
        if not isinstance(length, (int, float)) or not math.isfinite(length) or length <= 0:
            errors.append(f"{animation_path}: {name} has invalid animation_length")
            continue
        for bone_name, channels in animation.get("bones", {}).items():
            if bone_name not in known_bones:
                errors.append(f"{animation_path}: {name} references unknown bone {bone_name}")
            for channel in ("rotation", "position", "scale"):
                track = channels.get(channel)
                if track is None:
                    continue
                if not isinstance(track, dict) or not track:
                    errors.append(f"{animation_path}: {name}/{bone_name}/{channel} must use timed keyframes")
                    continue
                for timestamp, vector in track.items():
                    try:
                        t = float(timestamp)
                        values = [float(v) for v in vector]
                    except (TypeError, ValueError):
                        errors.append(f"{animation_path}: {name}/{bone_name}/{channel} has non-numeric keyframe")
                        continue
                    if not math.isfinite(t) or t < 0 or t > length or len(values) != 3 or not all(math.isfinite(v) for v in values):
                        errors.append(f"{animation_path}: {name}/{bone_name}/{channel} has invalid keyframe at {timestamp}")
    return errors

def main():
    errors = [error for model, anim in ASSETS for error in validate(model, anim)]
    if errors:
        print("\\n".join(errors))
        return 1
    print("Creature animation keyframes and bone references: OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
