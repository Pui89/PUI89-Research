"""Compare transparent baselines on fixed episode-level partitions."""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from baselines import BASELINES
from evaluate import LABELS


def score(rows, predictor):
    confusion = defaultdict(Counter)
    for row in rows:
        confusion[str(row["gt_class"])][predictor(row)] += 1
    total = sum(sum(v.values()) for v in confusion.values())
    recalls = []
    for label in LABELS:
        support = sum(confusion[label].values())
        if support:
            recalls.append(confusion[label][label] / support)
    macro_recall = sum(recalls) / len(recalls) if recalls else 0.0
    motion_rows = [r for r in rows if r["gt_class"] == "MOTION_ARTIFACT"]
    motion_false_env = sum(predictor(r) == "ENVIRONMENT_CHANGE" for r in motion_rows)
    env_rows = [r for r in rows if r["gt_class"] == "ENVIRONMENT_CHANGE"]
    missed_env = sum(predictor(r) != "ENVIRONMENT_CHANGE" for r in env_rows)
    return {
        "samples": total,
        "macro_recall": round(macro_recall, 4),
        "false_environment_attribution_on_motion_artifact": round(
            motion_false_env / len(motion_rows), 4) if motion_rows else None,
        "missed_supported_environment_event_rate": round(
            missed_env / len(env_rows), 4) if env_rows else None,
        "confusion_matrix": {label: dict(confusion[label]) for label in LABELS},
    }


def compare(data_path: Path, manifest_path: Path):
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    actual_digest = hashlib.sha256(data_path.read_bytes()).hexdigest()
    if actual_digest != manifest.get("dataset_sha256"):
        raise ValueError("data file SHA-256 does not match the frozen split manifest")
    assignment = manifest["episode_to_split"]
    rows_by_split = defaultdict(list)
    for line in data_path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            episode = str(row["scenario_id"])
            if episode not in assignment:
                raise ValueError(f"episode missing from frozen manifest: {episode}")
            rows_by_split[assignment[episode]].append(row)
    if set(rows_by_split) != {"train", "validation", "test"}:
        raise ValueError("all three splits must contain rows")
    result = {
        "status": "SYNTHETIC_COMPARISON_ONLY",
        "split_seed": manifest["seed"],
        "split_strategy": manifest["strategy"],
        "baselines": {},
        "warning": "Rules are hand-authored, not trained. No physical, safety, energy, or novelty claim.",
    }
    for name, predictor in BASELINES.items():
        result["baselines"][name] = {
            split_name: score(rows, predictor)
            for split_name, rows in sorted(rows_by_split.items())
        }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("data", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.data, args.manifest), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
