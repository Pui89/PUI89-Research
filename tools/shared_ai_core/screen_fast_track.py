"""Run fail-closed, parallel evidence-readiness screening for all PUI89 workstreams.

This checks manifest declarations and portfolio structure only. It does not verify
external licences, file bytes, SHA-256 values, privacy, labels, or scientific validity.
Those require independent evidence review before execution.
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Mapping
import sys

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.shared_ai_core.fast_track_coordinator import (
    REQUIRED_EXECUTION_GATES,
    build_packets,
)
DEFAULT_PORTFOLIO = ROOT / "tools" / "shared_ai_core" / "portfolio_12x6.json"
DEFAULT_MANIFEST = ROOT / "runs" / "pui89_fast_track" / "evidence_manifest.json"


def _screen_packet(packet: Any, manifest: Mapping[str, Any]) -> Dict[str, Any]:
    """Screen one packet; absent evidence always remains blocked."""
    records = manifest.get("workstreams", {})
    record = records.get(packet.workstream_id, {})
    approvals = record.get("approvals", {}) if isinstance(record, dict) else {}
    evidence_refs = record.get("evidence_refs", {}) if isinstance(record, dict) else {}

    gate_results = {}
    missing = []
    for gate in REQUIRED_EXECUTION_GATES:
        approved = approvals.get(gate) is True
        ref = evidence_refs.get(gate)
        supported = isinstance(ref, str) and bool(ref.strip())
        gate_results[gate] = {
            "declared_approved": approved,
            "evidence_reference_present": supported,
            "gate_satisfied_by_manifest": approved and supported,
        }
        if not (approved and supported):
            missing.append(gate)

    if packet.lane == "ADAPTATION_GATE":
        status = "ADAPTATION_REVIEW_REQUIRED"
    elif missing:
        status = "SCREENED_BLOCKED_MISSING_EVIDENCE"
    else:
        status = "MANIFEST_COMPLETE_REQUIRES_INDEPENDENT_VERIFICATION"

    return {
        "workstream_id": packet.workstream_id,
        "product": packet.product,
        "topic_id": packet.topic_id,
        "topic_title": packet.title,
        "applicability": packet.applicability,
        "lane": packet.lane,
        "status": status,
        "gate_results": gate_results,
        "missing_or_unsupported_gates": missing,
        "next_action": (
            "review_product_topic_adaptation" if packet.lane == "ADAPTATION_GATE"
            else "collect_and_independently_verify_gate_evidence" if missing
            else "independent_rights_privacy_hash_and_ground_truth_audit"
        ),
        "training_authorized": False,
        "dataset_download_authorized": False,
    }


def screen_portfolio(portfolio: Mapping[str, Any], manifest: Mapping[str, Any],
                     workers: int = 72) -> Dict[str, Any]:
    if not 1 <= workers <= 72:
        raise ValueError("workers must be between 1 and 72")
    if not isinstance(manifest, Mapping):
        raise ValueError("evidence manifest must be a JSON object")
    records = manifest.get("workstreams", {})
    if not isinstance(records, Mapping):
        raise ValueError("manifest workstreams must be a JSON object keyed by workstream ID")
    packets = build_packets(portfolio)
    results = []
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(_screen_packet, packet, manifest): packet for packet in packets}
        for future in as_completed(futures):
            results.append(future.result())
    results.sort(key=lambda item: item["workstream_id"])
    counts: Dict[str, int] = {}
    for item in results:
        counts[item["status"]] = counts.get(item["status"], 0) + 1
    return {
        "schema_version": "1.0",
        "mode": "PARALLEL_EVIDENCE_READINESS_SCREEN",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "products": 6,
        "topics": 12,
        "workstreams_screened": len(results),
        "workers_requested": workers,
        "status_counts": counts,
        "results": results,
        "evidence_boundary": (
            "Manifest declarations only. No external rights, file bytes, hashes, "
            "privacy, labels, model performance, or physical claims independently verified."
        ),
        "training_started": False,
        "dataset_download_started": False,
        "physical_validation_started": False,
    }


def write_atomic(path: Path, payload: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(payload, stream, ensure_ascii=False, indent=2, sort_keys=True)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    finally:
        if os.path.exists(temp_name):
            os.unlink(temp_name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--portfolio", type=Path, default=DEFAULT_PORTFOLIO)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--output", type=Path, default=Path("runs/pui89_fast_track/screening_report.json"))
    parser.add_argument("--workers", type=int, default=72)
    args = parser.parse_args()
    if args.manifest.exists():
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    else:
        manifest = {"workstreams": {}}
    portfolio = json.loads(args.portfolio.read_text(encoding="utf-8"))
    report = screen_portfolio(portfolio, manifest, args.workers)
    report["manifest_found"] = args.manifest.exists()
    write_atomic(args.output, report)
    print(json.dumps({
        "status": "SCREENING_COMPLETE",
        "workstreams_screened": report["workstreams_screened"],
        "status_counts": report["status_counts"],
        "workers": report["workers_requested"],
        "manifest_found": report["manifest_found"],
        "output": str(args.output),
        "training_started": False,
        "dataset_download_started": False,
        "physical_validation_started": False,
    }, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())