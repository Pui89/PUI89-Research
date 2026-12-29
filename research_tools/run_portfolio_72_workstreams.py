#!/usr/bin/env python3
"""Coordinate one shared synthetic dataset per topic across all 6 x 12 workstreams.

The 72 entries are product-topic applicability records, not 72 independent datasets.
Only each topic's owner-product pair is PRIMARY. Cross-product entries are adaptation
candidates and remain blocked pending product-specific compatibility and safety review.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GENERATOR = ROOT / "research_tools" / "run_q1_fasttrack_parallel.py"
sys.path.insert(0, str(ROOT / "src"))
from pui89_core.topic_generators import TOPIC_PRODUCTS  # noqa: E402

PRODUCTS = (
    "Coconut Harvest AI",
    "PUI89 Sentinel",
    "AI HOME",
    "AI-Mobile-Assistant-Robot",
    "PUI89 AI Global SUV",
    "AI Step-Through Scooter",
)
TOPIC_IDS = tuple(TOPIC_PRODUCTS)


def build_workstream_registry() -> list[dict]:
    records = []
    for product in PRODUCTS:
        for topic_id, owner in TOPIC_PRODUCTS.items():
            primary = product == owner
            records.append({
                "workstream_id": f"{product}::{topic_id}",
                "product": product,
                "topic_id": topic_id,
                "topic_owner_product": owner,
                "lane": "PRIMARY_FAST_TRACK" if primary else "ADAPTATION_REVIEW",
                "status": "READY_FOR_TOPIC_PIPELINE" if primary else "HOLD_ADAPTATION_APPROVAL",
                "dataset_key": topic_id,
                "dataset_reuse": "SHARED_TOPIC_DATASET_NOT_DUPLICATED",
                "product_specific_validation": "NOT_PERFORMED",
                "evidence_class": "SYNTHETIC_ONLY",
            })
    return records


def validate_registry(records: list[dict]) -> None:
    expected = len(PRODUCTS) * len(TOPIC_PRODUCTS)
    keys = {(r["product"], r["topic_id"]) for r in records}
    if len(records) != expected or len(keys) != expected:
        raise ValueError(f"expected {expected} unique product-topic workstreams")
    if len({r["workstream_id"] for r in records}) != expected:
        raise ValueError("duplicate workstream_id")
    primary = [r for r in records if r["lane"] == "PRIMARY_FAST_TRACK"]
    adaptation = [r for r in records if r["lane"] == "ADAPTATION_REVIEW"]
    if len(primary) != 12 or len(adaptation) != 60:
        raise ValueError("expected 12 primary and 60 adaptation-review lanes")
    for row in primary:
        if row["product"] != TOPIC_PRODUCTS[row["topic_id"]]:
            raise ValueError("primary lane does not match topic owner")


def run(output_dir: Path, count: int, seed: int, workers: int, timeout: int, generate: bool,
        authorize_synthetic_baseline: bool = False) -> dict:
    if authorize_synthetic_baseline and not generate:
        raise ValueError("--authorize-synthetic-baseline requires --generate-synthetic-data")
    output_dir = output_dir.resolve()
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"output directory is not empty: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    workstreams = build_workstream_registry()
    validate_registry(workstreams)
    stages = []
    dataset_dir = output_dir / "topic_datasets"
    if generate:
        command = [
            sys.executable, str(GENERATOR), "--output-dir", str(dataset_dir),
            "--count", str(count), "--seed", str(seed), "--workers", str(workers),
            "--timeout", str(timeout),
        ]
        if authorize_synthetic_baseline:
            command.append("--authorize-synthetic-baseline")
        completed = subprocess.run(
            command, cwd=ROOT, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=timeout + 30,
        )
        stage = {
            "stage": "TWELVE_TOPIC_SYNTHETIC_GENERATION_AND_AUDIT",
            "status": "PASS" if completed.returncode == 0 else "FAIL",
            "return_code": completed.returncode,
            "stdout": completed.stdout,
            "stderr": completed.stderr,
        }
        stages.append(stage)
        if completed.returncode != 0:
            raise RuntimeError("12-topic generator/audit failed; portfolio manifest not marked generated")
        for row in workstreams:
            row["dataset_path"] = f"topic_datasets/{row['topic_id']}.jsonl"
            if row["lane"] == "ADAPTATION_REVIEW":
                row["status"] = "HOLD_PRODUCT_SPECIFIC_ADAPTATION_REVIEW"
    else:
        for row in workstreams:
            row["dataset_path"] = None

    report = {
        "schema_version": "1.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "portfolio": "PUI89",
        "products": list(PRODUCTS),
        "topic_ids": list(TOPIC_IDS),
        "product_count": 6,
        "topic_count": 12,
        "workstream_count": len(workstreams),
        "lane_counts": {
            "PRIMARY_FAST_TRACK": 12,
            "ADAPTATION_REVIEW": 60,
        },
        "execution_mode": "GENERATED_AND_AUDITED" if generate else "PLAN_ONLY",
        "records_per_topic": count,
        "expected_topic_records": count * 12,
        "workers": workers,
        "stages": stages,
        "workstreams": workstreams,
        "policy": {
            "human_annotation": False,
            "manual_label_correction": False,
            "ai_pseudo_labels": False,
            "unsupported_ground_truth": "UNKNOWN",
            "training_authorized": False,
            "classical_synthetic_baseline_authorized": authorize_synthetic_baseline,
            "deep_learning_training": "NOT_PERFORMED",
            "physical_validation": "NOT_PERFORMED",
            "adaptation_approval_required": True,
        },
        "evidence_status": (
            "SYNTHETIC_DATA_AND_AUDIT_COMPLETED"
            if generate else "PORTFOLIO_PLAN_ONLY_NOT_EXECUTED"
        ),
        "limitations": [
            "One canonical dataset is generated per topic and referenced by workstreams; no false multiplication into 72 datasets.",
            "Only the topic-owner product is primary; cross-product use remains gated.",
            "Synthetic structured records do not establish real-world performance or simulator fidelity.",
            "No deep-learning training, hardware integration, safety certification, or physical validation.",
            "If explicitly enabled, the optional classical baseline measures agreement with synthetic generator labels only; it is not real-world validation.",
        ],
    }
    target = output_dir / "portfolio_72_workstreams.json"
    temporary = output_dir / ".portfolio_72_workstreams.json.tmp"
    temporary.write_text(json.dumps(report, indent=2, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, target)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_portfolio_72"))
    parser.add_argument("--count", type=int, default=1200)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--workers", type=int, default=min(12, os.cpu_count() or 1))
    parser.add_argument("--timeout", type=int, default=3600)
    parser.add_argument("--generate-synthetic-data", action="store_true",
                        help="run 12-topic synthetic generator and audit")
    parser.add_argument("--authorize-synthetic-baseline", action="store_true",
                        help="also run the optional 12-topic classical baseline on synthetic labels")
    args = parser.parse_args()
    if args.count < 120 or not 1 <= args.workers <= 12 or args.timeout < 1:
        parser.error("count >=120, workers 1-12, timeout >=1 required")
    try:
        report = run(args.output_dir, args.count, args.seed, args.workers,
                     args.timeout, args.generate_synthetic_data,
                     args.authorize_synthetic_baseline)
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc)}), file=sys.stderr)
        return 2
    print(json.dumps({
        "status": report["evidence_status"],
        "products": report["product_count"],
        "topics": report["topic_count"],
        "workstreams": report["workstream_count"],
        "lanes": report["lane_counts"],
        "mode": report["execution_mode"],
        "report": str(args.output_dir / "portfolio_72_workstreams.json"),
        "classical_synthetic_baseline": (
            "AUTHORIZED" if report["policy"]["classical_synthetic_baseline_authorized"]
            else "NOT_AUTHORIZED"
        ),
        "deep_learning_training": "NOT_PERFORMED",
        "physical_validation": "NOT_PERFORMED",
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
