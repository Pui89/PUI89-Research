"""Generate an evidence-intake queue for all 72 PUI89 product-topic workstreams.

This creates requests/placeholders only. It does not discover, download, approve,
verify, label, train, or validate any dataset or product.
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Mapping

from tools.shared_ai_core.fast_track_coordinator import (
    REQUIRED_EXECUTION_GATES,
    build_packets,
)

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_PORTFOLIO = ROOT / "tools" / "shared_ai_core" / "portfolio_12x6.json"
DEFAULT_OUTPUT = ROOT / "runs" / "pui89_fast_track" / "evidence_intake_queue.json"

EVIDENCE_REQUESTS = {
    "rights_approved": {
        "required_artifacts": ["source_url_or_provider_record", "commercial_use_terms", "AI_training_terms", "license_review_record"],
        "rule": "Both commercial use and AI-training rights must be explicit; unclear terms remain HOLD.",
    },
    "provenance_verified": {
        "required_artifacts": ["dataset_name_and_version", "original_source", "collection_or_release_date", "acquisition_method"],
        "rule": "Trace every file to its original source; record transformations and redistribution chain.",
    },
    "privacy_screened": {
        "required_artifacts": ["personal_data_screening", "consent_or_legal_basis_if_applicable", "redaction_or_exclusion_decision"],
        "rule": "Minimize personal data; unresolved privacy risks remain HOLD.",
    },
    "dataset_hash_verified": {
        "required_artifacts": ["file_inventory", "sha256_per_file", "download_or_copy_verification_log"],
        "rule": "Hash actual files; a dataset registration or landing-page link is not file-level verification.",
    },
    "ground_truth_method_approved": {
        "required_artifacts": ["topic_specific_synthetic_or_physical_GT_spec", "deterministic_label_rules", "unknown_and_exclusion_policy", "validation_plan"],
        "rule": "Use simulator state, geometry, physics, sensor measurements or deterministic metadata only; no human annotation, manual correction or AI pseudo-labels.",
    },
}


def build_intake_queue(portfolio: Mapping[str, Any]) -> dict[str, Any]:
    packets = build_packets(portfolio)
    topics = {item["id"]: item for item in portfolio["topics"]}
    entries = []
    for packet in packets:
        topic = topics[packet.topic_id]
        entries.append({
            "workstream_id": packet.workstream_id,
            "product": packet.product,
            "topic_id": packet.topic_id,
            "topic_title": packet.title,
            "topic_owner_product": topic["product"],
            "applicability": packet.applicability,
            "lane": packet.lane,
            "scope": topic.get("scope", ""),
            "automatic_ground_truth_strategy": topic.get("automatic_ground_truth", ""),
            "scope_boundary": topic.get("scope_boundary", ""),
            "intake_status": (
                "ADAPTATION_REVIEW_REQUIRED" if packet.lane == "ADAPTATION_GATE"
                else "AWAITING_EVIDENCE_COLLECTION"
            ),
            "gates": {
                gate: {
                    "status": "NOT_REVIEWED",
                    "approval": False,
                    "evidence_refs": [],
                    **EVIDENCE_REQUESTS[gate],
                }
                for gate in REQUIRED_EXECUTION_GATES
            },
            "execution_authorized": False,
            "dataset_download_authorized": False,
            "training_authorized": False,
        })
    entries.sort(key=lambda item: item["workstream_id"])
    lane_counts = {}
    for item in entries:
        lane_counts[item["lane"]] = lane_counts.get(item["lane"], 0) + 1
    return {
        "schema_version": "1.0",
        "mode": "EVIDENCE_INTAKE_QUEUE_TEMPLATE",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "products": 6,
        "topics": 12,
        "workstreams": len(entries),
        "lane_counts": lane_counts,
        "required_execution_gates": list(REQUIRED_EXECUTION_GATES),
        "workstream_records": entries,
        "policy": {
            "zero_cost_only": True,
            "no_human_annotation": True,
            "no_manual_label_correction": True,
            "no_ai_pseudo_labels": True,
            "china_origin_media_data_allowed_if_rights_pass": True,
            "china_origin_or_controlled_hardware_models_compute_and_infrastructure_excluded": True,
            "missing_or_unclear_evidence_fails_closed": True,
        },
        "evidence_boundary": (
            "Template only. No datasets were discovered or downloaded; no rights, "
            "provenance, privacy, hashes or ground-truth methods were approved or verified."
        ),
        "dataset_download_started": False,
        "training_started": False,
        "physical_validation_started": False,
    }


def write_atomic(path: Path, payload: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline=None) as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write(chr(10))
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", type=Path, default=DEFAULT_PORTFOLIO)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    portfolio = json.loads(args.portfolio.read_text(encoding="utf-8"))
    queue = build_intake_queue(portfolio)
    write_atomic(args.output, queue)
    print(json.dumps({
        "status": "INTAKE_QUEUE_GENERATED",
        "workstreams": queue["workstreams"],
        "lane_counts": queue["lane_counts"],
        "output": str(args.output),
        "dataset_download_started": False,
        "training_started": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
