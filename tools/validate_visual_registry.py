#!/usr/bin/env python3
"""Validate the Fabric visual registry structure and its species identity set."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
path = ROOT / "data/species-visual-registry-v1.json"
with path.open(encoding="utf-8") as handle:
    registry = json.load(handle)

def fail(message):
    raise SystemExit(f"ERROR: {message}")

entries = registry.get("entities", [])
seen = set()
required = ("id", "name", "group", "kind", "visual_state", "renderer")
for item in entries:
    for key in required:
        if not item.get(key):
            fail(f"missing {key} in visual entry {item.get('id', '<unknown>')}")
    sid = item["id"]
    if sid in seen:
        fail(f"duplicate species ID: {sid}")
    seen.add(sid)
    if not sid.startswith("aetherium:"):
        fail(f"species ID outside aetherium namespace: {sid}")
    assets = item.get("required_assets")
    if not isinstance(assets, list) or not assets:
        fail(f"missing required asset checklist for {sid}")
    if item.get("runtime_verified") is not False:
        fail(f"{sid}: registry must not claim runtime verification without test evidence")

if registry.get("total_unique_species") != len(seen):
    fail(f"total_unique_species mismatch: expected {len(seen)}, got {registry.get('total_unique_species')}")
if registry.get("namespace") != "aetherium":
    fail("unexpected namespace")
if registry.get("art_direction") != "anime_3d_within_minecraft":
    fail("unexpected or missing art direction")

print(f"OK: {len(seen)} unique visual entries; no duplicate IDs or unsupported runtime claims.")
