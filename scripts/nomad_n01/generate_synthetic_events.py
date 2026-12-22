#!/usr/bin/env python3
"""Deterministic, standard-library-only N01 kinematic signal synthesizer.

This is a software/data-pipeline fixture, NOT a validated rigid-body simulator.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
from pathlib import Path
from typing import Dict, List, Tuple

GENERATOR_VERSION = "0.1.0"
LABELS = ("IDLE", "LIFT", "TILT", "PULL_OR_ROLL", "SET_DOWN", "IMPACT", "UNKNOWN")
SAMPLE_FIELDS = (
    "episode_id", "timestamp_s", "accel_x_mps2", "accel_y_mps2",
    "accel_z_mps2", "gyro_x_rps", "gyro_y_rps", "gyro_z_rps",
    "contact_flag", "impact_impulse_proxy_ns", "event_label",
)
EVENT_FIELDS = ("episode_id", "event_label", "onset_s", "offset_s", "parameter")

def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def _event_schedule(rng: random.Random, duration: float) -> List[Tuple[str, float, float, float]]:
    names = ["LIFT", "TILT", "PULL_OR_ROLL", "SET_DOWN", "IMPACT"]
    rng.shuffle(names)
    cursor = 0.8
    schedule = []
    for name in names:
        length = rng.uniform(1.0, 2.0)
        onset, offset = cursor, min(cursor + length, duration - 0.3)
        parameter = rng.uniform(0.35, 1.0)
        schedule.append((name, onset, offset, parameter))
        cursor = offset + rng.uniform(0.25, 0.65)
    return sorted(schedule, key=lambda item: item[1])

def _active_event(t: float, schedule: List[Tuple[str, float, float, float]]) -> Tuple[str, float]:
    for name, onset, offset, parameter in schedule:
        if onset <= t < offset:
            return name, parameter
    return "IDLE", 0.0

def _signals(label: str, p: float, t: float, rng: random.Random,
             noise_std: float) -> Tuple[float, float, float, float, float, float, int, float]:
    # Gravity is represented on +Z. Event profiles are deliberately simple and analytic.
    ax = ay = 0.0
    az = 9.80665
    gx = gy = gz = 0.0
    contact = 0
    impulse_proxy = 0.0
    phase = (t * 2.0 * math.pi) % (2.0 * math.pi)
    if label == "LIFT":
        az += 1.8 * p * math.sin(phase)
        gy = 0.25 * p * math.sin(phase * 0.5)
    elif label == "TILT":
        gy = 0.7 * p
        ax = 1.1 * p
    elif label == "PULL_OR_ROLL":
        ax = 0.55 * p * math.sin(phase)
        gx = 0.12 * p * math.cos(phase)
        contact = 1
    elif label == "SET_DOWN":
        az += 2.5 * p * math.exp(-((phase - math.pi) ** 2) / 0.12)
        contact = 1
        impulse_proxy = 0.15 * p
    elif label == "IMPACT":
        pulse = math.exp(-((phase - math.pi) ** 2) / 0.035)
        az += 12.0 * p * pulse
        ax += 3.0 * p * pulse
        contact = 1 if pulse > 0.1 else 0
        impulse_proxy = 0.8 * p * pulse
    values = [ax, ay, az, gx, gy, gz]
    values = [v + rng.gauss(0.0, noise_std) for v in values]
    return (*values, contact, impulse_proxy)

def generate(output_dir: Path, episodes: int = 30, seed: int = 8901,
             sample_rate_hz: int = 50, noise_std: float = 0.015,
             dropout_probability: float = 0.0) -> Dict[str, object]:
    if episodes < 3:
        raise ValueError("episodes must be >= 3 to populate train/validation/test")
    if sample_rate_hz < 10:
        raise ValueError("sample_rate_hz must be >= 10")
    if noise_std < 0 or not 0 <= dropout_probability < 1:
        raise ValueError("noise_std must be >= 0 and dropout_probability in [0, 1)")
    output_dir.mkdir(parents=True, exist_ok=True)
    samples_dir = output_dir / "episodes"
    samples_dir.mkdir(exist_ok=True)
    rng = random.Random(seed)
    duration = 14.0
    episode_ids = [f"n01-{i:05d}" for i in range(episodes)]
    shuffled = episode_ids[:]
    rng.shuffle(shuffled)
    n_train = max(1, min(int(episodes * 0.7), episodes - 2))
    n_val = max(1, min(int(episodes * 0.15), episodes - n_train - 1))
    split_by_episode = {}
    for index, episode_id in enumerate(shuffled):
        split_by_episode[episode_id] = "train" if index < n_train else ("validation" if index < n_train + n_val else "test")
    file_records = []
    for episode_id in episode_ids:
        episode_rng = random.Random(f"{seed}:{episode_id}")
        schedule = _event_schedule(episode_rng, duration)
        csv_path = samples_dir / f"{episode_id}.csv"
        event_path = samples_dir / f"{episode_id}.events.csv"
        rows = 0
        with csv_path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=SAMPLE_FIELDS, lineterminator="\n")
            writer.writeheader()
            total_samples = int(duration * sample_rate_hz)
            for index in range(total_samples):
                t = index / sample_rate_hz
                label, parameter = _active_event(t, schedule)
                # Mark narrow gaps between scheduled events UNKNOWN rather than forcing a class.
                if label == "IDLE" and any(0 <= t - offset < 0.08 for _, _, offset, _ in schedule):
                    label = "UNKNOWN"
                signals = _signals(label, parameter, t, episode_rng, noise_std)
                ax, ay, az, gx, gy, gz, contact, impulse = signals
                if dropout_probability and episode_rng.random() < dropout_probability:
                    ax = ay = az = gx = gy = gz = float("nan")
                writer.writerow({
                    "episode_id": episode_id, "timestamp_s": f"{t:.4f}",
                    "accel_x_mps2": f"{ax:.6f}", "accel_y_mps2": f"{ay:.6f}",
                    "accel_z_mps2": f"{az:.6f}", "gyro_x_rps": f"{gx:.6f}",
                    "gyro_y_rps": f"{gy:.6f}", "gyro_z_rps": f"{gz:.6f}",
                    "contact_flag": contact, "impact_impulse_proxy_ns": f"{impulse:.6f}",
                    "event_label": label,
                })
                rows += 1
        with event_path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=EVENT_FIELDS, lineterminator="\n")
            writer.writeheader()
            for name, onset, offset, parameter in schedule:
                writer.writerow({"episode_id": episode_id, "event_label": name,
                                 "onset_s": f"{onset:.4f}", "offset_s": f"{offset:.4f}",
                                 "parameter": f"{parameter:.6f}"})
        for path, row_count in ((csv_path, rows), (event_path, len(schedule))):
            file_records.append({
                "path": str(path.relative_to(output_dir)),
                "sha256": sha256_file(path),
                "rows_excluding_header": row_count,
                "episode_id": episode_id,
                "split": split_by_episode[episode_id],
            })
    manifest = {
        "dataset_name": "PUI89-NOMAD-N01-KinematicSynthetic-v1",
        "generator_version": GENERATOR_VERSION,
        "seed": seed,
        "sample_rate_hz": sample_rate_hz,
        "episode_duration_s": duration,
        "episode_count": episodes,
        "labels": list(LABELS),
        "channels": list(SAMPLE_FIELDS),
        "split_by_episode": split_by_episode,
        "split_policy": "whole-episode; no episode crosses splits",
        "signal_status": "synthetic analytic kinematic fixture; not physical measurements",
        "ground_truth_source": "known scripted event schedule",
        "limitations": [
            "not a validated rigid-body/contact physics simulator",
            "impact_impulse_proxy_ns is a scripted proxy, not calibrated physical impulse",
            "no physical validation or damage inference",
        ],
        "files": file_records,
    }
    manifest_path = output_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return manifest

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--episodes", type=int, default=30)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--sample-rate-hz", type=int, default=50)
    parser.add_argument("--noise-std", type=float, default=0.015)
    parser.add_argument("--dropout-probability", type=float, default=0.0)
    args = parser.parse_args()
    manifest = generate(args.output_dir, args.episodes, args.seed, args.sample_rate_hz,
                        args.noise_std, args.dropout_probability)
    print(json.dumps({"manifest": str(args.output_dir / "manifest.json"),
                      "episodes": manifest["episode_count"],
                      "files": len(manifest["files"])}, indent=2))

if __name__ == "__main__":
    main()
