"""Compare fixed and motion/evidence-adaptive sampling on temporal toy episodes.

The policy only reads sampled observable fields. Ground-truth columns are used
only after sampling to score episode-level event detection.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path


def detect_event(row):
    if row["channel_missing"]:
        return False
    a = abs(float(row["channel_a_delta"]))
    b = abs(float(row["channel_b_delta"]))
    return a > 0.45 and b > 0.25


def fixed_indices(length: int, max_samples: int):
    if length < 1 or max_samples < 1:
        raise ValueError("length and max_samples must be positive")
    if max_samples >= length:
        return list(range(length))
    # Evenly spaced, deterministic schedule with exact requested sample count.
    return sorted({round(i * (length - 1) / (max_samples - 1)) for i in range(max_samples)}) if max_samples > 1 else [0]


def adaptive_indices(rows, max_samples: int):
    """Online schedule: shorten interval only after observed motion/evidence cues."""
    if not rows or max_samples < 1:
        raise ValueError("rows and max_samples must be non-empty/positive")
    selected = []
    index = 0
    while index < len(rows) and len(selected) < max_samples:
        selected.append(index)
        row = rows[index]
        motion = float(row["motion_rms"])
        disagreement = abs(float(row["channel_a_delta"]) - float(row["channel_b_delta"]))
        magnitude = max(abs(float(row["channel_a_delta"])), abs(float(row["channel_b_delta"])))
        interval = 1 if (motion >= 0.6 or disagreement >= 0.45 or magnitude >= 0.45) else 4
        index += interval
    return selected


def score_episode(rows, sampled_indices):
    sampled = [rows[i] for i in sampled_indices]
    detections = [r for r in sampled if detect_event(r)]
    event_onset = rows[0]["gt_event_onset_step"]
    event_offset = rows[0]["gt_event_offset_step"]
    event_present = event_onset is not None
    valid_event_detections = [
        r for r in detections
        if event_present and int(event_onset) <= int(r["step"]) < int(event_offset)
    ]
    true_positive = bool(valid_event_detections)
    first_detection = min((int(r["step"]) for r in valid_event_detections), default=None)
    false_positive = bool(not event_present and detections)
    pre_event_false_alarm = bool(event_present and any(int(r["step"]) < int(event_onset) for r in detections))
    delay = (first_detection - int(event_onset)) if true_positive else None
    return {
        "event_present": event_present,
        "detected": bool(detections),
        "true_positive": true_positive,
        "false_positive": false_positive,
        "pre_event_false_alarm": pre_event_false_alarm,
        "detection_delay_steps": delay,
        "samples": len(sampled_indices),
    }


def _summarize(episodes, budget_fraction):
    results = {}
    for name in ("fixed_rate", "adaptive"):
        scores = []
        for episode_id, rows in sorted(episodes.items()):
            rows.sort(key=lambda r: int(r["step"]))
            steps = [int(r["step"]) for r in rows]
            if steps != list(range(len(rows))):
                raise ValueError(f"episode {episode_id} has missing/duplicate time steps")
            budget = max(1, int(len(rows) * budget_fraction))
            indices = fixed_indices(len(rows), budget) if name == "fixed_rate" else adaptive_indices(rows, budget)
            scores.append(score_episode(rows, indices))
        event_eps = [s for s in scores if s["event_present"]]
        detected_tp = [s for s in event_eps if s["true_positive"]]
        no_event_eps = [s for s in scores if not s["event_present"]]
        event_eps_with_pre_alarm = [s for s in scores if s["event_present"]]
        delays = [s["detection_delay_steps"] for s in detected_tp]
        total_samples = sum(s["samples"] for s in scores)
        total_steps = sum(len(v) for v in episodes.values())
        results[name] = {
            "episodes": len(scores),
            "event_episode_recall": round(len(detected_tp) / len(event_eps), 4) if event_eps else None,
            "false_positive_episode_rate": round(
                sum(s["false_positive"] for s in no_event_eps) / len(no_event_eps), 4) if no_event_eps else None,
            "pre_event_false_alarm_rate": round(
                sum(s["pre_event_false_alarm"] for s in event_eps_with_pre_alarm) / len(event_eps_with_pre_alarm), 4) if event_eps_with_pre_alarm else None,
            "mean_detection_delay_steps": round(sum(delays) / len(delays), 4) if delays else None,
            "samples_used": total_samples,
            "sample_fraction": round(total_samples / total_steps, 4),
            "max_samples_per_episode": max(s["samples"] for s in scores),
        }
    return results


def evaluate(path: Path, budget_fraction: float = 0.35, split_manifest_path: Path | None = None):
    if not 0 < budget_fraction <= 1:
        raise ValueError("budget_fraction must be in (0, 1]")
    raw = path.read_bytes()
    episodes = defaultdict(list)
    for line in raw.decode("utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            episodes[str(row["episode_id"])].append(row)
    if not episodes:
        raise ValueError("no temporal episodes found")
    result = {
        "status": "SYNTHETIC_TEMPORAL_SIMULATION_ONLY",
        "budget_fraction_cap": budget_fraction,
        "methods": _summarize(episodes, budget_fraction),
        "warning": "Sample count is a compute/energy proxy only; no measured electrical energy or physical sensor performance is claimed.",
    }
    if split_manifest_path is not None:
        import hashlib
        manifest = json.loads(split_manifest_path.read_text(encoding="utf-8"))
        if hashlib.sha256(raw).hexdigest() != manifest.get("dataset_sha256"):
            raise ValueError("temporal dataset SHA-256 does not match frozen split manifest")
        assignment = manifest["episode_to_split"]
        unknown = set(episodes) - set(assignment)
        if unknown:
            raise ValueError(f"episodes missing from frozen split manifest: {sorted(unknown)[:3]}")
        partitions = defaultdict(dict)
        for episode_id, rows in episodes.items():
            partitions[assignment[episode_id]][episode_id] = rows
        if set(partitions) != {"train", "validation", "test"}:
            raise ValueError("all temporal train/validation/test partitions must contain episodes")
        result["split_manifest"] = {
            "seed": manifest["seed"],
            "strategy": manifest["strategy"],
            "episode_counts": manifest["episode_counts"],
            "dataset_sha256": manifest["dataset_sha256"],
        }
        result["splits"] = {
            split_name: _summarize(split_episodes, budget_fraction)
            for split_name, split_episodes in sorted(partitions.items())
        }
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--budget-fraction", type=float, default=0.35)
    parser.add_argument("--split-manifest", type=Path, default=None)
    args = parser.parse_args()
    print(json.dumps(evaluate(args.input, args.budget_fraction, args.split_manifest), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
