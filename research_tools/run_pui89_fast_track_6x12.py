#!/usr/bin/env python3
"""Execute PUI89's 12 canonical synthetic topic pipelines in parallel.

This is a zero-cost local CPU runner. It validates the 6×12 portfolio registry,
then delegates to the existing deterministic generator/auditor with 12 processes.
It does not download real datasets, use paid services, or perform physical validation.
A classical synthetic baseline remains opt-in.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "tools" / "shared_ai_core" / "portfolio_12x6.json"
PIPELINE = ROOT / "research_tools" / "run_q1_local_pipeline.py"
sys.path.insert(0, str(ROOT / "src"))
from pui89_core.topic_generators import TOPIC_PRODUCTS  # noqa: E402

EXPECTED_PRODUCTS = 6
EXPECTED_TOPICS = 12
EXPECTED_WORKSTREAMS = 72


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_registry(registry: dict[str, Any]) -> dict[str, Any]:
    products = registry.get("products", [])
    topics = registry.get("topics", [])
    workstreams = registry.get("workstreams", [])
    product_names = [p.get("name") if isinstance(p, dict) else p for p in products]
    if len(product_names) != EXPECTED_PRODUCTS or len(set(product_names)) != EXPECTED_PRODUCTS:
        raise ValueError("Expected exactly six unique products")
    topic_ids = [t.get("id") for t in topics]
    if len(topic_ids) != EXPECTED_TOPICS or len(set(topic_ids)) != EXPECTED_TOPICS:
        raise ValueError("Expected exactly twelve unique canonical topics")
    expected_map = {topic: product for topic, product in TOPIC_PRODUCTS.items()}
    actual_map = {t["id"]: t.get("product") for t in topics}
    if actual_map != expected_map:
        raise ValueError("Registry topic/product mapping differs from the generator's canonical mapping")
    if set(product_names) != set(expected_map.values()):
        raise ValueError("Registry products differ from the generator's canonical product mapping")
    expected_pairs = {(product, topic) for product in product_names for topic in topic_ids}
    actual_pairs = {(w.get("product"), w.get("topic_id")) for w in workstreams}
    if len(workstreams) != EXPECTED_WORKSTREAMS or len(actual_pairs) != EXPECTED_WORKSTREAMS:
        raise ValueError("Expected exactly 72 unique product-topic workstreams")
    if actual_pairs != expected_pairs:
        raise ValueError("Registry does not cover every product × topic pair exactly once")
    return {
        "products": len(product_names),
        "topics": len(topic_ids),
        "workstreams": len(workstreams),
        "topic_ids": topic_ids,
        "product_names": product_names,
        "coverage": "PASS",
    }


def build_command(args: argparse.Namespace) -> list[str]:
    command = [
        sys.executable, str(PIPELINE),
        "--output-dir", str(args.output_dir),
        "--count", str(args.count),
        "--seed", str(args.seed),
        "--timeout", str(args.timeout),
        "--workers", "12",
    ]
    if args.authorize_synthetic_baseline:
        command.append("--authorize-synthetic-baseline")
    return command


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=REGISTRY)
    parser.add_argument("--output-dir", type=Path, default=Path("runs/pui89_fast_track_6x12"))
    parser.add_argument("--count", type=int, default=1200, help="synthetic records per topic")
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--timeout", type=int, default=1800)
    parser.add_argument("--plan-only", action="store_true", help="validate and print the plan without running generation")
    parser.add_argument("--authorize-synthetic-baseline", action="store_true",
                        help="explicitly permit the existing classical baseline on synthetic-only data")
    args = parser.parse_args()

    if args.count < 120 or args.timeout < 1:
        parser.error("--count must be >=120 and --timeout must be positive")
    try:
        registry_payload = args.registry.read_bytes()
        registry = json.loads(registry_payload)
        coverage = validate_registry(registry)
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2

    command = build_command(args)
    plan = {
        "mode": "FAST_TRACK_PARALLEL",
        "products": coverage["products"],
        "topics": coverage["topics"],
        "workstreams": coverage["workstreams"],
        "workers": 12,
        "records_per_topic": args.count,
        "expected_synthetic_records": EXPECTED_TOPICS * args.count,
        "topic_ids": coverage["topic_ids"],
        "registry_sha256": hashlib.sha256(registry_payload).hexdigest(),
        "output_dir": str(args.output_dir),
        "command": command,
        "execution": "PLAN_ONLY" if args.plan_only else "STARTED",
        "dataset_download": "NOT_PERFORMED",
        "human_annotation": False,
        "manual_label_correction": False,
        "ai_pseudo_labels": False,
        "real_data_training": "NOT_AUTHORIZED",
        "physical_validation": "NOT_PERFORMED",
    }
    if args.plan_only:
        print(json.dumps(plan, indent=2, ensure_ascii=False))
        return 0

    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        print(json.dumps({"status": "HOLD", "error": "output directory is not empty; choose a new run directory"}))
        return 2
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "fast_track_launch_manifest.json").write_text(
        json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    completed = subprocess.run(command, cwd=ROOT, check=False)
    plan["execution"] = "FINISHED" if completed.returncode == 0 else "FAILED"
    plan["return_code"] = completed.returncode
    (args.output_dir / "fast_track_launch_manifest.json").write_text(
        json.dumps(plan, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
