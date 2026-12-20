#!/usr/bin/env python3
"""Deterministic toy generator for camera-free human RF-sensing research.

IMPORTANT: This is a schema/pipeline prototype with analytic signal proxies.
It is NOT an electromagnetic solver, ray tracer, realistic CSI simulator,
radar firmware, or evidence of achievable physical accuracy.
Ground truth comes only from declared procedural geometry and simulator state.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
import random
from pathlib import Path

SCHEMA = "pui89.camera_free_human.synthetic.v0.1"
VERSION = "0.1.0"


def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def _split(subject_id: str, scene_id: str) -> str:
    # Subject-disjoint primary split: no synthetic subject appears in multiple splits.
    # scene_id is retained in the signature for schema compatibility and future
    # separate scene-held-out robustness protocols.
    n = int(hashlib.sha256(subject_id.encode()).hexdigest()[:8], 16) % 100
    return "train" if n < 70 else ("validation" if n < 85 else "test")


def _complex_pair(amplitude: float, phase: float) -> list[float]:
    return [round(amplitude * math.cos(phase), 7), round(amplitude * math.sin(phase), 7)]


def generate_record(seed: int, subject_index: int, scene_index: int, frame_index: int) -> dict:
    rng = random.Random(f"{seed}:{subject_index}:{scene_index}:{frame_index}")
    subject_id = f"synthetic-subject-{subject_index:05d}"
    scene_id = f"synthetic-scene-{scene_index:05d}"
    # Declared latent geometry, not inferred from any image or person.
    height = rng.uniform(1.45, 2.02)
    shoulder_width = height * rng.uniform(0.205, 0.285)
    torso_depth = height * rng.uniform(0.115, 0.175)
    hip_width = height * rng.uniform(0.16, 0.245)
    limb_scale = rng.uniform(0.94, 1.06)
    density = rng.uniform(930.0, 1080.0)  # explicit toy density assumption
    body_volume = height * shoulder_width * torso_depth * 0.34 + height * hip_width * torso_depth * 0.18
    body_mass = body_volume * density
    x = rng.uniform(-2.0, 2.0)
    y = rng.uniform(1.0, 5.0)
    z = 0.0
    heading = rng.uniform(-math.pi, math.pi)
    speed = rng.uniform(0.0, 1.8)
    vx, vy = speed * math.cos(heading), speed * math.sin(heading)
    orientation = rng.uniform(-math.pi, math.pi)
    occlusion = rng.uniform(0.0, 0.75)
    multipath = rng.uniform(0.0, 1.0)
    dropout = rng.choice([False, False, False, True])

    # Wi-Fi CSI toy proxy: multipath-weighted subcarrier complex responses.
    csi = []
    for k in range(32):
        amp = max(0.01, (1.0 - 0.55 * occlusion) * (1.0 - 0.25 * multipath)
                  + rng.gauss(0, 0.035))
        phase = 2.0 * math.pi * ((2.0 * y / 0.125) + k * 0.013) + orientation + rng.gauss(0, 0.08)
        csi.append(_complex_pair(amp, phase))
    if dropout:
        csi = []

    # mmWave point proxy: sparse points on a body-sized ellipsoid, with radial velocity.
    points = []
    for _ in range(48):
        u = rng.uniform(-1.0, 1.0)
        phi = rng.uniform(0.0, 2.0 * math.pi)
        radial = math.sqrt(max(0.0, 1.0 - u * u))
        px = x + (shoulder_width / 2.0) * radial * math.cos(phi)
        py = y + (torso_depth / 2.0) * radial * math.sin(phi)
        pz = max(0.0, height * (u + 1.0) / 2.0)
        radial_velocity = vx * math.cos(phi) + vy * math.sin(phi)
        if rng.random() >= occlusion:
            points.append([round(px + rng.gauss(0, .012), 5),
                           round(py + rng.gauss(0, .012), 5),
                           round(pz + rng.gauss(0, .012), 5),
                           round(radial_velocity + rng.gauss(0, .035), 5),
                           round(max(0.0, 1.0 - occlusion + rng.gauss(0, .04)), 5)])
    if dropout:
        points = []

    # UWB toy range proxy: distances from three known anchors to torso centre.
    anchors = [[-3.0, 0.0, 1.2], [3.0, 0.0, 1.2], [0.0, 7.0, 1.2]]
    ranges = []
    for ax, ay, az in anchors:
        d = math.sqrt((x-ax)**2 + (y-ay)**2 + (height*.52-az)**2)
        ranges.append(round(d + rng.gauss(0, .025 + .04*multipath), 5))
    if dropout:
        ranges = []

    return {
        "schema": SCHEMA,
        "generator_version": VERSION,
        "seed": seed,
        "subject_group": subject_id,
        "scene_group": scene_id,
        "sequence_id": f"{scene_id}-frame-{frame_index:05d}",
        "frame_index": frame_index,
        "split": _split(subject_id, scene_id),
        "timestamp_s": round(frame_index / 10.0, 4),
        "coordinate_frame": "world_xyz_metres",
        "units": {"position": "m", "velocity": "m/s", "height": "m", "mass": "kg"},
        "sensors": {
            "wifi_csi": {"subcarrier_iq": csi, "subcarrier_count": len(csi), "dropped": dropout},
            "mmwave_proxy": {"points_xyz_v_intensity": points, "point_count": len(points), "dropped": dropout},
            "uwb_proxy": {"anchor_ranges_m": ranges, "anchor_count": len(ranges), "dropped": dropout}
        },
        "ground_truth": {
            "source": "procedural_geometry_and_declared_simulator_state",
            "identity": "anonymous_synthetic_subject_only",
            "position_xyz_m": [round(x, 5), round(y, 5), z],
            "velocity_xyz_m_s": [round(vx, 5), round(vy, 5), 0.0],
            "height_m": round(height, 5),
            "body_shape": {
                "shoulder_width_m": round(shoulder_width, 5),
                "torso_depth_m": round(torso_depth, 5),
                "hip_width_m": round(hip_width, 5),
                "limb_scale": round(limb_scale, 5)
            },
            "mass_kg": round(body_mass, 4),
            "mass_assumption": "synthetic_volume_times_declared_uniform_density; not a validated human mass model",
            "heading_rad": round(heading, 5),
            "orientation_rad": round(orientation, 5),
            "occlusion_fraction": round(occlusion, 5),
            "multipath_index": round(multipath, 5)
        },
        "privacy": {
            "image_or_video_present": False,
            "biometric_or_identity_label_present": False,
            "sex_or_gender_target_present": False,
            "cross_session_identity": False
        },
        "limitations": [
            "analytic toy signal proxies only",
            "not a validated CSI/mmWave/UWB physical simulator",
            "mass label is a declared synthetic assumption",
            "no physical accuracy claim"
        ]
    }


def generate_dataset(output: Path, subjects: int, scenes: int, frames: int, seed: int) -> dict:
    if min(subjects, scenes, frames) < 1:
        raise ValueError("subjects, scenes and frames must each be >= 1")
    output.mkdir(parents=True, exist_ok=True)
    data_path = output / "camera_free_human_synthetic.jsonl"
    count = 0
    with data_path.open("w", encoding="utf-8", newline="\n") as f:
        for scene in range(scenes):
            for subject in range(subjects):
                for frame in range(frames):
                    rec = generate_record(seed, subject, scene, frame)
                    f.write(json.dumps(rec, sort_keys=True, separators=(",", ":")) + "\n")
                    count += 1
    manifest = {
        "schema": SCHEMA,
        "generator_version": VERSION,
        "seed": seed,
        "records": count,
        "subjects": subjects,
        "scenes": scenes,
        "frames_per_subject_scene": frames,
        "data_file": data_path.name,
        "sha256": _sha256(data_path),
        "split_policy": "stable subject_group+scene_group hash; grouped split",
        "status": "SYNTHETIC_ONLY_NOT_PHYSICAL_DATA",
        "ground_truth_policy": "procedural geometry and declared simulator state only"
    }
    manifest_path = output / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest


def audit_dataset(data_path: Path) -> dict:
    counts = {"train": 0, "validation": 0, "test": 0}
    groups: dict[tuple[str, str], str] = {}
    subject_splits: dict[str, str] = {}
    total = 0
    with data_path.open("r", encoding="utf-8") as f:
        for line_no, line in enumerate(f, 1):
            rec = json.loads(line)
            if rec.get("schema") != SCHEMA:
                raise ValueError(f"line {line_no}: unexpected schema")
            split = rec["split"]
            if split not in counts:
                raise ValueError(f"line {line_no}: invalid split")
            key = (rec["subject_group"], rec["scene_group"])
            previous = groups.setdefault(key, split)
            if previous != split:
                raise ValueError(f"line {line_no}: group leakage across splits")
            subject_previous = subject_splits.setdefault(rec["subject_group"], split)
            if subject_previous != split:
                raise ValueError(f"line {line_no}: subject leakage across splits")
            if rec["privacy"]["image_or_video_present"]:
                raise ValueError(f"line {line_no}: image/video prohibited")
            if rec["privacy"]["sex_or_gender_target_present"]:
                raise ValueError(f"line {line_no}: sex/gender target prohibited")
            if rec["ground_truth"]["source"] != "procedural_geometry_and_declared_simulator_state":
                raise ValueError(f"line {line_no}: invalid ground-truth provenance")
            counts[split] += 1
            total += 1
    return {"records": total, "split_counts": counts, "groups": len(groups),
            "subjects": len(subject_splits), "subject_disjoint": True,
            "image_free": True, "ground_truth_provenance_valid": True}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    gen = sub.add_parser("generate")
    gen.add_argument("--output", type=Path, default=Path("artifacts/camera_free_human"))
    gen.add_argument("--subjects", type=int, default=12)
    gen.add_argument("--scenes", type=int, default=10)
    gen.add_argument("--frames", type=int, default=20)
    gen.add_argument("--seed", type=int, default=8901)
    audit = sub.add_parser("audit")
    audit.add_argument("data", type=Path)
    args = parser.parse_args()
    if args.command == "generate":
        print(json.dumps(generate_dataset(args.output, args.subjects, args.scenes, args.frames, args.seed), indent=2))
    else:
        print(json.dumps(audit_dataset(args.data), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
