"""Synthetic-only H02 evaluation harness.

This is a transparent threshold baseline for testing pipeline wiring, not a
trained detector, calibrated model, clinical/fire-safety system, or real-world
performance estimate. Ground truth comes only from simulator scenario state.
"""
from __future__ import annotations

from typing import Any, Iterable, Mapping

from pui89_core.safety_supervisor import assess_sensor_set, decide_hazard

# Explicit illustrative thresholds; they are not validated physical alarm limits.
HAZARD_THRESHOLDS = {
    "smoke": 0.50,
    "temperature": 50.0,
    "microphone": 0.50,
}
SENSOR_RANGES = {
    "smoke": (0.0, 1.0),
    "temperature": (-20.0, 120.0),
    "microphone": (0.0, 1.0),
    "camera_visibility": (0.0, 1.0),
}


def evaluate_record(record: Mapping[str, Any], *, max_age_seconds: float = 5.0
                    ) -> dict[str, Any]:
    """Assess one synthetic record and return auditable decision evidence."""
    now = float(record["timestamp"])
    samples = dict(record["sensors"])
    camera = record.get("camera", {})
    samples["camera_visibility"] = {
        "value": camera.get("visibility"),
        "timestamp": camera.get("timestamp"),
    } if camera.get("visibility") is not None else None

    health = assess_sensor_set(
        samples, now=now, max_age_seconds=max_age_seconds, ranges=SENSOR_RANGES
    )
    positive_sources = [
        sensor_id for sensor_id, threshold in HAZARD_THRESHOLDS.items()
        if health.get(sensor_id, {}).get("status") == "HEALTHY"
        and health[sensor_id].get("value", float("-inf")) >= threshold
    ]
    hazard_supported: bool | None
    if positive_sources:
        hazard_supported = True
    else:
        hazard_supported = False

    decision = decide_hazard(
        hazard_supported=hazard_supported,
        source_sensor_ids=list(HAZARD_THRESHOLDS),
        sensor_health=health,
        minimum_healthy_sources=2,
    )
    return {
        "record_id": record["record_id"],
        "scenario": record["scenario"],
        "ground_truth_hazard": bool(record["ground_truth"]["hazard_present"]),
        "decision": decision["decision"],
        "reason": decision["reason"],
        "positive_evidence_sources": positive_sources,
        "sensor_health": health,
        "ground_truth_source": record["ground_truth"]["source"],
        "is_synthetic": bool(record["ground_truth"]["is_synthetic"]),
        "record_sha256": record["record_sha256"],
    }


def evaluate_records(records: Iterable[Mapping[str, Any]], *,
                     max_age_seconds: float = 5.0) -> dict[str, Any]:
    """Compute tri-state metrics, keeping abstentions visible."""
    rows = [evaluate_record(row, max_age_seconds=max_age_seconds) for row in records]
    if not rows:
        raise ValueError("at least one evaluation record is required")

    decided = [r for r in rows if r["decision"] != "UNKNOWN"]
    correct = sum(
        (r["decision"] == "HAZARD_SUPPORTED") == r["ground_truth_hazard"]
        for r in decided
    )
    tp = sum(r["decision"] == "HAZARD_SUPPORTED" and r["ground_truth_hazard"] for r in rows)
    fp = sum(r["decision"] == "HAZARD_SUPPORTED" and not r["ground_truth_hazard"] for r in rows)
    tn = sum(r["decision"] == "NO_HAZARD_SUPPORTED" and not r["ground_truth_hazard"] for r in rows)
    fn = sum(r["decision"] == "NO_HAZARD_SUPPORTED" and r["ground_truth_hazard"] for r in rows)
    unknown = sum(r["decision"] == "UNKNOWN" for r in rows)
    hazard_total = sum(r["ground_truth_hazard"] for r in rows)
    return {
        "records": rows,
        "summary": {
            "record_count": len(rows),
            "decided_count": len(decided),
            "unknown_count": unknown,
            "decision_coverage": len(decided) / len(rows),
            "selective_accuracy": correct / len(decided) if decided else None,
            "true_positive": tp,
            "false_positive": fp,
            "true_negative": tn,
            "false_negative": fn,
            "hazard_abstention_count": sum(
                r["decision"] == "UNKNOWN" and r["ground_truth_hazard"] for r in rows
            ),
            "hazard_miss_rate_among_all_hazards": (
                (fn + sum(r["decision"] == "UNKNOWN" and r["ground_truth_hazard"]
                          for r in rows)) / hazard_total if hazard_total else None
            ),
            "synthetic_only": all(r["is_synthetic"] for r in rows),
            "not_real_world_validation": True,
        },
    }
