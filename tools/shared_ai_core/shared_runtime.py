"""Zero-dependency shared runtime primitives for PUI89's 12-topic / 6-product portfolio.

Safety/evidence rule: utilities prepare and check experiments; they do not certify
models, physical sensors, edge hardware, or safety. Training/deployment are gated.
"""
from __future__ import annotations

import hashlib
import json
import math
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping, Sequence

POLICY_VERSION = "pui89-no-human-label-no-pseudo-label-v1"
FORBIDDEN_GT_SOURCES = {"human_annotation", "human_label", "pseudo_label", "model_prediction", "teacher_prediction"}
UNKNOWN = "UNKNOWN"

PRODUCTS = (
    "Coconut Harvest AI", "PUI89 Sentinel", "AI HOME",
    "AI NOMAD", "PUI89 AI Global SUV", "AI Step-Through Scooter",
)
TOPICS = {
    "C01": ("Coconut Harvest AI", "Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features"),
    "C02": ("Coconut Harvest AI", "Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization"),
    "S01": ("PUI89 Sentinel", "Automatic Terrain Perception and Uncertainty-Aware Traversability Assessment for Quadruped Inspection Robots"),
    "S02": ("PUI89 Sentinel", "Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection"),
    "H01": ("AI HOME", "Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas"),
    "H02": ("AI HOME", "Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions"),
    "N01": ("AI NOMAD", "Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant"),
    "N02": ("AI NOMAD", "Uncertainty-Aware Traversability and Mobility-Failure Prediction for Four-Wheel Outdoor Robots"),
    "V01": ("PUI89 AI Global SUV", "Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence"),
    "V02": ("PUI89 AI Global SUV", "ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings"),
    "M01": ("AI Step-Through Scooter", "Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment"),
    "M02": ("AI Step-Through Scooter", "Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers"),
}

def portfolio_matrix() -> dict[str, Any]:
    return {
        "schema_version": 1, "products": list(PRODUCTS),
        "topic_count": len(TOPICS), "workstream_count": len(TOPICS) * len(PRODUCTS),
        "topics": [{"topic_id": k, "primary_product": v[0], "title": v[1],
                    "status": "PROPOSED", "evidence_status": "NOT_YET_VERIFIED"}
                   for k, v in TOPICS.items()],
        "workstreams": [
            {"product": product, "topic_id": topic_id, "title": title,
             "applicability": "PRIMARY" if product == primary else "ADAPTATION_REVIEW_REQUIRED",
             "status": "PROPOSED", "evidence_status": "NOT_YET_VERIFIED"}
            for product in PRODUCTS for topic_id, (primary, title) in TOPICS.items()
        ],
        "policy": {"human_annotation": False, "pseudo_labels": False,
                   "ai_predictions_are_ground_truth": False, "unsupported_target": UNKNOWN,
                   "zero_cost_local_first": True},
    }

def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def validate_labels(rows: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
    errors, checked = [], 0
    for i, row in enumerate(rows):
        checked += 1
        source = str(row.get("ground_truth_source", "")).strip().lower()
        method = str(row.get("generation_method", "")).strip().lower()
        if source in FORBIDDEN_GT_SOURCES or any(x in method for x in FORBIDDEN_GT_SOURCES):
            errors.append(f"row_{i}: prohibited_ground_truth_source")
        if row.get("human_annotation") is not False:
            errors.append(f"row_{i}: human_annotation_must_be_false")
        if row.get("pseudo_label") is not False:
            errors.append(f"row_{i}: pseudo_label_must_be_false")
        if row.get("status") == UNKNOWN and row.get("value") not in (None, UNKNOWN):
            errors.append(f"row_{i}: UNKNOWN_must_not_carry_guessed_value")
        if row.get("status") not in ("KNOWN", UNKNOWN):
            errors.append(f"row_{i}: status_must_be_KNOWN_or_UNKNOWN")
        if row.get("status") == "KNOWN" and not source:
            errors.append(f"row_{i}: known_label_requires_traceable_source")
    return {"status": "PASS" if not errors else "FAIL", "rows_checked": checked,
            "errors": errors, "policy_version": POLICY_VERSION,
            "training_authorized": False}

def training_preflight(*, dataset_manifest: Path, model_card: Path | None,
                       topic_id: str, rights_approved: bool, privacy_approved: bool,
                       origin_control_approved: bool, split_approved: bool,
                       command: Sequence[str] | None = None) -> dict[str, Any]:
    """Build a training plan; deliberately never starts a training process."""
    blockers = []
    if topic_id not in TOPICS: blockers.append("unknown_topic_id")
    if not dataset_manifest.is_file(): blockers.append("dataset_manifest_missing")
    if model_card is None or not model_card.is_file(): blockers.append("model_card_missing")
    for ok, name in ((rights_approved, "file_level_rights_not_approved"),
                     (privacy_approved, "privacy_not_approved"),
                     (origin_control_approved, "origin_control_not_approved"),
                     (split_approved, "leakage_resistant_split_not_approved")):
        if not ok: blockers.append(name)
    return {"status": "READY_FOR_MANUAL_REVIEW" if not blockers else "BLOCKED",
            "topic_id": topic_id, "dataset_manifest": str(dataset_manifest),
            "model_card": str(model_card) if model_card else None,
            "planned_command": list(command or []), "blockers": blockers,
            "execution_started": False, "checkpoint_created": False,
            "training_authorized": False}

def lora_plan(*, base_model_id: str, base_model_hash: str | None,
              license_adaptation_allowed: bool, baseline_exists: bool,
              compute_available: bool, rank: int = 8, alpha: int = 16,
              target_modules: Sequence[str] = ()) -> dict[str, Any]:
    blockers = []
    if not base_model_id.strip(): blockers.append("base_model_id_missing")
    if not base_model_hash: blockers.append("base_model_hash_missing")
    if not license_adaptation_allowed: blockers.append("adaptation_rights_not_approved")
    if not baseline_exists: blockers.append("baseline_not_available")
    if not compute_available: blockers.append("compute_not_confirmed")
    if rank < 1 or alpha < 1: blockers.append("invalid_lora_hyperparameters")
    return {"status": "PLAN_ONLY" if not blockers else "BLOCKED",
            "method": "LoRA/PEFT", "base_model_id": base_model_id,
            "base_model_hash": base_model_hash, "rank": rank, "alpha": alpha,
            "target_modules": list(target_modules), "blockers": blockers,
            "training_started": False, "adapter_checkpoint": None}

def align_streams(streams: Mapping[str, Sequence[Mapping[str, Any]]],
                  *, timestamp_key: str = "timestamp_s", tolerance_s: float = 0.02) -> dict[str, Any]:
    """Nearest-neighbour timestamp alignment; no interpolation or fabricated samples."""
    if tolerance_s < 0: raise ValueError("tolerance_s must be non-negative")
    names = list(streams)
    if not names: return {"status": "EMPTY", "rows": [], "unmatched": {}}
    ordered = {n: sorted(streams[n], key=lambda x: float(x[timestamp_key])) for n in names}
    if any(any(float(ordered[n][i][timestamp_key]) > float(ordered[n][i+1][timestamp_key])
               for i in range(len(ordered[n])-1)) for n in names):
        raise ValueError("timestamps must be sortable numeric values")
    anchor = ordered[names[0]]
    rows, unmatched = [], {n: 0 for n in names}
    for a in anchor:
        t = float(a[timestamp_key]); row = {names[0]: a}; valid = True
        for name in names[1:]:
            candidates = ordered[name]
            best = min(candidates, key=lambda x: abs(float(x[timestamp_key])-t)) if candidates else None
            if best is None or abs(float(best[timestamp_key])-t) > tolerance_s:
                unmatched[name] += 1; valid = False
            else: row[name] = best
        if valid: row["aligned_timestamp_s"] = t; rows.append(row)
    return {"status": "PASS" if rows else "NO_ALIGNED_ROWS", "rows": rows,
            "unmatched": unmatched, "tolerance_s": tolerance_s,
            "interpolation": False}

def temporal_windows(rows: Sequence[Mapping[str, Any]], *, window_size: int,
                     stride: int = 1, sequence_key: str = "sequence_id") -> list[list[Mapping[str, Any]]]:
    if window_size < 1 or stride < 1: raise ValueError("window_size and stride must be positive")
    groups: dict[Any, list[Mapping[str, Any]]] = {}
    for row in rows: groups.setdefault(row.get(sequence_key, "default"), []).append(row)
    windows = []
    for group in groups.values():
        group = sorted(group, key=lambda x: float(x.get("timestamp_s", 0)))
        for start in range(0, max(0, len(group)-window_size+1), stride):
            windows.append(group[start:start+window_size])
    return windows

def robust_ood_score(sample: Sequence[float], reference: Sequence[Sequence[float]]) -> dict[str, Any]:
    """Dependency-free robust standardized distance; score is a screening signal, not probability."""
    if not reference or not sample: return {"status": "UNKNOWN", "score": None, "reason": "empty_reference_or_sample"}
    if any(len(row) != len(sample) for row in reference):
        return {"status": "UNKNOWN", "score": None, "reason": "dimension_mismatch"}
    scores = []
    for j, value in enumerate(sample):
        column = [float(row[j]) for row in reference]
        median = statistics.median(column)
        mad = statistics.median([abs(x-median) for x in column])
        scale = max(1.4826 * mad, 1e-9)
        scores.append(abs(float(value)-median)/scale)
    score = max(scores)
    return {"status": "SCREENED", "score": score, "per_dimension": scores,
            "method": "max_absolute_robust_z", "probability": None,
            "threshold": None, "decision": "REQUIRES_CALIBRATED_THRESHOLD"}

def edge_package_manifest(*, model_path: Path, target: str, runtime: str,
                          input_schema: str, output_schema: str) -> dict[str, Any]:
    blockers = []
    if not model_path.is_file(): blockers.append("model_artifact_missing")
    if not target.strip(): blockers.append("target_device_not_specified")
    if not runtime.strip(): blockers.append("runtime_not_specified")
    return {"status": "PACKAGE_PLAN_ONLY" if not blockers else "BLOCKED",
            "model_path": str(model_path), "model_sha256": sha256_file(model_path) if model_path.is_file() else None,
            "target": target, "runtime": runtime, "input_schema": input_schema,
            "output_schema": output_schema, "blockers": blockers,
            "deployed": False, "device_benchmark_recorded": False}

@dataclass(frozen=True)
class SafetyDecision:
    state: str
    permit_motion: bool
    reason: str
    requires_manual_reset: bool

def safety_interlock(*, sensors_healthy: bool, watchdog_healthy: bool,
                     emergency_stop: bool, within_operating_limits: bool,
                     command_valid: bool) -> SafetyDecision:
    """Pure local decision function. It does not actuate hardware or replace a safety PLC."""
    if emergency_stop:
        return SafetyDecision("EMERGENCY_STOP", False, "emergency_stop_asserted", True)
    if not sensors_healthy:
        return SafetyDecision("SAFE_STOP", False, "sensor_health_fault", True)
    if not watchdog_healthy:
        return SafetyDecision("SAFE_STOP", False, "watchdog_fault", True)
    if not within_operating_limits:
        return SafetyDecision("SAFE_STOP", False, "operating_limit_exceeded", True)
    if not command_valid:
        return SafetyDecision("SAFE_HOLD", False, "invalid_or_unverified_command", False)
    return SafetyDecision("PERMIT_REQUEST", False, "interlocks_clear_no_actuation_authorized", False)


def evaluate_classification(y_true: Sequence[str], y_pred: Sequence[str],
                            *, abstain_label: str = UNKNOWN) -> dict[str, Any]:
    """Deterministic metrics for supplied ground truth; abstentions count against coverage."""
    if len(y_true) != len(y_pred) or not y_true:
        return {"status": "BLOCKED", "reason": "empty_or_length_mismatch"}
    known = [(a, b) for a, b in zip(y_true, y_pred) if a != UNKNOWN]
    if not known:
        return {"status": "BLOCKED", "reason": "no_known_ground_truth"}
    correct = sum(a == b for a, b in known)
    answered = [(a, b) for a, b in known if b != abstain_label]
    classes = sorted({a for a, _ in known} | {b for _, b in answered})
    confusion = {a: {b: 0 for b in classes} for a in classes}
    for a, b in known:
        confusion.setdefault(a, {}).setdefault(b, 0)
        confusion[a][b] += 1
    per_class = {}
    for c in classes:
        tp = confusion.get(c, {}).get(c, 0)
        fp = sum(confusion.get(other, {}).get(c, 0) for other in classes if other != c)
        fn = sum(v for k, v in confusion.get(c, {}).items() if k != c)
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        per_class[c] = {"precision": precision, "recall": recall,
                        "f1": 2*precision*recall/(precision+recall) if precision+recall else 0.0}
    return {"status": "COMPUTED", "known_ground_truth_count": len(known),
            "unknown_ground_truth_count": len(y_true)-len(known),
            "coverage": len(answered)/len(known),
            "accuracy_including_abstentions": correct/len(known),
            "selective_accuracy": (sum(a == b for a,b in answered)/len(answered)) if answered else None,
            "per_class": per_class, "confusion_matrix": confusion,
            "independent_validation": False, "acceptance_criteria": "NOT_SET"}
