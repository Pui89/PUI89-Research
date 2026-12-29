"""Integrity-gated, all-topic experiment-plan compiler.

Compiles frozen synthetic portfolios into deterministic baseline/ablation run
specifications. It never trains models or invents experiment results.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
from typing import Any

from .section1_protocol_registry import PROTOCOLS, validate_protocol_registry
from .synthetic_semantics import validate_semantic_records
from .topic_generators import TOPIC_PRODUCTS, validate_topic_records

PLAN_SCHEMA = "pui89.section1.experiment_plan.v1"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":"),
                       ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")


def audit_synthetic_portfolio(portfolio_dir: str | Path) -> dict[str, Any]:
    """Verify portfolio bytes, topic manifests, record IDs and split isolation."""
    root = Path(portfolio_dir)
    errors: list[str] = []
    registry = validate_protocol_registry()
    if registry["status"] != "PASS":
        errors.extend(registry["errors"])
    portfolio_path = root / "portfolio_manifest.json"
    if not portfolio_path.is_file():
        return {"status": "FAIL", "errors": ["portfolio_manifest_missing"], "topics_verified": 0}
    try:
        portfolio = json.loads(portfolio_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {"status": "FAIL", "errors": ["portfolio_manifest_unreadable"], "topics_verified": 0}
    if portfolio.get("status") != "PASS" or portfolio.get("topics_completed") != 12:
        errors.append("portfolio_not_complete_pass_for_all_12_topics")
    if portfolio.get("training_authorized") is not False or portfolio.get("experiments_executed") is not False:
        errors.append("portfolio_authorization_or_execution_flags_invalid")

    verified: dict[str, Any] = {}
    topic_results = portfolio.get("topic_results", {})
    if not isinstance(topic_results, dict) or set(topic_results) != set(PROTOCOLS):
        errors.append("portfolio_topic_set_mismatch")
        topic_results = topic_results if isinstance(topic_results, dict) else {}

    for code in sorted(PROTOCOLS):
        folder = root / code
        manifest_path = folder / "manifest.json"
        records_path = folder / "synthetic_records.jsonl"
        if not manifest_path.is_file() or not records_path.is_file():
            errors.append(f"{code}:topic_files_missing")
            continue
        manifest_bytes = manifest_path.read_bytes()
        records_bytes = records_path.read_bytes()
        result = topic_results.get(code, {})
        if _sha256(manifest_bytes) != result.get("manifest_sha256"):
            errors.append(f"{code}:topic_manifest_sha256_mismatch")
        if _sha256(records_bytes) != result.get("records_sha256"):
            errors.append(f"{code}:records_sha256_mismatch")
        try:
            manifest = json.loads(manifest_bytes)
            rows = [json.loads(line) for line in records_bytes.decode("utf-8").splitlines() if line.strip()]
        except (UnicodeDecodeError, json.JSONDecodeError):
            errors.append(f"{code}:topic_jsonl_or_manifest_invalid")
            continue
        if manifest.get("topic_code") != code or manifest.get("record_count") != len(rows):
            errors.append(f"{code}:topic_identity_or_record_count_mismatch")
        if manifest.get("product") != TOPIC_PRODUCTS.get(code):
            errors.append(f"{code}:product_identity_mismatch")
        if manifest.get("protocol") != PROTOCOLS[code]:
            errors.append(f"{code}:protocol_snapshot_mismatch")
        if validate_topic_records(rows).get("status") != "PASS":
            errors.append(f"{code}:structural_record_validation_failed")
        if validate_semantic_records(rows).get("status") != "PASS":
            errors.append(f"{code}:semantic_ground_truth_policy_validation_failed")
        for flag in ("human_annotation", "manual_label_correction", "pseudo_labels",
                     "ai_predictions_are_ground_truth", "training_authorized",
                     "experiments_executed", "novelty_cleared"):
            expected_flag = False
            if manifest.get(flag) is not expected_flag:
                errors.append(f"{code}:policy_flag_invalid:{flag}")
        if len(rows) != portfolio.get("records_per_topic_requested"):
            errors.append(f"{code}:record_count_differs_from_portfolio_request")
        ids = [r.get("record_id") for r in rows if isinstance(r, dict)]
        if len(ids) != len(rows) or len(set(ids)) != len(ids):
            errors.append(f"{code}:record_ids_missing_or_duplicated")
        split = manifest.get("frozen_split", {})
        if split.get("topic_code") != code or split.get("split_leakage_check") != "PASS":
            errors.append(f"{code}:frozen_split_status_invalid")
        split_ids = split.get("partition_record_ids", {})
        split_groups = split.get("partition_group_ids", {})
        partitions = ("train", "validation", "test")
        if set(split_ids) != set(partitions) or set(split_groups) != set(partitions):
            errors.append(f"{code}:partition_keys_invalid")
        else:
            id_sets = [set(split_ids[p]) for p in partitions]
            group_sets = [set(split_groups[p]) for p in partitions]
            if any(id_sets[i] & id_sets[j] for i in range(3) for j in range(i + 1, 3)):
                errors.append(f"{code}:record_split_leakage")
            if any(group_sets[i] & group_sets[j] for i in range(3) for j in range(i + 1, 3)):
                errors.append(f"{code}:group_split_leakage")
            if set.union(*id_sets) != set(ids):
                errors.append(f"{code}:split_record_coverage_mismatch")
            expected_counts = {p: len(split_ids[p]) for p in partitions}
            if split.get("partition_record_counts") != expected_counts:
                errors.append(f"{code}:split_partition_count_mismatch")
            valid_ids = all(isinstance(row, dict) and isinstance(row.get("record_id"), str) and row["record_id"] for row in rows)
            if not valid_ids:
                errors.append(f"{code}:record_ids_missing_or_invalid_for_fingerprint")
            else:
                canonical_rows = ("".join(json.dumps(row, sort_keys=True, separators=(",", ":"),
                                                      ensure_ascii=False, allow_nan=False) + "\n"
                                          for row in sorted(rows, key=lambda item: item["record_id"]))).encode("utf-8")
                if split.get("dataset_sha256") != _sha256(canonical_rows):
                    errors.append(f"{code}:frozen_dataset_fingerprint_mismatch")
        if manifest.get("training_authorized") is not False or manifest.get("experiments_executed") is not False:
            errors.append(f"{code}:topic_authorization_or_execution_flags_invalid")
        verified[code] = {
            "record_count": len(rows),
            "dataset_sha256": split.get("dataset_sha256"),
            "records_sha256": _sha256(records_bytes),
            "manifest_sha256": _sha256(manifest_bytes),
            "protocol": PROTOCOLS[code],
        }
    return {
        "status": "PASS" if len(verified) == 12 and not errors else "FAIL",
        "topics_verified": len(verified),
        "errors": errors,
        "verified_topics": verified,
        "scope": "Byte integrity, canonical topic coverage and split partition integrity; not scientific or physical validation.",
    }


def compile_section1_experiment_plan(portfolio_dir: str | Path, output_path: str | Path) -> dict[str, Any]:
    """Compile baseline and ablation specifications only after portfolio audit passes."""
    audit = audit_synthetic_portfolio(portfolio_dir)
    if audit["status"] != "PASS":
        raise ValueError("portfolio integrity audit failed: " + "; ".join(audit["errors"][:12]))
    topics: dict[str, Any] = {}
    for code in sorted(PROTOCOLS):
        protocol = PROTOCOLS[code]
        verified = audit["verified_topics"][code]
        plan_body = {
            "topic_code": code,
            "dataset_sha256": verified["dataset_sha256"],
            "protocol": protocol,
        }
        experiment_id = _sha256(_canonical(plan_body))[:16]
        topics[code] = {
            "product": protocol["product"],
            "experiment_id": experiment_id,
            "dataset_sha256": verified["dataset_sha256"],
            "record_count": verified["record_count"],
            "unit": protocol["unit"],
            "estimand": protocol["estimand"],
            "ground_truth": protocol["ground_truth"],
            "baseline_runs": [
                {"run_id": f"{code}-BASE-{i+1:02d}", "baseline": name, "status": "NOT_RUN"}
                for i, name in enumerate(protocol["baselines"])
            ],
            "ablation_runs": [
                {"run_id": f"{code}-ABL-{i+1:02d}", "factor": name, "status": "NOT_RUN"}
                for i, name in enumerate(protocol["ablations"])
            ],
            "metrics_to_report": protocol["metrics"],
            "prohibited_claims": protocol["prohibited_claims"],
            "results": None,
        }
    plan = {
        "schema_version": PLAN_SCHEMA,
        "portfolio_audit_status": audit["status"],
        "topic_count": len(topics),
        "product_count": len({v["product"] for v in topics.values()}),
        "planned_baseline_runs": sum(len(v["baseline_runs"]) for v in topics.values()),
        "planned_ablation_runs": sum(len(v["ablation_runs"]) for v in topics.values()),
        "topics": topics,
        "execution_status": "PLAN_COMPILED_NOT_RUN",
        "training_authorized": False,
        "hyperparameter_selection_authorized": False,
        "experiments_executed": False,
        "results_available": False,
        "novelty_cleared": False,
        "physical_validation_completed": False,
        "limitations": [
            "Run entries are specifications, not executed experiments or measured results.",
            "Each baseline requires a separately implemented, reviewed and tested evaluator before execution.",
            "Synthetic results, if later generated, establish performance only within declared simulator assumptions.",
            "No training or hyperparameter selection is authorized by this plan.",
        ],
    }
    raw = (json.dumps(plan, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode("utf-8")
    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(raw)
    return {
        "status": "PASS",
        "output_path": str(destination),
        "plan_sha256": _sha256(raw),
        "topic_count": len(topics),
        "product_count": plan["product_count"],
        "planned_baseline_runs": plan["planned_baseline_runs"],
        "planned_ablation_runs": plan["planned_ablation_runs"],
        "execution_status": plan["execution_status"],
        "experiments_executed": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit a Section 1 synthetic portfolio and compile its experiment plan.")
    parser.add_argument("--portfolio-dir", default="artifacts/section1_portfolio")
    parser.add_argument("--output", default="artifacts/section1_experiment_plan.json")
    args = parser.parse_args()
    result = compile_section1_experiment_plan(args.portfolio_dir, args.output)
    print(json.dumps(result, sort_keys=True, indent=2))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
