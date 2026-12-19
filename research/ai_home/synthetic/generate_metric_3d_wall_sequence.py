"""Dependency-free metric 3D wall-scene renderer for AI HOME synthetic research.

Coordinate system: right-handed world frame, +X right, +Y up, +Z from
camera toward the wall. The wall is a plane at z=4 metres. Each pixel is
formed by pinhole-camera ray/plane intersection; depth is the camera-ray
distance in metres (stored as 16-bit millimetres). Labels come from analytic
scene geometry, never model predictions or human annotation.

This is a controlled synthetic geometry benchmark, not a validated model of
real building deterioration or a complete 4D reconstruction system.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path

WIDTH_DEFAULT = 160
HEIGHT_DEFAULT = 120
WALL_Z_M = 4.0
WALL_WIDTH_M = 4.0
WALL_HEIGHT_M = 3.0
FX_DEFAULT = 150.0
FY_DEFAULT = 150.0


def _write_pnm(path: Path, magic: bytes, width: int, height: int,
               max_value: int, pixels: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(magic + b"\n" + f"{width} {height}\n{max_value}\n".encode("ascii") + pixels)


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _world_ray(px: int, py: int, width: int, height: int, fx: float, fy: float,
               camera_x: float, camera_y: float, yaw: float):
    x_cam = (px + 0.5 - width / 2.0) / fx
    y_cam = -(py + 0.5 - height / 2.0) / fy
    cos_y, sin_y = math.cos(yaw), math.sin(yaw)
    dx = cos_y * x_cam + sin_y
    dy = y_cam
    dz = -sin_y * x_cam + cos_y
    if dz <= 1e-9:
        return None
    distance = (WALL_Z_M) / dz
    if distance <= 0:
        return None
    return distance, camera_x + distance * dx, camera_y + distance * dy


def generate(output: Path, frames: int = 8, width: int = WIDTH_DEFAULT,
             height: int = HEIGHT_DEFAULT, seed: int = 89) -> dict:
    if frames < 2:
        raise ValueError("frames must be >= 2")
    if width < 32 or height < 32:
        raise ValueError("width and height must both be >= 32")

    output.mkdir(parents=True, exist_ok=True)
    rgb_dir, gt_dir = output / "frames", output / "ground_truth"
    rgb_dir.mkdir(exist_ok=True)
    gt_dir.mkdir(exist_ok=True)

    fx = FX_DEFAULT * width / WIDTH_DEFAULT
    fy = FY_DEFAULT * height / HEIGHT_DEFAULT
    camera_y = 1.5
    event_start = max(1, frames // 4)
    records = []
    event_records = [{
        "event_id": "wall-crack-growth-001", "event_type": "CRACK_GEOMETRY_CHANGE",
        "start_frame": event_start, "end_frame": frames - 1,
        "ground_truth_source": "ANALYTIC_SCENE_GEOMETRY"
    }, {
        "event_id": "wall-moisture-growth-001", "event_type": "MOISTURE_REGION_CHANGE",
        "start_frame": event_start, "end_frame": frames - 1,
        "ground_truth_source": "ANALYTIC_SCENE_GEOMETRY"
    }]

    for frame in range(frames):
        progress = max(0.0, (frame - event_start) / max(1, frames - 1 - event_start))
        # Camera translates laterally and yaws slightly: a genuine changing
        # viewpoint over one static metric wall coordinate frame.
        camera_x = -0.22 + 0.44 * frame / (frames - 1)
        yaw = -0.035 + 0.07 * frame / (frames - 1)
        rgb = bytearray(width * height * 3)
        crack_mask = bytearray(width * height)
        moisture_mask = bytearray(width * height)
        depth_mm = bytearray(width * height * 2)
        for py in range(height):
            for px in range(width):
                idx = py * width + px
                hit = _world_ray(px, py, width, height, fx, fy,
                                 camera_x, camera_y, yaw)
                if hit is None:
                    rgb[idx * 3:idx * 3 + 3] = bytes((12, 16, 20))
                    continue
                distance, wx, wy = hit
                inside = (-WALL_WIDTH_M / 2 <= wx <= WALL_WIDTH_M / 2
                          and 0 <= wy <= WALL_HEIGHT_M)
                if not inside:
                    rgb[idx * 3:idx * 3 + 3] = bytes((12, 16, 20))
                    continue

                # Analytic crack polyline in the wall's metric coordinates.
                crack_end_y = 0.55 + 1.75 * (0.25 + 0.75 * progress)
                crack_x = -0.55 + 0.10 * progress * (wy / WALL_HEIGHT_M)
                crack_present = (0.55 <= wy <= crack_end_y
                                 and abs(wx - crack_x) <= (0.008 + 0.010 * progress))
                # Expanding elliptical moisture patch; appearance only.
                wet_rx = 0.04 + 0.38 * progress
                wet_ry = 0.03 + 0.30 * progress
                wet_present = (((wx - 0.82) / wet_rx) ** 2
                               + ((wy - 0.72) / wet_ry) ** 2 <= 1.0)

                if crack_present:
                    color = (48, 43, 40)
                    crack_mask[idx] = 255
                elif wet_present:
                    color = (100, 139, 160)
                    moisture_mask[idx] = 255
                else:
                    # Mild deterministic wall texture, generated from world
                    # coordinates; no stochastic labels or external assets.
                    grain = int((math.sin(wx * 31.0) * math.cos(wy * 27.0) + 1) * 4)
                    color = (218 - grain, 213 - grain, 201 - grain)
                rgb[idx * 3:idx * 3 + 3] = bytes(color)
                # PGM maxval=65535, network byte order. Store ray distance mm.
                mm = max(1, min(65535, round(distance * 1000)))
                depth_mm[idx * 2] = (mm >> 8) & 255
                depth_mm[idx * 2 + 1] = mm & 255

        stem = f"frame_{frame:05d}"
        artifacts = {
            "rgb": (rgb_dir / f"{stem}.ppm", b"P6", 255, bytes(rgb)),
            "crack_mask": (gt_dir / f"{stem}_crack.pgm", b"P5", 255, bytes(crack_mask)),
            "moisture_mask": (gt_dir / f"{stem}_moisture.pgm", b"P5", 255, bytes(moisture_mask)),
            "depth_mm": (gt_dir / f"{stem}_depth_mm.pgm", b"P5", 65535, bytes(depth_mm))
        }
        artifact_info = {}
        for name, (path, magic, maxval, payload) in artifacts.items():
            _write_pnm(path, magic, width, height, maxval, payload)
            artifact_info[name] = {
                "path": str(path.relative_to(output)),
                "sha256": _sha256(path),
                "width_px": width,
                "height_px": height,
                "encoding": "uint16_big_endian_millimetres" if name == "depth_mm" else "uint8"
            }

        records.append({
            "schema_version": "1.0.0",
            "sample_id": f"aihome-metric3d-{frame:05d}",
            "sequence_id": "aihome-metric3d-sequence-001",
            "frame_index": frame,
            "timestamp_s": round(frame / 2.0, 6),
            "coordinate_frame": {
                "world_frame_id": "wall_world",
                "units": "metre",
                "handedness": "right",
                "axis_convention": "+X right, +Y up, +Z camera-to-wall"
            },
            "camera": {
                "model": "pinhole",
                "intrinsics": {"fx_px": fx, "fy_px": fy,
                               "cx_px": width / 2.0, "cy_px": height / 2.0},
                "camera_to_world": {
                    "translation_m": [camera_x, camera_y, 0.0],
                    "yaw_rad": yaw
                }
            },
            "scene_geometry": {
                "wall_plane": {"z_m": WALL_Z_M, "width_m": WALL_WIDTH_M,
                               "height_m": WALL_HEIGHT_M},
                "crack": {"x_base_m": -0.55, "growth_progress": progress,
                          "width_m": 0.016 + 0.020 * progress,
                          "end_y_m": 0.55 + 1.75 * (0.25 + 0.75 * progress)},
                "moisture_ellipse": {"center_m": [0.82, 0.72],
                                     "radii_m": [0.04 + 0.38 * progress,
                                                 0.03 + 0.30 * progress]}
            },
            "artifacts": artifact_info,
            "ground_truth": {
                "crack_geometry": {"state": "PRESENT" if progress > 0 else "BASELINE",
                                   "source": "ANALYTIC_SCENE_GEOMETRY",
                                   "mask_path": artifact_info["crack_mask"]["path"]},
                "moisture_appearance": {"state": "PRESENT" if progress > 0 else "BASELINE",
                                        "source": "ANALYTIC_SCENE_GEOMETRY",
                                        "mask_path": artifact_info["moisture_mask"]["path"]},
                "depth": {"state": "METRIC_RENDERED",
                          "source": "RAY_PLANE_INTERSECTION",
                          "units": "millimetre",
                          "path": artifact_info["depth_mm"]["path"]},
                "biological_mould": {"state": "UNKNOWN", "source": "NOT_SIMULATED"},
                "water_leak": {"state": "UNKNOWN", "source": "NOT_SIMULATED"},
                "vibration": {"state": "UNKNOWN", "source": "NOT_SIMULATED"}
            },
            "provenance": {"source_type": "SYNTHETIC",
                           "generator": "pui89_ai_home_metric_wall_renderer",
                           "version": "0.1.0", "seed": seed,
                           "third_party_assets": []},
            "events": event_records if frame >= event_start else []
        })

    (output / "manifest.jsonl").write_text(
        "".join(json.dumps(row, sort_keys=True) + "\n" for row in records),
        encoding="utf-8")
    parameters = {
        "generator": "pui89_ai_home_metric_wall_renderer", "version": "0.1.0",
        "seed": seed, "frames": frames, "width_px": width, "height_px": height,
        "frame_rate": 2, "wall_plane": {"z_m": WALL_Z_M,
        "width_m": WALL_WIDTH_M, "height_m": WALL_HEIGHT_M},
        "limitations": [
            "single planar wall scene; no room-scale geometry or occlusion",
            "crack and moisture evolution are analytic toy events, not material physics",
            "depth is metric for the rendered plane, not real sensor ground truth",
            "no biological mould, leak, vibration, or building-safety inference",
            "synthetic benchmark only; not validated 4D reconstruction"
        ]
    }
    (output / "scene_parameters.json").write_text(
        json.dumps(parameters, indent=2) + "\n", encoding="utf-8")
    hashes = {}
    for path in sorted(p for p in output.rglob("*") if p.is_file()
                       and p.name != "sha256_manifest.json"):
        hashes[str(path.relative_to(output))] = _sha256(path)
    (output / "sha256_manifest.json").write_text(
        json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return {"output": str(output), "frames": frames,
            "artifacts": len(hashes), "manifest": str(output / "manifest.jsonl"),
            "sha256_manifest": str(output / "sha256_manifest.json")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("metric3d_output"))
    parser.add_argument("--frames", type=int, default=8)
    parser.add_argument("--width", type=int, default=WIDTH_DEFAULT)
    parser.add_argument("--height", type=int, default=HEIGHT_DEFAULT)
    parser.add_argument("--seed", type=int, default=89)
    args = parser.parse_args()
    print(json.dumps(generate(args.output, args.frames, args.width,
                              args.height, args.seed), indent=2))


if __name__ == "__main__":
    main()
