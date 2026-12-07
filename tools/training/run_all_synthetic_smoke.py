#!/usr/bin/env python3
"""Run a synthetic-only smoke benchmark across all registered P01-P12 routes.

This validates trainer wiring and metric generation. It is NOT real product data,
not a perception benchmark, and not evidence of product performance.
"""
import argparse
import json
from pathlib import Path

from multitask_baseline_trainer import run_training, validate_sample

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "pui89_task_baselines.json"

def make_synthetic_rows(workstream_id, mode, count=32):
    rows = []
    for i in range(count):
        split = "train" if i < 20 else ("validation" if i < 26 else "test")
        signal = -2.0 if i % 2 == 0 else 2.0
        secondary = ((i * 7) % 11 - 5) / 10.0
        vector = [signal, secondary, 1.0]
        target = ("class_0" if i % 2 == 0 else "class_1") if mode == "classification" else (1.75 * signal - 0.4 * secondary + 2.0)
        rows.append({
            "sample_id": f"synthetic-{workstream_id}-{i:03d}",
            "workstream_id": workstream_id,
            "group_id": f"synthetic-group-{workstream_id}-{i:03d}",
            "split": split,
            "commercial_training": True,
            "rights_review": "approved",
            "provenance_review": "verified",
            "china_control_review": "pass",
            "privacy_review": "pass",
            "origin_country": "Synthetic",
            "beneficial_owner_country": "Synthetic",
            "processing_country": "Local",
            "feature_vector": vector,
            "target": target
        })
    return rows

def run_smoke():
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    results = []
    failures = []
    for workstream_id, spec in sorted(registry["workstreams"].items()):
        mode = spec["starter_mode"]
        rows = make_synthetic_rows(workstream_id, mode)
        for index, row in enumerate(rows, 1):
            failures.extend(validate_sample(row, index, workstream_id))
        if failures:
            continue
        try:
            artifact, metrics = run_training(rows, mode, "target", seed=89)
            results.append({
                "workstream_id": workstream_id,
                "product": spec["product"],
                "task": spec["task"],
                "mode": mode,
                "status": "SYNTHETIC_SMOKE_PASS",
                "samples": {"train": 20, "validation": 6, "test": 6},
                "metrics": metrics,
                "model_type": artifact["model_type"],
                "raw_perception_status": spec.get("raw_perception_status", "not_implemented")
            })
        except Exception as exc:
            failures.append(f"{workstream_id}: {type(exc).__name__}: {exc}")
    return {
        "report_type": "SYNTHETIC_ONLY_NOT_PRODUCT_VALIDATION",
        "registry_workstreams": len(registry["workstreams"]),
        "routes_passed": len(results),
        "routes_failed": len(failures),
        "results": results,
        "failures": failures,
        "limitations": [
            "Generated numeric feature vectors only; no real images, video, depth, LiDAR, IMU or vehicle data.",
            "Synthetic results do not establish product accuracy, safety, robustness or Q1 research performance.",
            "No PUI89 real-world dataset was ingested or trained."
        ]
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = run_smoke()
    text = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(text)
    return 0 if report["routes_failed"] == 0 and report["routes_passed"] == report["registry_workstreams"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
