"""Dependency-free, synthetic-first utilities for PUI89 3D inspection research.

This module does not reconstruct real images. It creates CAD-derived synthetic
labels, evaluates supplied dimension estimates, and enforces evidence/abstention
rules. It is a research baseline, not a metrology instrument.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence

SCHEMA_VERSION = "pui89.single-image-3d.v0.1"
ALLOWED_SPLITS = {"train", "validation", "test"}


class EvidenceError(ValueError):
    """Raised when an input cannot support the requested evidence claim."""


def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256_json(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def _finite_number(value: Any, name: str, *, allow_zero: bool = False) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise EvidenceError(f"{name} must be a finite positive number")
    number = float(value)
    if not math.isfinite(number) or number < 0 or (number == 0 and not allow_zero):
        qualifier = "non-negative" if allow_zero else "positive"
        raise EvidenceError(f"{name} must be a finite {qualifier} number")
    return number


def _positive_number(value: Any, name: str) -> float:
    return _finite_number(value, name, allow_zero=False)


def generate_box_ground_truth(
    *, cad_id: str, family_id: str, dimensions_mm: Mapping[str, float],
    visible_axes: Sequence[str] = ("x", "y", "z"),
    split: str = "train", source_kind: str = "synthetic_cad",
) -> Dict[str, Any]:
    """Create deterministic labels from known parametric CAD box geometry.

    Labels are geometry-derived, never model predictions or manual annotations.
    visible_axes is synthetic camera visibility metadata, not inferred from an
    actual photograph. A hidden axis is deliberately not exposed as observable.
    """
    if not cad_id or not family_id:
        raise EvidenceError("cad_id and family_id are required")
    if split not in ALLOWED_SPLITS:
        raise EvidenceError("split must be train, validation, or test")
    if source_kind != "synthetic_cad":
        raise EvidenceError("this generator only accepts synthetic_cad ground truth")
    axes = ("x", "y", "z")
    if set(dimensions_mm) != set(axes):
        raise EvidenceError("dimensions_mm must contain exactly x, y, z")
    dims = {axis: _positive_number(dimensions_mm[axis], f"dimension {axis}") for axis in axes}
    visible = sorted(set(visible_axes))
    if not set(visible).issubset(set(axes)):
        raise EvidenceError("visible_axes may contain only x, y, z")
    truth = {
        "x": dims["x"], "y": dims["y"], "z": dims["z"],
        "volume_mm3": dims["x"] * dims["y"] * dims["z"],
        "surface_area_mm2": 2.0 * (dims["x"] * dims["y"] + dims["x"] * dims["z"] + dims["y"] * dims["z"]),
    }
    payload = {
        "schema_version": SCHEMA_VERSION,
        "sample_id": f"{cad_id}:{sha256_json({**dims, 'visible_axes': visible})[:12]}",
        "cad_id": cad_id,
        "cad_family_id": family_id,
        "split": split,
        "source_kind": source_kind,
        "units": "mm",
        "ground_truth_method": "analytic_parametric_cad_geometry",
        "dimensions_mm": truth,
        "visible_axes": visible,
        "occluded_axes": [axis for axis in axes if axis not in visible],
        "unknown_policy": "occluded_dimensions_are_not_observable_from_this_view",
    }
    payload["ground_truth_sha256"] = sha256_json(payload)
    return payload


def evaluate_dimensions(
    reference_mm: Mapping[str, float], prediction_mm: Mapping[str, Optional[float]],
    *, tolerance_mm: float, system_accepted: bool = False,
) -> Dict[str, Any]:
    """Evaluate only dimensions with both independent reference and prediction."""
    tolerance = _positive_number(tolerance_mm, "tolerance_mm")
    errors: Dict[str, float] = {}
    unknown: List[str] = []
    for key, ref in reference_mm.items():
        if key not in prediction_mm or prediction_mm[key] is None:
            unknown.append(key)
            continue
        r = _positive_number(ref, f"reference {key}")
        p = _positive_number(prediction_mm[key], f"prediction {key}")
        errors[key] = p - r
    if not errors:
        return {
            "status": "ABSTAIN", "reason": "no dimensions have both reference and prediction",
            "measured_dimensions": 0, "unknown_dimensions": sorted(unknown),
            "tolerance_mm": tolerance, "false_accept": None,
        }
    absolute = [abs(v) for v in errors.values()]
    bias = sum(errors.values()) / len(errors)
    mae = sum(absolute) / len(absolute)
    rmse = math.sqrt(sum(v * v for v in errors.values()) / len(errors))
    max_error = max(absolute)
    passed = max_error <= tolerance
    return {
        "status": "EVALUATED", "measured_dimensions": len(errors),
        "unknown_dimensions": sorted(unknown), "signed_errors_mm": errors,
        "mae_mm": mae, "rmse_mm": rmse, "signed_bias_mm": bias,
        "max_absolute_error_mm": max_error, "tolerance_mm": tolerance,
        "system_accepted": bool(system_accepted),
        "false_accept": bool(system_accepted and not passed),
        "within_tolerance": bool(passed),
        "decision_scope": "research_metric_only_not_product_release_authorization",
    }


def assess_image_evidence(
    *, blur_score: float, clipping_fraction: float, occlusion_fraction: float,
    calibrated_scale_mm_per_pixel: Optional[float],
    minimum_resolution_px: int = 128,
    image_width_px: int = 0, image_height_px: int = 0,
) -> Dict[str, Any]:
    """Conservative metadata gate; does not inspect pixels or infer dimensions."""
    blur = _finite_number(blur_score, "blur_score", allow_zero=True)
    clipping = float(clipping_fraction)
    occlusion = float(occlusion_fraction)
    if not (0 <= clipping <= 1 and 0 <= occlusion <= 1):
        raise EvidenceError("clipping_fraction and occlusion_fraction must be in [0, 1]")
    if isinstance(minimum_resolution_px, bool) or minimum_resolution_px <= 0:
        raise EvidenceError("minimum_resolution_px must be positive")
    reasons: List[str] = []
    if image_width_px < minimum_resolution_px or image_height_px < minimum_resolution_px:
        reasons.append("resolution_below_configured_minimum")
    if blur < 1.0:
        reasons.append("blur_score_below_conservative_threshold")
    if clipping > 0.10:
        reasons.append("excessive_clipping")
    if occlusion > 0.30:
        reasons.append("excessive_occlusion")
    scale_known = calibrated_scale_mm_per_pixel is not None
    if scale_known:
        _positive_number(calibrated_scale_mm_per_pixel, "calibrated_scale_mm_per_pixel")
    else:
        reasons.append("absolute_scale_not_calibrated")
    return {
        "status": "HOLD" if reasons else "CANDIDATE",
        "absolute_dimensions_supported": bool(scale_known and not reasons),
        "relative_geometry_only": not scale_known,
        "reasons": reasons,
        "note": "metadata-only gate; thresholds require task-specific validation",
    }


def audit_split_leakage(records: Iterable[Mapping[str, Any]]) -> Dict[str, Any]:
    """Detect duplicate IDs/hashes/groups crossing splits; does not prove no leakage."""
    rows = list(records)
    errors: List[str] = []
    seen_ids: Dict[str, str] = {}
    keys: Dict[str, Dict[str, set]] = {k: {} for k in ("sha256", "cad_family_id", "source_id")}
    for index, row in enumerate(rows):
        sid, split = row.get("sample_id"), row.get("split")
        if not isinstance(sid, str) or not sid:
            errors.append(f"row {index}: missing sample_id")
        elif sid in seen_ids:
            errors.append(f"duplicate sample_id: {sid}")
        else:
            seen_ids[sid] = str(split)
        if split not in ALLOWED_SPLITS:
            errors.append(f"row {index}: invalid split")
        for key in keys:
            value = row.get(key)
            if value:
                keys[key].setdefault(str(value), set()).add(str(split))
    leakage = []
    for key, values in keys.items():
        for value, splits in values.items():
            if len(splits) > 1:
                leakage.append({"field": key, "value": value, "splits": sorted(splits)})
    return {
        "status": "FAIL" if errors or leakage else "PASS",
        "records": len(rows), "errors": errors, "cross_split_leakage": leakage,
        "limitation": "does not inspect pixels or detect semantic near-duplicates; choose valid independent grouping keys",
    }


def reliability_report(predicted_error_bounds_mm: Sequence[float], actual_errors_mm: Sequence[float]) -> Dict[str, Any]:
    """Evaluate whether predicted absolute-error bounds cover observed errors."""
    if len(predicted_error_bounds_mm) != len(actual_errors_mm) or not actual_errors_mm:
        raise EvidenceError("predicted bounds and actual errors must have equal non-zero length")
    bounds = [_positive_number(v, "predicted_error_bound_mm") for v in predicted_error_bounds_mm]
    actual = [_finite_number(abs(v), "actual_absolute_error_mm", allow_zero=True) for v in actual_errors_mm]
    covered = [a <= b for a, b in zip(actual, bounds)]
    return {
        "n": len(actual), "empirical_bound_coverage": sum(covered) / len(covered),
        "mean_predicted_error_bound_mm": sum(bounds) / len(bounds),
        "mean_actual_absolute_error_mm": sum(actual) / len(actual),
        "undercovered_indices": [i for i, ok in enumerate(covered) if not ok],
        "note": "empirical coverage only; no statistical calibration claim without held-out data and interval method",
    }


def build_inspection_record(
    *, sample_id: str, image_sha256: str, source_rights_status: str,
    model_id: str, prediction_mm: Mapping[str, Optional[float]],
    calibrated_scale: bool, independent_reference_id: Optional[str] = None,
) -> Dict[str, Any]:
    """Create an auditable record; never converts a prediction into ground truth."""
    if len(image_sha256) != 64 or any(c not in "0123456789abcdef" for c in image_sha256.lower()):
        raise EvidenceError("image_sha256 must be a 64-character hexadecimal SHA-256")
    if source_rights_status != "APPROVED":
        raise EvidenceError("source rights must be explicitly APPROVED before inspection")
    if not sample_id or not model_id:
        raise EvidenceError("sample_id and model_id are required")
    has_reference = bool(independent_reference_id)
    return {
        "schema_version": SCHEMA_VERSION, "sample_id": sample_id,
        "image_sha256": image_sha256.lower(), "source_rights_status": source_rights_status,
        "model_id": model_id, "prediction_mm": dict(prediction_mm),
        "absolute_scale_calibrated": bool(calibrated_scale),
        "independent_reference_id": independent_reference_id,
        "ground_truth_status": "INDEPENDENT_REFERENCE_AVAILABLE" if has_reference else "NOT_AVAILABLE",
        "claim_status": "ELIGIBLE_FOR_METRIC_EVALUATION" if has_reference and calibrated_scale else "PREDICTION_ONLY_OR_RELATIVE_GEOMETRY",
        "human_annotation_used": False, "pseudo_labels_used": False,
        "safety_release_authorized": False,
    }
