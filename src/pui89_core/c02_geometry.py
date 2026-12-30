"""Deterministic calibrated multi-view triangulation baseline for C02.

This is a transparent geometric reference, not a learned model or a validated
camera/fruit reconstruction system. It uses only the detections and calibration
declared in each synthetic record.
"""
from __future__ import annotations

import math
from typing import Any


def triangulate_multiview(inputs: dict[str, Any]) -> dict[str, float] | None:
    detections = inputs.get("projected_pixels")
    intrinsics = inputs.get("camera_intrinsics")
    offsets = inputs.get("camera_lateral_offsets_m")
    if not isinstance(detections, list) or not isinstance(intrinsics, dict) or not isinstance(offsets, list):
        return None
    usable = []
    for detection in detections:
        if not isinstance(detection, dict):
            continue
        view = detection.get("view_id")
        if not isinstance(view, int) or not 0 <= view < len(offsets):
            continue
        u, v = detection.get("u_px"), detection.get("v_px")
        offset = offsets[view]
        if not all(isinstance(q, (int, float)) and math.isfinite(float(q)) for q in (u, v, offset)):
            continue
        usable.append((float(offset), float(u), float(v)))
    if len(usable) < 2:
        return None
    fx, fy = intrinsics.get("fx_px"), intrinsics.get("fy_px")
    cx, cy = intrinsics.get("cx_px"), intrinsics.get("cy_px")
    if not all(isinstance(q, (int, float)) and math.isfinite(float(q)) for q in (fx, fy, cx, cy)):
        return None
    if fx <= 0 or fy <= 0:
        return None

    mean_offset = sum(q[0] for q in usable) / len(usable)
    mean_u = sum(q[1] - cx for q in usable) / len(usable)
    denominator = sum((q[0] - mean_offset) ** 2 for q in usable)
    if denominator <= 1e-12:
        return None
    slope = sum((q[0] - mean_offset) * ((q[1] - cx) - mean_u) for q in usable) / denominator
    if slope >= -1e-9:
        return None
    z = -float(fx) / slope
    if not math.isfinite(z) or z <= 0:
        return None
    intercept = mean_u - slope * mean_offset
    x = intercept * z / float(fx)
    y = (sum(q[2] - cy for q in usable) / len(usable)) * z / float(fy)
    predicted = [(float(fx) * (x - q[0]) / z + float(cx),
                  float(fy) * y / z + float(cy)) for q in usable]
    residual_sq = []
    for observed, estimate in zip(usable, predicted):
        residual_sq.extend(((observed[1] - estimate[0]) ** 2,
                            (observed[2] - estimate[1]) ** 2))
    reprojection_rmse = math.sqrt(sum(residual_sq) / len(residual_sq))
    return {
        "x_m": x,
        "y_m": y,
        "z_m": z,
        "reprojection_rmse_px": reprojection_rmse,
        "views_used": float(len(usable)),
    }


def evaluate_c02_geometry(rows: list[dict[str, Any]]) -> dict[str, Any]:
    """Evaluate valid 3D scenes and report abstention on invalid scenes."""
    valid_errors: list[float] = []
    range_errors: list[float] = []
    reprojection_errors: list[float] = []
    invalid_total = 0
    invalid_abstained = 0
    invalid_false_accepts = 0
    for row in rows:
        gt = row.get("ground_truth", {}).get("value") or {}
        estimate = triangulate_multiview(row.get("inputs", {}))
        if gt.get("localization_valid") is True:
            if estimate is None:
                continue
            truth = gt.get("center_camera_m")
            if not isinstance(truth, list) or len(truth) != 3:
                continue
            error = math.sqrt(sum((estimate[k] - float(truth[i])) ** 2
                                  for i, k in enumerate(("x_m", "y_m", "z_m"))))
            valid_errors.append(error)
            true_range = float(gt.get("range_m"))
            estimated_range = math.sqrt(estimate["x_m"] ** 2 + estimate["y_m"] ** 2 + estimate["z_m"] ** 2)
            range_errors.append(abs(estimated_range - true_range))
            reprojection_errors.append(estimate["reprojection_rmse_px"])
        else:
            invalid_total += 1
            if estimate is None:
                invalid_abstained += 1
            else:
                invalid_false_accepts += 1
    n = len(valid_errors)
    return {
        "status": "SCORED_SYNTHETIC_GEOMETRIC_HOLDOUT" if n else "NO_VALID_GEOMETRY_HOLDOUT",
        "valid_3d_scenes_scored": n,
        "xyz_rmse_m": math.sqrt(sum(e * e for e in valid_errors) / n) if n else None,
        "xyz_median_error_m": sorted(valid_errors)[n // 2] if n else None,
        "range_mae_m": sum(range_errors) / n if n else None,
        "reprojection_rmse_px": math.sqrt(sum(e * e for e in reprojection_errors) / n) if n else None,
        "invalid_localization_scenes": invalid_total,
        "invalid_scene_abstention_rate": invalid_abstained / invalid_total if invalid_total else None,
        "invalid_scene_false_accept_rate": invalid_false_accepts / invalid_total if invalid_total else None,
        "method": "least_squares_calibrated_lateral_multiview_pinhole_triangulation",
        "scope_warning": "Synthetic geometry baseline only; no rendered fruit scenes, camera calibration uncertainty, occlusion segmentation, or physical validation.",
    }
