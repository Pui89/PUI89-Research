#!/usr/bin/env python3
"""Deterministic, dependency-free AI HOME synthetic 2D/temporal smoke-test generator.

Outputs PPM RGB frames, PGM ground-truth masks/depth, JSON manifests and SHA-256.
Optional MP4 encoding is delegated to a locally installed ffmpeg executable.
This is a toy 2D projection benchmark scaffold, NOT a physically accurate 3D/4D
renderer and NOT evidence of real building defects.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import shutil
import subprocess
from pathlib import Path
from typing import Iterable

WIDTH_DEFAULT = 256
HEIGHT_DEFAULT = 192


def _write_ppm(path: Path, width: int, height: int, pixels: bytearray) -> None:
    path.write_bytes(f"P6\n{width} {height}\n255\n".encode("ascii") + pixels)


def _write_pgm(path: Path, width: int, height: int, pixels: bytearray) -> None:
    path.write_bytes(f"P5\n{width} {height}\n255\n".encode("ascii") + pixels)


def _line_mask(mask: bytearray, width: int, height: int,
               x0: float, y0: float, x1: float, y1: float,
               thickness: int = 2) -> None:
    steps = max(1, int(max(abs(x1 - x0), abs(y1 - y0)) * 2))
    radius = max(0, thickness // 2)
    for i in range(steps + 1):
        t = i / steps
        x = round(x0 + (x1 - x0) * t)
        y = round(y0 + (y1 - y0) * t)
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                xx, yy = x + dx, y + dy
                if 0 <= xx < width and 0 <= yy < height:
                    mask[yy * width + xx] = 255


def _circle_mask(mask: bytearray, width: int, height: int,
                 cx: float, cy: float, radius: float) -> None:
    r2 = radius * radius
    x_min, x_max = max(0, int(cx - radius)), min(width - 1, int(cx + radius))
    y_min, y_max = max(0, int(cy - radius)), min(height - 1, int(cy + radius))
    for y in range(y_min, y_max + 1):
        for x in range(x_min, x_max + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r2:
                mask[y * width + x] = 255


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def generate(output: Path, frames: int = 12, width: int = WIDTH_DEFAULT,
             height: int = HEIGHT_DEFAULT, seed: int = 89,
             make_video: bool = False) -> dict:
    if frames < 2:
        raise ValueError("frames must be >= 2")
    if width < 32 or height < 32:
        raise ValueError("width and height must both be >= 32")

    output.mkdir(parents=True, exist_ok=True)
    frame_dir = output / "frames"
    gt_dir = output / "ground_truth"
    frame_dir.mkdir(exist_ok=True)
    gt_dir.mkdir(exist_ok=True)

    # Fixed seed is recorded for reproducibility. This baseline deliberately
    # uses no random sampling so identical arguments produce identical bytes.
    crack_x = width * 0.48
    crack_y0 = height * 0.22
    crack_y1 = height * 0.78
    event_start = max(1, frames // 4)
    artifact_records = []
    event_records = []

    for frame_index in range(frames):
        t = frame_index / (frames - 1)
        rgb = bytearray([220, 216, 204] * (width * height))
        crack = bytearray(width * height)
        moisture = bytearray(width * height)
        mould_appearance = bytearray(width * height)
        depth = bytearray([128] * (width * height))

        # A deterministic crack grows in width and length after event_start.
        progress = max(0.0, (frame_index - event_start) / max(1, frames - 1 - event_start))
        crack_width = 1 + int(progress * 3)
        _line_mask(crack, width, height, crack_x, crack_y0,
                   crack_x + width * 0.10 * progress, crack_y1, crack_width)

        # A separate moisture region expands over time; it is not a mould label.
        wet_radius = max(0.0, progress * min(width, height) * 0.13)
        if wet_radius > 0:
            _circle_mask(moisture, width, height, width * 0.76, height * 0.67, wet_radius)

        # Mould-like visual texture is a distinct synthetic appearance target only.
        if frame_index >= event_start:
            _circle_mask(mould_appearance, width, height,
                         width * 0.23, height * 0.30, min(width, height) * 0.055)

        for idx in range(width * height):
            p = idx * 3
            if crack[idx]:
                rgb[p:p + 3] = bytes((45, 42, 40))
            elif moisture[idx]:
                rgb[p:p + 3] = bytes((95, 133, 157))
            elif mould_appearance[idx]:
                rgb[p:p + 3] = bytes((105, 119, 83))

        stem = f"frame_{frame_index:05d}"
        files = {
            "rgb": frame_dir / f"{stem}.ppm",
            "crack_mask": gt_dir / f"{stem}_crack.pgm",
            "moisture_mask": gt_dir / f"{stem}_moisture.pgm",
            "mould_appearance_mask": gt_dir / f"{stem}_mould_appearance.pgm",
            "depth": gt_dir / f"{stem}_depth.pgm",
        }
        _write_ppm(files["rgb"], width, height, rgb)
        _write_pgm(files["crack_mask"], width, height, crack)
        _write_pgm(files["moisture_mask"], width, height, moisture)
        _write_pgm(files["mould_appearance_mask"], width, height, mould_appearance)
        _write_pgm(files["depth"], width, height, depth)

        frame_artifacts = {}
        for key, path in files.items():
            frame_artifacts[key] = {
                "path": str(path.relative_to(output)),
                "sha256": _sha256(path),
                "format": path.suffix[1:].upper(),
                "width": width,
                "height": height,
                "units": "normalised_8bit" if key == "depth" else "pixel_mask_or_rgb",
            }
        artifact_records.append({
            "schema_version": "1.0.0",
            "sample_id": f"synthetic-wall-{frame_index:05d}",
            "sequence_id": "synthetic-wall-sequence-0001",
            "scene_id": "synthetic-wall-scene-0001",
            "frame_index": frame_index,
            "timestamp_s": round(frame_index / 2.0, 6),
            "simulation_step": frame_index,
            "coordinate_frame": {
                "world_frame_id": "toy_2d_wall_projection",
                "units": "pixel",
                "handedness": "right",
                "axis_convention": "x-right,y-down; not a metric 3D coordinate frame"
            },
            "camera": {
                "intrinsics": {"fx": width, "fy": height, "cx": width / 2,
                               "cy": height / 2, "width": width, "height": height},
                "camera_to_world": [[1, 0, 0, 0], [0, 1, 0, 0],
                                    [0, 0, 1, 0], [0, 0, 0, 1]]
            },
            "generator": {
                "name": "pui89_ai_home_toy_synthetic_generator",
                "version": "0.1.0",
                "seed": seed,
                "parameter_manifest": "scene_parameters.json",
                "renderer": "stdlib_rasterizer_2d",
                "simulator": "deterministic_event_schedule"
            },
            "artifacts": frame_artifacts,
            "ground_truth": {
                "visibility_state": "VISIBLE",
                "crack_geometry": {
                    "state": "PRESENT" if any(crack) else "ABSENT",
                    "source": "GEOMETRY",
                    "mask_path": frame_artifacts["crack_mask"]["path"],
                    "parameters": {"width_px": crack_width, "progress": progress}
                },
                "mould_appearance": {
                    "state": "PRESENT" if any(mould_appearance) else "ABSENT",
                    "source": "GEOMETRY",
                    "mask_path": frame_artifacts["mould_appearance_mask"]["path"],
                    "parameters": {"synthetic_appearance_only": True}
                },
                "moisture_condensation": {
                    "state": "PRESENT" if any(moisture) else "ABSENT",
                    "source": "GEOMETRY",
                    "mask_path": frame_artifacts["moisture_mask"]["path"]
                },
                "water_leak": {"state": "UNKNOWN", "source": "SIMULATOR_STATE"},
                "vibration": {"state": "UNKNOWN", "source": "SENSOR_SIMULATOR"},
                "events": []
            },
            "provenance": {
                "source_type": "SYNTHETIC",
                "asset_rights_review": "PASS",
                "sha256_manifest": "sha256_manifest.json",
                "third_party_assets": []
            },
            "split": "TRAIN"
        })

    event_records.append({
        "event_id": "event-crack-growth-0001",
        "event_type": "CRACK_CHANGE",
        "start_s": event_start / 2.0,
        "end_s": (frames - 1) / 2.0,
        "affected_surface_ids": ["wall-surface-0001"],
        "magnitude": None,
        "magnitude_units": None,
        "confounders": [],
        "ground_truth_source": "GEOMETRY"
    })
    event_records.append({
        "event_id": "event-moisture-growth-0001",
        "event_type": "MOISTURE_CHANGE",
        "start_s": event_start / 2.0,
        "end_s": (frames - 1) / 2.0,
        "affected_surface_ids": ["wall-surface-0001"],
        "magnitude": None,
        "magnitude_units": None,
        "confounders": [],
        "ground_truth_source": "GEOMETRY"
    })

    # Attach event references to frames at/after event onset.
    for record in artifact_records:
        if record["frame_index"] >= event_start:
            record["ground_truth"]["events"] = event_records

    params = {
        "generator": "pui89_ai_home_toy_synthetic_generator",
        "version": "0.1.0",
        "seed": seed,
        "frames": frames,
        "width": width,
        "height": height,
        "frame_rate": 2,
        "event_start_frame": event_start,
        "limitations": [
            "2D illustrative projection only; not metric 3D reconstruction",
            "not a physically validated crack, moisture or mould simulator",
            "mould target is visual appearance only, not biological mould",
            "depth is a constant placeholder and must not be used as measured depth",
            "no real-world safety or structural-integrity claim"
        ]
    }
    (output / "scene_parameters.json").write_text(
        json.dumps(params, indent=2) + "\n", encoding="utf-8")
    manifest_path = output / "manifest.jsonl"
    manifest_path.write_text(
        "".join(json.dumps(row, sort_keys=True) + "\n" for row in artifact_records),
        encoding="utf-8")

    # A compact MP4 can be created if ffmpeg is already installed. PPM input is
    # converted through a temporary PNG-free image sequence; ffmpeg supports PPM.
    video_status = "NOT_REQUESTED"
    if make_video:
        ffmpeg = shutil.which("ffmpeg")
        if ffmpeg is None:
            video_status = "SKIPPED_FFMPEG_NOT_INSTALLED"
        else:
            pattern = str(frame_dir / "frame_%05d.ppm")
            video_path = output / "synthetic_sequence.mp4"
            subprocess.run(
                [ffmpeg, "-y", "-framerate", "2", "-i", pattern,
                 "-pix_fmt", "yuv420p", str(video_path)],
                check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            video_status = "CREATED"

    hashes = {}
    for path in sorted(p for p in output.rglob("*") if p.is_file()
                       and p.name != "sha256_manifest.json"):
        hashes[str(path.relative_to(output))] = _sha256(path)
    (output / "sha256_manifest.json").write_text(
        json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    return {
        "output": str(output),
        "frames": frames,
        "artifacts": len(hashes),
        "video_status": video_status,
        "manifest": str(manifest_path),
        "sha256_manifest": str(output / "sha256_manifest.json")
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("synthetic_output"))
    parser.add_argument("--frames", type=int, default=12)
    parser.add_argument("--width", type=int, default=WIDTH_DEFAULT)
    parser.add_argument("--height", type=int, default=HEIGHT_DEFAULT)
    parser.add_argument("--seed", type=int, default=89)
    parser.add_argument("--make-video", action="store_true",
                        help="Create MP4 only if ffmpeg is already installed.")
    args = parser.parse_args()
    result = generate(args.output, args.frames, args.width, args.height,
                      args.seed, args.make_video)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
