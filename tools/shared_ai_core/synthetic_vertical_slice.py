#!/usr/bin/env python3
"""Deterministic, zero-dependency synthetic data vertical slice for PUI89.

Generates a reproducible sequence of PPM RGB frames, PGM depth maps, 3D scene
geometry, LiDAR-like point samples, IMU signals and geometry-derived labels.
No external assets, model predictions, human annotations or pseudo-labels are used.

This is a research simulator, not a physically calibrated sensor simulator.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import sys
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath

GENERATOR_VERSION = "0.1.0"
GT_METHOD = "deterministic_scene_geometry_projection"
FORBIDDEN_LABEL_KEYS = {"annotator", "annotator_id", "human_label", "model_prediction"}
IMAGE_WIDTH = 96
IMAGE_HEIGHT = 64


def _json_bytes(value: object) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n").encode("utf-8")


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def _write(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)


def _ppm(width: int, height: int, pixels: list[tuple[int, int, int]]) -> bytes:
    lines = [f"P3\n{width} {height}\n255"]
    lines.extend(" ".join(map(str, pixel)) for pixel in pixels)
    return ("\n".join(lines) + "\n").encode("ascii")


def _pgm(width: int, height: int, depths: list[int]) -> bytes:
    lines = [f"P2\n{width} {height}\n10000"]
    lines.extend(" ".join(map(str, depths[y * width:(y + 1) * width])) for y in range(height))
    return ("\n".join(lines) + "\n").encode("ascii")


def _project_box(cx: float, cy: float, width_m: float, height_m: float,
                 image_width: int, image_height: int) -> list[int]:
    # Orthographic pinhole-free projection used by this toy simulator.
    scale = 20.0  # pixels per metre
    px = image_width / 2 + cx * scale
    py = image_height / 2 - cy * scale
    half_w, half_h = width_m * scale / 2, height_m * scale / 2
    x1 = max(0, min(image_width, int(math.floor(px - half_w))))
    y1 = max(0, min(image_height, int(math.floor(py - half_h))))
    x2 = max(0, min(image_width, int(math.ceil(px + half_w))))
    y2 = max(0, min(image_height, int(math.ceil(py + half_h))))
    return [x1, y1, x2, y2]


def generate(output_dir: Path, frames: int = 5, seed: int = 89,
             width: int = IMAGE_WIDTH, height: int = IMAGE_HEIGHT) -> dict:
    if frames < 1 or frames > 1000:
        raise ValueError("frames must be between 1 and 1000")
    if width < 32 or height < 32 or width > 1024 or height > 1024:
        raise ValueError("width and height must be between 32 and 1024")
    root = output_dir.resolve()
    if root.exists() and any(root.iterdir()):
        raise FileExistsError(f"output directory is not empty: {root}")
    root.mkdir(parents=True, exist_ok=True)
    rng = random.Random(seed)
    records: list[dict] = []
    label_records: list[dict] = []
    imu_records: list[dict] = []

    for index in range(frames):
        timestamp = round(index * 0.1, 6)
        # Deterministic scene state with seeded, bounded variation.
        cx = round(-0.45 + index * 0.12 + rng.uniform(-0.015, 0.015), 6)
        cy = round(rng.uniform(-0.06, 0.06), 6)
        z = round(2.0 + index * 0.025, 6)
        object_width = round(0.35 + rng.uniform(-0.015, 0.015), 6)
        object_height = round(0.50 + rng.uniform(-0.02, 0.02), 6)
        bbox = _project_box(cx, cy, object_width, object_height, width, height)
        object_state = {
            "object_id": f"obstacle-{index:04d}",
            "class_name": "synthetic_obstacle",
            "shape": "cuboid",
            "center_m": [cx, cy, z],
            "dimensions_m": [object_width, object_height, 0.30],
            "bbox_xyxy_px": bbox,
            "geometry_source": "procedural_generator",
        }
        scene = {
            "schema_version": 1,
            "frame_index": index,
            "timestamp_s": timestamp,
            "coordinate_frame": "synthetic_camera_frame",
            "units": "metres",
            "camera_projection": {"type": "orthographic", "pixels_per_metre": 20.0},
            "image_size_px": [width, height],
            "objects": [object_state],
            "simulator_state": {"platform_position_m": [round(index * 0.01, 6), 0.0, 0.0],
                                "platform_velocity_mps": [0.1, 0.0, 0.0]},
        }
        scene_path = Path("scenes") / f"scene_{index:04d}.json"
        _write(root / scene_path, _json_bytes(scene))

        pixels = [(24, 28, 32)] * (width * height)
        depths = [0] * (width * height)
        x1, y1, x2, y2 = bbox
        depth_mm = int(round(z * 1000))
        for yy in range(y1, y2):
            for xx in range(x1, x2):
                pixels[yy * width + xx] = (40, 180, 220)
                depths[yy * width + xx] = depth_mm
        rgb_path = Path("rgb") / f"frame_{index:04d}.ppm"
        depth_path = Path("depth") / f"depth_{index:04d}.pgm"
        _write(root / rgb_path, _ppm(width, height, pixels))
        _write(root / depth_path, _pgm(width, height, depths))

        lidar_path = Path("lidar") / f"points_{index:04d}.csv"
        lidar_rows = [
            ["x_m", "y_m", "z_m", "source_object_id"],
            [cx, cy, z, object_state["object_id"]],
            [cx - object_width / 2, cy - object_height / 2, z - 0.15, object_state["object_id"]],
            [cx + object_width / 2, cy + object_height / 2, z + 0.15, object_state["object_id"]],
        ]
        import io
        buffer = io.StringIO(newline="")
        csv.writer(buffer, lineterminator="\n").writerows(lidar_rows)
        _write(root / lidar_path, buffer.getvalue().encode("utf-8"))

        label = {
            "frame_index": index,
            "timestamp_s": timestamp,
            "object_id": object_state["object_id"],
            "class_name": object_state["class_name"],
            "bbox_xyxy_px": bbox,
            "center_m": object_state["center_m"],
            "ground_truth_source": "scene_geometry",
            "generation_method": GT_METHOD,
            "human_annotation": False,
            "pseudo_label": False,
            "status": "KNOWN",
        }
        label_records.append(label)
        imu_records.append({
            "frame_index": index, "timestamp_s": timestamp,
            "coordinate_frame": "synthetic_imu_frame", "units": {"acceleration": "m/s^2", "angular_velocity": "rad/s"},
            "acceleration_mps2": [0.0, 0.0, 9.81],
            "angular_velocity_rps": [0.0, 0.0, 0.0],
            "signal_source": "simulator_state",
        })
        records.extend([
            {"path": str(scene_path), "modality": "scene_geometry"},
            {"path": str(rgb_path), "modality": "rgb_frame"},
            {"path": str(depth_path), "modality": "depth_map"},
            {"path": str(lidar_path), "modality": "lidar_points"},
        ])

    labels_path = Path("labels") / "ground_truth.jsonl"
    imu_path = Path("imu") / "signals.jsonl"
    _write(root / labels_path, b"".join(_json_bytes(row) for row in label_records))
    _write(root / imu_path, b"".join(_json_bytes(row) for row in imu_records))
    records.extend([{"path": str(labels_path), "modality": "deterministic_ground_truth"},
                    {"path": str(imu_path), "modality": "imu_signals"}])

    for record in records:
        record["sha256"] = _sha256(root / record["path"])
        record["size_bytes"] = (root / record["path"]).stat().st_size

    manifest = {
        "schema_version": 1,
        "dataset_id": f"PUI89-SYNTH-{seed}-{frames}-{width}x{height}",
        "status": "SYNTHETIC_GENERATED_NOT_PHYSICALLY_VALIDATED",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "generator": {"name": "pui89_synthetic_vertical_slice", "version": GENERATOR_VERSION,
                      "seed": seed, "external_assets": False},
        "data_class": "SYNTHETIC",
        "modalities": ["rgb_frame_sequence", "depth_map", "scene_geometry", "lidar_points", "imu_signals"],
        "ground_truth": {"method": GT_METHOD, "source": "procedural_scene_geometry",
                         "human_annotation": False, "pseudo_labels": False},
        "limitations": ["toy orthographic scene; not photorealistic",
                        "LiDAR points are deterministic geometry samples, not a calibrated sensor simulation",
                        "IMU values are idealized simulator signals, not measured hardware data",
                        "frame sequence is not encoded as an MP4 video",
                        "no sim-to-real or physical validity is claimed"],
        "files": records,
    }
    _write(root / "manifest.json", _json_bytes(manifest))
    return {"status": "GENERATED", "dataset_id": manifest["dataset_id"],
            "frame_count": frames, "file_count": len(records), "output_dir": str(root),
            "manifest": str(root / "manifest.json"), "training_authorized": False}


def validate(dataset_dir: Path) -> dict:
    root = dataset_dir.resolve()
    manifest_path = root / "manifest.json"
    errors: list[str] = []
    if not manifest_path.is_file():
        return {"status": "BLOCKED", "errors": ["manifest_missing"], "training_authorized": False}
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return {"status": "BLOCKED", "errors": [f"manifest_invalid:{exc}"], "training_authorized": False}

    if manifest.get("data_class") != "SYNTHETIC":
        errors.append("data_class_must_be_SYNTHETIC")
    gt = manifest.get("ground_truth", {})
    if gt.get("method") != GT_METHOD or gt.get("human_annotation") is not False or gt.get("pseudo_labels") is not False:
        errors.append("ground_truth_policy_mismatch")
    if manifest.get("generator", {}).get("external_assets") is not False:
        errors.append("external_assets_not_explicitly_false")

    file_rows = manifest.get("files")
    if not isinstance(file_rows, list) or not file_rows:
        errors.append("manifest_files_missing")
        file_rows = []
    verified: set[str] = set()
    for row in file_rows:
        rel = row.get("path", "") if isinstance(row, dict) else ""
        posix = PurePosixPath(rel)
        if not rel or posix.is_absolute() or ".." in posix.parts or "\\" in rel:
            errors.append(f"unsafe_manifest_path:{rel}")
            continue
        target = root.joinpath(*posix.parts)
        try:
            resolved = target.resolve(strict=True)
            if root not in resolved.parents or target.is_symlink() or not resolved.is_file():
                errors.append(f"unsafe_or_missing_file:{rel}")
                continue
            digest = _sha256(resolved)
            if digest != row.get("sha256"):
                errors.append(f"sha256_mismatch:{rel}")
                continue
            if resolved.stat().st_size != row.get("size_bytes"):
                errors.append(f"size_mismatch:{rel}")
                continue
            verified.add(rel)
        except OSError:
            errors.append(f"file_missing:{rel}")

    labels_path = root / "labels" / "ground_truth.jsonl"
    label_rows = []
    if labels_path.is_file():
        try:
            label_rows = [json.loads(line) for line in labels_path.read_text(encoding="utf-8").splitlines() if line.strip()]
        except (OSError, json.JSONDecodeError):
            errors.append("ground_truth_jsonl_invalid")
    else:
        errors.append("ground_truth_missing")

    scene_rows = []
    scene_paths = sorted((root / "scenes").glob("scene_*.json")) if (root / "scenes").is_dir() else []
    for path in scene_paths:
        try:
            scene_rows.append(json.loads(path.read_text(encoding="utf-8")))
        except (OSError, json.JSONDecodeError):
            errors.append(f"scene_invalid:{path.name}")
    if len(label_rows) != len(scene_rows) or not scene_rows:
        errors.append("scene_label_count_mismatch_or_empty")
    previous_timestamp = -math.inf
    for index, (label, scene) in enumerate(zip(label_rows, scene_rows)):
        if label.get("frame_index") != index or scene.get("frame_index") != index:
            errors.append(f"frame_index_mismatch:{index}")
        ts = label.get("timestamp_s")
        if not isinstance(ts, (int, float)) or ts <= previous_timestamp or ts != scene.get("timestamp_s"):
            errors.append(f"timestamp_invalid:{index}")
        else:
            previous_timestamp = ts
        objects = scene.get("objects", [])
        if len(objects) != 1:
            errors.append(f"scene_object_count_invalid:{index}")
            continue
        obj = objects[0]
        expected = {"object_id": obj.get("object_id"), "class_name": obj.get("class_name"),
                    "bbox_xyxy_px": obj.get("bbox_xyxy_px"), "center_m": obj.get("center_m"),
                    "ground_truth_source": "scene_geometry", "generation_method": GT_METHOD,
                    "human_annotation": False, "pseudo_label": False, "status": "KNOWN"}
        for key, value in expected.items():
            if label.get(key) != value:
                errors.append(f"ground_truth_geometry_mismatch:{index}:{key}")
        if any(key in label for key in FORBIDDEN_LABEL_KEYS):
            errors.append(f"forbidden_label_provenance:{index}")

    required_modalities = {"scene_geometry", "rgb_frame", "depth_map", "lidar_points",
                           "deterministic_ground_truth", "imu_signals"}
    present = {row.get("modality") for row in file_rows if isinstance(row, dict)}
    if not required_modalities.issubset(present):
        errors.append("required_modality_missing")
    return {"status": "PASS" if not errors else "BLOCKED",
            "errors": sorted(set(errors)), "verified_file_count": len(verified),
            "declared_file_count": len(file_rows), "frame_count": len(scene_rows),
            "ground_truth_count": len(label_rows), "training_authorized": False,
            "notice": "PASS verifies internal structure, deterministic geometry-label consistency and hashes against the manifest only. It is not legal approval, physical sensor validation, model validation or training authorization."}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    gen = sub.add_parser("generate")
    gen.add_argument("--out", type=Path, required=True)
    gen.add_argument("--frames", type=int, default=5)
    gen.add_argument("--seed", type=int, default=89)
    gen.add_argument("--width", type=int, default=IMAGE_WIDTH)
    gen.add_argument("--height", type=int, default=IMAGE_HEIGHT)
    check = sub.add_parser("validate")
    check.add_argument("--dataset", type=Path, required=True)
    args = parser.parse_args()
    try:
        report = generate(args.out, args.frames, args.seed, args.width, args.height) if args.command == "generate" else validate(args.dataset)
    except (OSError, ValueError, FileExistsError) as exc:
        print(json.dumps({"status": "BLOCKED", "error": str(exc)}, indent=2), file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report.get("status") in {"GENERATED", "PASS"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
