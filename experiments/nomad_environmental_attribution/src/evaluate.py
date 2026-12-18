#!/usr/bin/env python3
"""Evaluate transparent baseline using observable columns only."""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, Iterable

LABELS = ("NORMAL", "ENVIRONMENT_CHANGE", "MOTION_ARTIFACT", "SENSOR_FAULT", "UNKNOWN")


def predict(row: Dict[str, object]) -> str:
    # Deliberately simple baseline. No latent labels or audit-only fields are read.
    if row["channel_missing"]:
        return "UNKNOWN"
    a = float(row["gas_channel_a_delta"])
    b = float(row["gas_channel_b_delta"])
    motion = float(row["motion_rms"])
    temp = abs(float(row["temperature_delta"]))
    pressure = abs(float(row["pressure_delta"]))
    disagreement = abs(a - b)

    if disagreement > 0.55:
        return "SENSOR_FAULT"
    if abs(a) > 0.45 and motion > 0.55 and abs(b) < 0.30:
        return "MOTION_ARTIFACT"
    if abs(a) > 0.35 and abs(b) > 0.25 and (temp > 0.08 or pressure > 0.08):
        return "ENVIRONMENT_CHANGE"
    if abs(a) < 0.25 and abs(b) < 0.25 and temp < 0.08 and pressure < 0.08:
        return "NORMAL"
    return "UNKNOWN"


def evaluate(path: Path) -> Dict[str, object]:
    confusion = defaultdict(Counter)
    total = 0
    correct = 0
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        truth = str(row["gt_class"])
        guess = predict(row)
        confusion[truth][guess] += 1
        total += 1
        correct += truth == guess

    per_class = {}
    for label in LABELS:
        tp = confusion[label][label]
        support = sum(confusion[label].values())
        predicted = sum(confusion[source][label] for source in LABELS)
        precision = tp / predicted if predicted else 0.0
        recall = tp / support if support else 0.0
        per_class[label] = {"support": support, "precision": round(precision, 4),
                            "recall": round(recall, 4)}
    decided = total - sum(confusion["UNKNOWN"].values())
    return {
        "samples": total,
        "accuracy": round(correct / total, 4) if total else 0.0,
        "coverage_non_unknown": round(decided / total, 4) if total else 0.0,
        "per_class": per_class,
        "confusion_matrix": {label: dict(confusion[label]) for label in LABELS},
        "warning": "Synthetic toy benchmark only; not evidence of physical performance or novelty."
    }


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python evaluate.py path/to/data.jsonl")
    print(json.dumps(evaluate(Path(sys.argv[1])), indent=2, sort_keys=True))
