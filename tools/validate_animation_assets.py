#!/usr/bin/env python3
"""Validate GeckoLib/Bedrock animation tracks and referenced geometry bones."""
import json
import math
from pathlib import Path

ASSETS = [
    (Path("creatures/animals/kirin_jade/model.geo.json"),
     Path("creatures/animals/kirin_jade/animations.animation.json")),
    (Path("creatures/animals/solaryn/model.geo.json"),
     Path("creatures/animals/solaryn/animations.animation.json")),
    (Path("creatures/animals/umbrafang/model.geo.json"),
     Path("creatures/animals/umbrafang/animations.animation.json")),
    (Path("creatures/animals/jade_whisperfox/model.geo.json"),
     Path("creatures/animals/jade_whisperfox/animations.animation.json")),
    (Path("creatures/animals/skyray/model.geo.json"),
     Path("creatures/animals/skyray/animations.animation.json")),
    (Path("creatures/animals/skyray_calf/model.geo.json"),
     Path("creatures/animals/skyray_calf/animations.animation.json")),
    (Path("creatures/animals/drakeling_onyx/model.geo.json"),
     Path("creatures/animals/drakeling_onyx/animations.animation.json")),
    *[(Path(f"creatures/vanilla_hostiles/{name}/model.geo.json"), Path(f"creatures/vanilla_hostiles/{name}/animations.animation.json")) for name in ("zombie", "skeleton", "creeper", "spider", "drowned")],
]

def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise ValueError(f"{path}: cannot read valid JSON: {exc}") from exc

def valid_vector(vector):
    """Accept numeric vectors and non-empty Molang expressions in vector tracks."""
    if not isinstance(vector, list) or len(vector) != 3:
        return False
    for value in vector:
        if isinstance(value, bool):
            return False
        if isinstance(value, (int, float)):
            if not math.isfinite(value):
                return False
        elif isinstance(value, str):
            if not value.strip():
                return False
        else:
            return False
    return True

def validate(model_path, animation_path):
    errors = []
    if not model_path.exists():
        return [f"{model_path}: missing model"]
    if not animation_path.exists():
        return [f"{animation_path}: missing animation file"]
    model = load(model_path)
    animation_doc = load(animation_path)
    geometries = model.get("minecraft:geometry", [])
    if not isinstance(geometries, list) or not geometries:
        return [f"{model_path}: missing minecraft:geometry"]
    known_bones = {
        bone.get("name")
        for geo in geometries
        for bone in geo.get("bones", [])
        if isinstance(bone, dict) and isinstance(bone.get("name"), str)
    }
    animations = animation_doc.get("animations")
    if not isinstance(animations, dict) or not animations:
        return [f"{animation_path}: missing animations object"]
    family = model_path.parent.name
    required_clips = {
        "zombie": {"idle", "walk", "attack", "hurt"},
        "skeleton": {"idle", "walk", "aim", "shoot", "hurt"},
        "creeper": {"idle", "walk", "swell", "hurt"},
        "spider": {"idle", "crawl", "scuttle", "attack", "hurt"},
        "drowned": {"idle", "walk", "swim", "attack", "hurt"},
    }.get(family)
    if required_clips:
        present_clips = {key.rsplit(".", 1)[-1] for key in animations}
        missing = required_clips - present_clips
        if missing:
            errors.append(f"{animation_path}: missing family clips {sorted(missing)}")
        for clip in required_clips & present_clips:
            entry = next(value for key, value in animations.items() if key.endswith("." + clip))
            if not entry.get("bones"):
                errors.append(f"{animation_path}: {clip} has no animated bones")
    for name, animation in animations.items():
        length = animation.get("animation_length")
        if not isinstance(length, (int, float)) or isinstance(length, bool) or not math.isfinite(length) or length <= 0:
            errors.append(f"{animation_path}: {name} has invalid animation_length")
            continue
        bones = animation.get("bones", {})
        if not isinstance(bones, dict):
            errors.append(f"{animation_path}: {name} has invalid bones object")
            continue
        for bone_name, channels in bones.items():
            if bone_name not in known_bones:
                errors.append(f"{animation_path}: {name} references unknown bone {bone_name}")
            if not isinstance(channels, dict):
                errors.append(f"{animation_path}: {name}/{bone_name} has invalid channel object")
                continue
            for channel in ("rotation", "position", "scale"):
                track = channels.get(channel)
                if track is None:
                    continue
                # Bedrock/GeckoLib supports a single vector (including Molang expressions)
                # as well as a timestamp -> vector keyframe map.
                if isinstance(track, list):
                    if not valid_vector(track):
                        errors.append(f"{animation_path}: {name}/{bone_name}/{channel} has invalid vector track")
                    continue
                if not isinstance(track, dict) or not track:
                    errors.append(f"{animation_path}: {name}/{bone_name}/{channel} has invalid keyframe track")
                    continue
                for timestamp, vector in track.items():
                    try:
                        t = float(timestamp)
                    except (TypeError, ValueError):
                        errors.append(f"{animation_path}: {name}/{bone_name}/{channel} has invalid timestamp {timestamp}")
                        continue
                    if not math.isfinite(t) or t < 0 or t > length:
                        errors.append(f"{animation_path}: {name}/{bone_name}/{channel} timestamp {timestamp} outside animation")
                    if not valid_vector(vector):
                        errors.append(f"{animation_path}: {name}/{bone_name}/{channel} has invalid vector at {timestamp}")
    return errors

def main():
    errors = [error for model, anim in ASSETS for error in validate(model, anim)]
    if errors:
        print("\\n".join(errors))
        return 1
    print("Creature animation tracks and bone references: OK")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
