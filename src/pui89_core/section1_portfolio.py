"""Zero-cost synthetic portfolio builder for all 12 Section 1 research topics.

Generates independently grouped synthetic scenes, validates structural and semantic
label policy, freezes group-isolated splits, and writes SHA-256 manifests.
It does not train models, establish novelty, or authorize dataset use.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from .frozen_protocol import build_frozen_experiment_manifest
from .section1_protocol_registry import PROTOCOLS, validate_protocol_registry
from .synthetic_semantics import validate_semantic_records
from .topic_generators import (
    GENERATOR_VERSION,
    TOPIC_PRODUCTS,
    build_manifest,
    canonical_jsonl,
    generate_topic_records,
    validate_topic_records,
)

PORTFOLIO_SCHEMA = "pui89.section1.synthetic_portfolio.v1"


def _write_json(path: Path, value: dict[str, Any]) -> str:
    raw = (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()


def build_section1_synthetic_portfolio(
    output_dir: str | Path,
    *,
    records_per_topic: int = 300,
    seed: int = 89,
    fractions: tuple[float, float, float] = (0.70, 0.15, 0.15),
) -> dict[str, Any]:
    """Build all 12 isolated topic datasets and frozen split manifests."""
    if not isinstance(records_per_topic, int) or isinstance(records_per_topic, bool):
        raise ValueError("records_per_topic must be an integer")
    if not 3 <= records_per_topic <= 100000:
        raise ValueError("records_per_topic must be between 3 and 100000")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer")
    registry_audit = validate_protocol_registry()
    if registry_audit["status"] != "PASS":
        raise ValueError(f"protocol registry failed: {registry_audit['errors']}")

    root = Path(output_dir)
    root.mkdir(parents=True, exist_ok=True)
    topic_results: dict[str, Any] = {}
    failures: list[str] = []

    for topic_code in sorted(TOPIC_PRODUCTS):
        rows = generate_topic_records(topic_code, records_per_topic, seed)
        structural = validate_topic_records(rows)
        semantic = validate_semantic_records(rows)
        if structural["status"] != "PASS":
            failures.append(f"{topic_code}: structural validation failed")
        if semantic["status"] != "PASS":
            failures.append(f"{topic_code}: semantic validation failed")
        if structural["status"] != "PASS" or semantic["status"] != "PASS":
            continue

        split = build_frozen_experiment_manifest(rows, seed=seed, fractions=fractions)
        topic_dir = root / topic_code
        topic_dir.mkdir(parents=True, exist_ok=True)
        data_bytes = canonical_jsonl(rows)
        data_path = topic_dir / "synthetic_records.jsonl"
        data_path.write_bytes(data_bytes)
        data_sha = hashlib.sha256(data_bytes).hexdigest()
        source_manifest = build_manifest(rows)

        topic_manifest = {
            "schema_version": PORTFOLIO_SCHEMA,
            "topic_code": topic_code,
            "product": TOPIC_PRODUCTS[topic_code],
            "protocol": PROTOCOLS[topic_code],
            "generator_version": GENERATOR_VERSION,
            "seed": seed,
            "record_count": len(rows),
            "known_ground_truth_count": sum(r["ground_truth"]["status"] == "KNOWN" for r in rows),
            "unknown_ground_truth_count": sum(r["ground_truth"]["status"] == "UNKNOWN" for r in rows),
            "structural_validation": structural,
            "semantic_validation": semantic,
            "source_dataset_manifest": source_manifest,
            "records_file": "synthetic_records.jsonl",
            "records_sha256": data_sha,
            "frozen_split": split,
            "human_annotation": False,
            "manual_label_correction": False,
            "pseudo_labels": False,
            "ai_predictions_are_ground_truth": False,
            "training_authorized": False,
            "experiments_executed": False,
            "novelty_cleared": False,
            "evidence_status": "SYNTHETIC_DATA_GENERATED_AND_AUDITED_NOT_TRAINED_NOT_PHYSICALLY_VALIDATED",
        }
        manifest_sha = _write_json(topic_dir / "manifest.json", topic_manifest)
        topic_results[topic_code] = {
            "product": TOPIC_PRODUCTS[topic_code],
            "record_count": len(rows),
            "known_ground_truth_count": topic_manifest["known_ground_truth_count"],
            "unknown_ground_truth_count": topic_manifest["unknown_ground_truth_count"],
            "records_sha256": data_sha,
            "manifest_sha256": manifest_sha,
            "split_leakage_check": split["split_leakage_check"],
            "partition_record_counts": split["partition_record_counts"],
            "status": "PASS",
        }

    portfolio = {
        "schema_version": PORTFOLIO_SCHEMA,
        "registry_version": registry_audit["registry_version"],
        "generator_version": GENERATOR_VERSION,
        "seed": seed,
        "records_per_topic_requested": records_per_topic,
        "expected_topic_count": 12,
        "expected_product_count": 6,
        "topics_completed": len(topic_results),
        "topic_results": topic_results,
        "failures": failures,
        "status": "PASS" if len(topic_results) == 12 and not failures else "FAIL",
        "human_annotation": False,
        "manual_label_correction": False,
        "pseudo_labels": False,
        "training_authorized": False,
        "experiments_executed": False,
        "novelty_cleared": False,
        "physical_validation_completed": False,
        "limitations": [
            "Each generated record is an independent synthetic scene, not a correlated temporal trajectory.",
            "Synthetic labels validate only the declared generator rules and are not physical ground truth.",
            "The frozen split prevents scene-group overlap but does not establish class balance or external validity.",
            "No model fitting, hyperparameter selection, baseline evaluation, or performance claim is performed.",
            "Data rights review is still required before using any external dataset or pretrained model.",
        ],
    }
    portfolio_sha = _write_json(root / "portfolio_manifest.json", portfolio)
    return {
        "output_dir": str(root),
        "status": portfolio["status"],
        "topics_completed": len(topic_results),
        "portfolio_manifest_sha256": portfolio_sha,
        "topic_results": topic_results,
        "failures": failures,
        "training_authorized": False,
        "experiments_executed": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Build audited synthetic datasets and frozen splits for all PUI89 Section 1 topics.")
    parser.add_argument("--output-dir", default="artifacts/section1_portfolio")
    parser.add_argument("--records-per-topic", type=int, default=300)
    parser.add_argument("--seed", type=int, default=89)
    args = parser.parse_args()
    result = build_section1_synthetic_portfolio(
        args.output_dir, records_per_topic=args.records_per_topic, seed=args.seed
    )
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
