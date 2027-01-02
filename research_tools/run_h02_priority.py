#!/usr/bin/env python3
"""Run the H02 priority lane only; do not execute downstream research topics."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import statistics
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "src"))

from research_tools.generate_audit_12topic_dataset import build_topic_artifacts
from research_tools.audit_h02_evidence_outcomes import audit_rows
from research_tools.integrated_synthetic_baseline import _score_topic


DEFAULT_SEEDS = (8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _mean_sd(values: list[float]) -> dict[str, float | None]:
    if not values:
        return {"mean": None, "sample_sd": None}
    return {
        "mean": round(statistics.mean(values), 6),
        "sample_sd": round(statistics.stdev(values), 6) if len(values) > 1 else None,
    }


def build_h02_seed(output: Path, seed: int, count: int, evaluate_baseline: bool = True) -> dict[str, Any]:
    output.mkdir(parents=True, exist_ok=False)
    payload, metadata = build_topic_artifacts("H02", count, seed)
    metadata = {**metadata, "path": "H02.jsonl", "bytes": len(payload)}
    dataset_path = output / "H02.jsonl"
    dataset_path.write_bytes(payload)
    manifest = {
        "manifest_version": 1,
        "pipeline_version": "H02_PRIORITY_1.0.0",
        "seed": seed,
        "records_per_topic": count,
        "total_records": count,
        "topic_count": 1,
        "topics": {"H02": metadata},
        "training_authorized": False,
        "evidence_class": "SYNTHETIC_ONLY",
        "physical_validation": "NOT_PERFORMED",
    }
    manifest_bytes = (json.dumps(manifest, indent=2, sort_keys=True) + "\n").encode("utf-8")
    (output / "manifest.json").write_bytes(manifest_bytes)
    rows = [json.loads(line) for line in payload.decode("utf-8").splitlines() if line.strip()]
    audit = audit_rows(rows, seed)
    baseline = _score_topic(rows, "H02") if evaluate_baseline else {"status": "NOT_RUN"}
    result = {
        "seed": seed,
        "record_count": len(rows),
        "dataset_sha256": sha256_bytes(payload),
        "manifest_sha256": sha256_bytes(manifest_bytes),
        "structural_audit": metadata["structural_audit"],
        "semantic_audit": metadata["semantic_audit"],
        "outcome_audit": audit,
        "classical_baseline": baseline,
        "evidence_class": "SYNTHETIC_ONLY",
        "physical_validation": "NOT_PERFORMED",
        "real_world_validation": "NOT_PERFORMED",
    }
    report_bytes = (json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    (output / "seed_report.json").write_bytes(report_bytes)
    return result


def run(output: Path, count: int, seeds: list[int], authorize: bool) -> dict[str, Any]:
    if not authorize:
        raise ValueError("explicit --authorize-synthetic-baseline is required")
    if count < 1200:
        raise ValueError("confirmatory H02 run requires at least 1200 records per seed")
    if len(seeds) < 10 or len(set(seeds)) != len(seeds):
        raise ValueError("at least ten unique deterministic seeds are required")
    if output.exists() and any(output.iterdir()):
        raise ValueError(f"output directory is not empty: {output}")
    output.mkdir(parents=True, exist_ok=True)

    results = []
    for seed in seeds:
        seed_dir = output / f"seed_{seed}"
        try:
            result = build_h02_seed(seed_dir, seed, count)
            result["status"] = (
                "PASS_SYNTHETIC_EXECUTION_ONLY"
                if result["structural_audit"]["status"] == "PASS"
                and result["semantic_audit"]["status"] == "PASS"
                and result["classical_baseline"].get("status") == "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
                else "HOLD"
            )
        except Exception as exc:
            result = {"seed": seed, "status": "ERROR", "error": repr(exc)}
        results.append(result)

    completed = sum(item.get("status") == "PASS_SYNTHETIC_EXECUTION_ONLY" for item in results)
    baseline_keys = (
        ("nearest_centroid", "accuracy"),
        ("nearest_centroid", "macro_f1"),
        ("gaussian_naive_bayes", "accuracy"),
        ("gaussian_naive_bayes", "macro_f1"),
        ("majority_class", "accuracy"),
    )
    aggregate = {}
    for group, metric in baseline_keys:
        values = [
            float(item["classical_baseline"]["classical_baseline_comparison"][group][metric])
            for item in results
            if item.get("classical_baseline", {}).get("status") == "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY"
        ]
        aggregate[f"{group}.{metric}"] = _mean_sd(values)

    coverage = [
        float(item["outcome_audit"]["deterministic_rule"]["coverage"])
        for item in results if "outcome_audit" in item
    ]
    fault_sensitivity = [
        float(item["outcome_audit"]["fault_diagnostic"]["sensitivity"])
        for item in results if item.get("outcome_audit", {}).get("fault_diagnostic", {}).get("sensitivity") is not None
    ]
    fault_specificity = [
        float(item["outcome_audit"]["fault_diagnostic"]["specificity"])
        for item in results if item.get("outcome_audit", {}).get("fault_diagnostic", {}).get("specificity") is not None
    ]
    aggregate["deterministic_rule.known_coverage"] = _mean_sd(coverage)
    aggregate["fault_diagnostic.sensitivity"] = _mean_sd(fault_sensitivity)
    aggregate["fault_diagnostic.specificity"] = _mean_sd(fault_specificity)

    report = {
        "schema_version": "1.0.0",
        "status": "PASS_SYNTHETIC_EXECUTION_ONLY" if completed == len(seeds) else "HOLD",
        "topic": "H02",
        "priority_lane_only": True,
        "downstream_topics_executed": [],
        "seed_count": len(seeds),
        "completed_seed_count": completed,
        "records_per_seed": count,
        "expected_total_records": count * len(seeds),
        "seeds": seeds,
        "seed_results": results,
        "aggregate_metrics_mean_and_sample_sd": aggregate,
        "protocol_gaps_not_claimed_as_complete": [
            "Per-sensor threshold and naive OR/majority baselines are not yet implemented as independent comparators.",
            "The deterministic evidence rule is a generator-consistent comparator, not independent scientific validation.",
            "Confirmatory cost threshold and multiple-comparison policy require approval and protocol freeze.",
            "Novelty, data rights, independent ground truth, independent verification and physical validation remain open.",
        ],
        "scientific_gate": "HOLD",
        "journal_readiness": "NOT_ESTABLISHED",
        "evidence_class": "SYNTHETIC_ONLY",
        "deep_learning_training": "NOT_PERFORMED",
        "physical_validation": "NOT_PERFORMED",
        "real_world_validation": "NOT_PERFORMED",
        "repository_commit": os.environ.get("GITHUB_SHA", "UNKNOWN"),
        "python_version": platform.python_version(),
        "platform": platform.platform(),
    }
    report_bytes = (json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")
    (output / "h02_priority_execution_report.json").write_bytes(report_bytes)

    hashes = {}
    for path in sorted(output.rglob("*")):
        if path.is_file() and path.name != "SHA256SUMS.json":
            hashes[str(path.relative_to(output))] = sha256_bytes(path.read_bytes())
    (output / "SHA256SUMS.json").write_text(
        json.dumps(hashes, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--seeds", type=int, nargs="+", default=list(DEFAULT_SEEDS))
    parser.add_argument("--authorize-synthetic-baseline", action="store_true")
    args = parser.parse_args(argv)
    report = run(args.output_dir.resolve(), args.count, args.seeds, args.authorize_synthetic_baseline)
    print(json.dumps({
        "status": report["status"],
        "topic": report["topic"],
        "seed_count": report["seed_count"],
        "completed_seed_count": report["completed_seed_count"],
        "expected_total_records": report["expected_total_records"],
        "scientific_gate": report["scientific_gate"],
        "journal_readiness": report["journal_readiness"],
    }, indent=2))
    return 0 if report["status"] == "PASS_SYNTHETIC_EXECUTION_ONLY" else 1


if __name__ == "__main__":
    raise SystemExit(main())
