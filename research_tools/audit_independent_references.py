#!/usr/bin/env python3
"""Parallel synthetic-only cross-check of the 12 independent analytical references.

This is a deterministic software-consistency audit. It is not physical GT,
simulator validation, model training, safety validation or Q1 evidence.
"""
from __future__ import annotations
import argparse
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from pui89_core.independent_references import TOPIC_REFERENCE_FUNCTIONS, audit_synthetic_record


def _audit_file(args: tuple[Path, str, int]) -> dict[str, Any]:
    path, topic, seed = args
    counts = {"records": 0, "evaluable": 0, "agreement": 0, "disagreement": 0,
              "reference_unknown": 0, "ground_truth_unknown": 0, "errors": 0}
    samples = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            counts["records"] += 1
            try:
                record = json.loads(line)
                result = audit_synthetic_record(topic, record)
                if result["reference_status"] != "KNOWN":
                    counts["reference_unknown"] += 1
                if result["ground_truth_status"] != "KNOWN":
                    counts["ground_truth_unknown"] += 1
                if result["evaluable"]:
                    counts["evaluable"] += 1
                    if result["agreement"]:
                        counts["agreement"] += 1
                    else:
                        counts["disagreement"] += 1
                if result.get("error"):
                    counts["errors"] += 1
            except Exception as exc:  # retain row-level failure evidence
                counts["errors"] += 1
                if len(samples) < 5:
                    samples.append({"line": line_number, "error": f"{type(exc).__name__}: {exc}"})
    return {"topic_id": topic, "seed": seed, **counts, "error_samples": samples}


def run(input_root: Path, output: Path, workers: int = 12) -> dict[str, Any]:
    manifests = sorted(input_root.glob("seed_*/manifest.json"))
    tasks = []
    for manifest_path in manifests:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        seed = int(manifest["seed"])
        if set(manifest.get("topics", {})) != set(TOPIC_REFERENCE_FUNCTIONS):
            raise ValueError(f"{manifest_path}: topic manifest does not cover canonical 12")
        for topic in TOPIC_REFERENCE_FUNCTIONS:
            data_path = manifest_path.parent / f"{topic}.jsonl"
            if not data_path.is_file():
                raise FileNotFoundError(data_path)
            tasks.append((data_path, topic, seed))
    if not tasks:
        raise ValueError(f"no seed manifests found under {input_root}")
    per_file = []
    with ThreadPoolExecutor(max_workers=max(1, workers)) as pool:
        futures = [pool.submit(_audit_file, task) for task in tasks]
        for future in as_completed(futures):
            per_file.append(future.result())
    per_file.sort(key=lambda x: (x["topic_id"], x["seed"]))
    topics = {}
    for topic in TOPIC_REFERENCE_FUNCTIONS:
        rows = [r for r in per_file if r["topic_id"] == topic]
        totals = {key: sum(r[key] for r in rows) for key in
                  ("records","evaluable","agreement","disagreement","reference_unknown",
                   "ground_truth_unknown","errors")}
        totals["agreement_rate_on_evaluable"] = (
            totals["agreement"] / totals["evaluable"] if totals["evaluable"] else None
        )
        totals["reference_coverage_on_all_records"] = (
            totals["evaluable"] / totals["records"] if totals["records"] else 0.0
        )
        totals["seed_count"] = len(rows)
        topics[topic] = totals
    total_records = sum(v["records"] for v in topics.values())
    total_errors = sum(v["errors"] for v in topics.values())
    report = {
        "schema_version": "1.0",
        "status": "REFERENCE_CANDIDATE_AUDIT_COMPLETE" if total_errors == 0 else "REFERENCE_CANDIDATE_AUDIT_ERRORS",
        "evidence_class": "SYNTHETIC_REFERENCE_CANDIDATE_CONSISTENCY_ONLY",
        "topic_count": len(topics),
        "seed_count": len(manifests),
        "record_count": total_records,
        "parallel_workers": workers,
        "topic_results": topics,
        "file_results": per_file,
        "limitations": [
            "Reference candidates are separate implementations from the primary topic generator but share declared research assumptions.",
            "Agreement is only synthetic software-consistency evidence against generator-derived labels.",
            "UNKNOWN and unavailable reference inputs are not converted into safe or positive labels.",
            "No independent physical ground truth, simulator fidelity, calibration, model performance or sim-to-real claim is established.",
            "No human annotation, manual correction, pseudo-labeling, model training or physical validation is performed.",
            "All 12 Q1 readiness gates remain BLOCKED pending rights, novelty, independent references, locked-test statistics and physical validation."
        ],
        "physical_validation": "NOT_PERFORMED",
        "real_world_validation": "NOT_PERFORMED",
        "model_training": "NOT_PERFORMED",
        "q1_readiness": "BLOCKED",
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-root", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--workers", type=int, default=12)
    args = parser.parse_args()
    report = run(Path(args.input_root), Path(args.output), args.workers)
    print(json.dumps({
        "status": report["status"], "topics": report["topic_count"],
        "seeds": report["seed_count"], "records": report["record_count"],
        "errors": sum(v["errors"] for v in report["topic_results"].values()),
        "output": args.output, "q1_readiness": report["q1_readiness"]
    }, indent=2))
    return 0 if report["status"] == "REFERENCE_CANDIDATE_AUDIT_COMPLETE" else 2


if __name__ == "__main__":
    raise SystemExit(main())
