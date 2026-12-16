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



def render_box_ppm(
    dimensions_mm: Mapping[str, float], *, width: int = 256, height: int = 256,
    azimuth_degrees: float = 35.0, elevation_degrees: float = 25.0,
) -> str:
    """Render a deterministic orthographic CAD box as an ASCII PPM image.

    This creates synthetic benchmark pixels only. It is not photorealistic and
    does not model lens distortion, material response, shadows or camera noise.
    """
    axes = ("x", "y", "z")
    if set(dimensions_mm) != set(axes):
        raise EvidenceError("dimensions_mm must contain exactly x, y, z")
    x, y, z = (_positive_number(dimensions_mm[a], f"dimension {a}") / 2.0 for a in axes)
    if (isinstance(width, bool) or isinstance(height, bool)
            or not isinstance(width, int) or not isinstance(height, int)
            or width < 32 or height < 32):
        raise EvidenceError("render width and height must be integers >= 32")
    azimuth = float(azimuth_degrees)
    elevation = float(elevation_degrees)
    az = math.radians(azimuth)
    el = math.radians(elevation)
    if not math.isfinite(az) or not math.isfinite(el) or abs(elevation) >= 89:
        raise EvidenceError("camera angles must be finite and elevation magnitude < 89 degrees")
    vertices = [
        (-x, -y, -z), (x, -y, -z), (x, y, -z), (-x, y, -z),
        (-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z),
    ]
    faces = [
        ((4, 5, 6, 7), (205, 205, 215), (0, 0, 1)),
        ((0, 1, 5, 4), (105, 145, 205), (0, -1, 0)),
        ((1, 2, 6, 5), (75, 110, 175), (1, 0, 0)),
        ((3, 7, 6, 2), (80, 120, 180), (0, 1, 0)),
        ((0, 4, 7, 3), (95, 130, 190), (-1, 0, 0)),
        ((0, 3, 2, 1), (65, 90, 145), (0, 0, -1)),
    ]
    camera_dir = (math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el))
    right = (-math.sin(az), math.cos(az), 0.0)
    up = (-math.sin(el) * math.cos(az), -math.sin(el) * math.sin(az), math.cos(el))

    def dot(a: Sequence[float], b: Sequence[float]) -> float:
        return sum(i * j for i, j in zip(a, b))

    projected = [(dot(v, right), dot(v, up)) for v in vertices]
    min_u, max_u = min(p[0] for p in projected), max(p[0] for p in projected)
    min_v, max_v = min(p[1] for p in projected), max(p[1] for p in projected)
    span_u, span_v = max(max_u - min_u, 1e-9), max(max_v - min_v, 1e-9)
    scale = min((width - 24) / span_u, (height - 24) / span_v)
    offset_x = (width - span_u * scale) / 2.0
    offset_y = (height - span_v * scale) / 2.0
    pixels = [[(248, 249, 251) for _ in range(width)] for _ in range(height)]
    visible_faces = []
    for indices, color, normal in faces:
        if dot(normal, camera_dir) > 1e-9:
            centroid = tuple(sum(vertices[i][j] for i in indices) / 4.0 for j in range(3))
            depth = dot(centroid, camera_dir)
            polygon = []
            for i in indices:
                u, v = projected[i]
                px = int(round(offset_x + (u - min_u) * scale))
                py = int(round(height - 1 - (offset_y + (v - min_v) * scale)))
                polygon.append((px, py))
            visible_faces.append((depth, polygon, color))
    for _, polygon, color in sorted(visible_faces, key=lambda item: item[0]):
        x0, x1 = max(0, min(p[0] for p in polygon)), min(width - 1, max(p[0] for p in polygon))
        y0, y1 = max(0, min(p[1] for p in polygon)), min(height - 1, max(p[1] for p in polygon))
        for py in range(y0, y1 + 1):
            for px in range(x0, x1 + 1):
                inside, j = False, len(polygon) - 1
                for i in range(len(polygon)):
                    xi, yi = polygon[i]
                    xj, yj = polygon[j]
                    if ((yi > py) != (yj > py)) and (px < (xj - xi) * (py - yi) / ((yj - yi) or 1e-12) + xi):
                        inside = not inside
                    j = i
                if inside:
                    pixels[py][px] = color
    lines = ["P3", f"{width} {height}", "255"]
    lines.extend(" ".join(str(channel) for rgb in row for channel in rgb) for row in pixels)
    return "\n".join(lines) + "\n"



def calibrate_planar_scale(
    *, known_length_mm: float, measured_pixels: float,
    known_length_uncertainty_mm: float = 0.0, pixel_uncertainty: float = 0.5,
) -> Dict[str, Any]:
    """Estimate mm/pixel from a traceable coplanar reference length.

    Assumes the reference and measured feature lie on the same plane and that
    lens distortion/perspective effects have already been controlled. This is
    not full intrinsic/extrinsic camera calibration.
    """
    length = _positive_number(known_length_mm, "known_length_mm")
    pixels = _positive_number(measured_pixels, "measured_pixels")
    length_u = _finite_number(known_length_uncertainty_mm, "known_length_uncertainty_mm", allow_zero=True)
    pixel_u = _finite_number(pixel_uncertainty, "pixel_uncertainty", allow_zero=True)
    scale = length / pixels
    relative_variance = (length_u / length) ** 2 + (pixel_u / pixels) ** 2
    uncertainty = scale * math.sqrt(relative_variance)
    return {
        "mm_per_pixel": scale,
        "standard_uncertainty_mm_per_pixel": uncertainty,
        "reference_length_mm": length,
        "reference_length_pixels": pixels,
        "assumption": "reference_and_target_are_coplanar_and_distortion_is_controlled",
        "status": "CALIBRATED_PLANAR_SCALE" if uncertainty > 0 else "SCALE_ESTIMATE_WITH_UNCERTAINTY_NOT_SPECIFIED",
        "not_full_camera_calibration": True,
    }


def measure_planar_span(
    *, measured_pixels: float, mm_per_pixel: float,
    scale_uncertainty_mm_per_pixel: float = 0.0, pixel_uncertainty: float = 0.5,
) -> Dict[str, Any]:
    """Convert an in-plane pixel span to a length with first-order uncertainty."""
    pixels = _positive_number(measured_pixels, "measured_pixels")
    scale = _positive_number(mm_per_pixel, "mm_per_pixel")
    scale_u = _finite_number(scale_uncertainty_mm_per_pixel, "scale_uncertainty_mm_per_pixel", allow_zero=True)
    pixel_u = _finite_number(pixel_uncertainty, "pixel_uncertainty", allow_zero=True)
    length = pixels * scale
    uncertainty = math.sqrt((pixels * scale_u) ** 2 + (scale * pixel_u) ** 2)
    return {
        "length_mm": length,
        "standard_uncertainty_mm": uncertainty,
        "approx_95pct_interval_mm": [max(0.0, length - 1.96 * uncertainty), length + 1.96 * uncertainty],
        "measurement_scope": "planar_in_image_only",
        "hidden_or_depth_axis": "UNKNOWN",
    }



PRODUCT_POLICIES = {
    "coconut_harvest_ai": {
        "allowed": {"synthetic_geometry", "visible_size_shape", "gripper_cutter_component_inspection"},
        "blocked": {"biological_maturity", "harvest_readiness", "cultivar_identity", "hidden_defect_confirmation"},
    },
    "pui89_sentinel": {
        "allowed": {"visible_robot_component_inspection", "synthetic_terrain_geometry"},
        "blocked": {"traversability_proof_from_single_image", "structural_integrity_confirmation", "hidden_terrain_geometry"},
    },
    "ai_home": {
        "allowed": {"identity_free_object_geometry", "visual_change_geometry"},
        "blocked": {"resident_identification", "sensitive_profiling", "safety_decision_from_reconstruction"},
    },
    "ai_nomad": {
        "allowed": {"visible_chassis_wheel_inspection", "synthetic_obstacle_geometry"},
        "blocked": {"autonomous_motion_authorization", "wheel_terrain_dynamics_proof"},
    },
    "pui89_ai_global_suv": {
        "allowed": {"visible_vehicle_component_inspection", "cad_deviation_research"},
        "blocked": {"safety_critical_part_release", "autonomous_vehicle_control"},
    },
    "ai_step_through_scooter": {
        "allowed": {"visible_scooter_component_inspection", "cad_deviation_research"},
        "blocked": {"safety_critical_part_release", "autonomous_vehicle_control"},
    },
}


def check_product_claim(product_id: str, claim_type: str) -> Dict[str, Any]:
    """Apply the six-product research boundary; never grants product approval."""
    policy = PRODUCT_POLICIES.get(product_id)
    if policy is None:
        return {"status": "BLOCKED", "reason": "unknown_product_id", "product_approval": False}
    if claim_type in policy["blocked"]:
        return {"status": "BLOCKED", "reason": "explicitly_out_of_scope_or_unsafe_claim", "product_approval": False}
    if claim_type in policy["allowed"]:
        return {"status": "RESEARCH_SCOPE_ALLOWED", "reason": "research_only_not_product_release", "product_approval": False}
    return {"status": "HOLD", "reason": "claim_type_not_in_allowlist", "product_approval": False}
