"""Deterministic, geometry-labelled 2D synthetic scenes for AI NOMAD N02.

These SVGs are controlled visual stimuli, not photorealistic sensor simulations.
Ground truth is generated only from declared scene geometry and scenario metadata.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any

SCENE_SPECS: tuple[dict[str, Any], ...] = (
    {"id": "camera_on_clear", "camera": True, "objects": [{"id": "obj_front", "x": 0.0, "y": -5.0, "vx": 0.0, "vy": 0.0, "radius": 0.65}], "occluders": []},
    {"id": "camera_off_front", "camera": False, "objects": [{"id": "obj_front", "x": 0.0, "y": -5.0, "vx": 0.0, "vy": 0.0, "radius": 0.65}], "occluders": []},
    {"id": "front_occlusion", "camera": True, "objects": [{"id": "obj_front", "x": 0.0, "y": -7.0, "vx": 0.0, "vy": 0.0, "radius": 0.65}], "occluders": [{"id": "wall_front", "x": 0.0, "y": -4.2, "radius": 1.15}]},
    {"id": "left_crossing", "camera": True, "objects": [{"id": "obj_crossing", "x": -4.0, "y": -1.0, "vx": 1.0, "vy": 0.25, "radius": 0.55}], "occluders": []},
    {"id": "rear_approach", "camera": False, "objects": [{"id": "obj_rear", "x": 0.0, "y": 6.0, "vx": 0.0, "vy": -0.8, "radius": 0.7}], "occluders": []},
    {"id": "multi_object", "camera": True, "objects": [{"id": "obj_front", "x": 1.0, "y": -5.0, "vx": 0.0, "vy": 0.0, "radius": 0.55}, {"id": "obj_left", "x": -5.0, "y": 0.0, "vx": 0.2, "vy": 0.0, "radius": 0.6}, {"id": "obj_rear", "x": 0.0, "y": 5.5, "vx": 0.0, "vy": 0.0, "radius": 0.7}], "occluders": []},
)

def _sector(x: float, y: float) -> str:
    if abs(x) >= abs(y):
        return "RIGHT" if x >= 0 else "LEFT"
    return "REAR" if y >= 0 else "FRONT"

def _occluded(obj: dict[str, Any], occluders: list[dict[str, Any]]) -> bool:
    # Distance from each occluder centre to the wearer-object line segment.
    ax, ay, bx, by = 0.0, 0.0, float(obj["x"]), float(obj["y"])
    dx, dy = bx - ax, by - ay
    denom = dx * dx + dy * dy
    for wall in occluders:
        t = 0.0 if denom == 0 else max(0.0, min(1.0, (wall["x"] * dx + wall["y"] * dy) / denom))
        px, py = t * dx, t * dy
        if (wall["x"] - px) ** 2 + (wall["y"] - py) ** 2 <= float(wall["radius"]) ** 2:
            return True
    return False

def build_scene_records() -> list[dict[str, Any]]:
    records = []
    for spec in SCENE_SPECS:
        objects = []
        for obj in spec["objects"]:
            objects.append({
                **obj,
                "sector_gt": _sector(float(obj["x"]), float(obj["y"])),
                "geometrically_occluded_gt": _occluded(obj, spec["occluders"]),
                "camera_available": bool(spec["camera"]),
            })
        records.append({
            "scene_id": spec["id"],
            "camera_state": "ON" if spec["camera"] else "PHYSICALLY_OFF_SIMULATED",
            "objects_gt": objects,
            "occluders_gt": spec["occluders"],
            "detection_output": "UNKNOWN",
            "hazard_output": "UNKNOWN",
            "ground_truth_source": "DECLARED_SYNTHETIC_SCENE_GEOMETRY",
            "human_annotation_used": False,
            "pseudo_labels_used": False,
        })
    return records

def render_scene_svg(record: dict[str, Any], width: int = 800, height: int = 800) -> str:
    if width < 200 or height < 200:
        raise ValueError("width and height must be at least 200")
    scale = min(width, height) / 20.0
    cx, cy = width / 2.0, height / 2.0
    def point(x: float, y: float) -> tuple[float, float]:
        return cx + x * scale, cy + y * scale
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<rect width="100%" height="100%" fill="#f5f7fa"/>',
        f'<text x="24" y="34" font-family="sans-serif" font-size="18" fill="#172b4d">{record["scene_id"]}</text>',
        f'<text x="24" y="60" font-family="sans-serif" font-size="13" fill="#42526e">CAMERA {record["camera_state"]} | SYNTHETIC GEOMETRY</text>',
    ]
    for angle in range(0, 360, 15):
        import math
        rad = math.radians(angle)
        x2, y2 = point(9.5 * math.sin(rad), -9.5 * math.cos(rad))
        parts.append(f'<line x1="{cx:.2f}" y1="{cy:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#e1e6ed" stroke-width="1"/>')
    for wall in record["occluders_gt"]:
        x, y = point(float(wall["x"]), float(wall["y"]))
        r = float(wall["radius"]) * scale
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#8b95a5" stroke="#4b5563" stroke-width="2"/>')
        parts.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="middle" font-size="11" fill="#ffffff">OCC</text>')
    for obj in record["objects_gt"]:
        x, y = point(float(obj["x"]), float(obj["y"]))
        r = float(obj["radius"]) * scale
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>')
        parts.append(f'<text x="{x + r + 5:.2f}" y="{y:.2f}" font-family="sans-serif" font-size="12" fill="#172b4d">{obj["id"]}</text>')
    parts.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="18" fill="#2563eb" stroke="#ffffff" stroke-width="3"/>')
    parts.append(f'<text x="{cx:.2f}" y="{cy + 34:.2f}" text-anchor="middle" font-family="sans-serif" font-size="12" fill="#172b4d">WEARER</text>')
    parts.append('</svg>')
    return "\n".join(parts) + "\n"

def generate_synthetic_dataset(output_dir: str | Path) -> dict[str, Any]:
    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    records = build_scene_records()
    entries = []
    for record in records:
        stem = record["scene_id"]
        svg_path = root / f"{stem}.svg"
        label_path = root / f"{stem}.json"
        svg_bytes = render_scene_svg(record).encode("utf-8")
        label_bytes = (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")
        svg_path.write_bytes(svg_bytes)
        label_path.write_bytes(label_bytes)
        entries.append({
            "scene_id": stem,
            "image_file": svg_path.name,
            "image_sha256": hashlib.sha256(svg_bytes).hexdigest(),
            "label_file": label_path.name,
            "label_sha256": hashlib.sha256(label_bytes).hexdigest(),
        })
    manifest = {
        "dataset_id": "PUI89_N02_SYNTHETIC_SCENES_V0_1",
        "format": "SVG vector images + JSON geometry ground truth",
        "scene_count": len(entries),
        "ground_truth_policy": "synthetic geometry only; no human annotation or pseudo-labels",
        "limitations": ["2D top-down illustrative scenes", "not photorealistic", "not a calibrated sensor simulator", "not evidence of real-world detection or safety"],
        "files": entries,
    }
    manifest_path = root / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    manifest_bytes = manifest_path.read_bytes()
    return {"manifest": manifest, "manifest_sha256": hashlib.sha256(manifest_bytes).hexdigest(), "manifest_path": str(manifest_path)}
