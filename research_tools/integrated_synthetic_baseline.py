#!/usr/bin/env python3
"""Leakage-aware classical baseline for the integrated PUI89 synthetic schema.

For most topics, UNKNOWN task labels are excluded from supervised scoring. H02 is a
deliberate exception: simulator-only latent hazard truth is a separate binary target
used across KNOWN and UNKNOWN evidence states; operational evidence-state coverage
is reported separately. Simulator/latent/true-state fields are excluded from inputs.
"""
from __future__ import annotations
import argparse, hashlib, json, math, time, sys, random
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from research_tools.statistical_evaluation import bootstrap_mean_ci, calibration_metrics, confusion_matrix, per_class_metrics, regression_metrics

TARGET_FIELDS = {
    "C01": None, "C02": "localization_valid", "S01": None,
    "S02": None, "H01": None, "H02": None,
    "N01": "event_type", "N02": "degradation_state", "V01": "hazard_state",
    "V02": "risk_state", "M01": "hazard_state", "M02": "anomaly",
}
FORBIDDEN_FEATURE_TOKENS = (
    "simulator", "latent", "ground_truth", "true_", "target_center",
    "target_geometry", "cooling_degradation_injected", "event_state",
    "event_timestamp", "scene_water_depth", "scene_friction",
    "scene_current", "scene_visibility", "robot_component_simulator",
    "terrain_component_simulator", "appearance_score", "robot_anomaly_amplitude",
    "degradation_severity", "fan_efficiency_factor", "airflow_factor", "sensitive_action_visible",
    "identity_features_required", "camera_in_private_zone", "raw_identity_data_collected", "_true",
)
FORBIDDEN_LABEL_FLAGS = ("human_annotation", "pseudo_label", "ai_prediction_used_as_ground_truth")
EXPECTED_TOPICS = set(TARGET_FIELDS)

def _flatten(value, prefix=""):
    out = {}
    if isinstance(value, bool):
        out[prefix] = float(value)
    elif isinstance(value, (int, float)) and math.isfinite(float(value)):
        out[prefix] = float(value)
    elif isinstance(value, str):
        out[prefix] = value
    elif isinstance(value, dict):
        for key in sorted(value):
            name = f"{prefix}.{key}" if prefix else str(key)
            out.update(_flatten(value[key], name))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            out.update(_flatten(item, f"{prefix}[{index}]"))
    return out

def _features(row):
    flat = _flatten(row.get("inputs", {}))
    return {key: value for key, value in flat.items()
            if not any(token in key.lower() for token in FORBIDDEN_FEATURE_TOKENS)}

def _label(row, topic):
    gt = row.get("ground_truth", {})
    if not isinstance(gt, dict):
        return None
    # H02's previous supervised target was gt.value (KNOWN/UNKNOWN evidence
    # state), which is deterministically derived from the same observed flags
    # supplied as inputs. That makes a 100% classifier score a rule-recovery
    # result, not hazard-detection evidence. Use simulator latent hazard truth
    # as evaluation/training ground truth for the separate hazard-prediction
    # task; it is nested under ground_truth.evaluation_reference and never in
    # inputs, so _features() cannot expose it to the model.
    if topic == "H02":
        evaluation = gt.get("evaluation_reference", {})
        latent = evaluation.get("latent_hazard_present") if isinstance(evaluation, dict) else None
        if isinstance(latent, bool):
            return "hazard_present" if latent else "no_hazard"
        return None
    if gt.get("status") != "KNOWN":
        return None
    value = gt.get("value")
    if topic == "S02":
        if not isinstance(value, dict):
            return None
        source_classes = value.get("source_classes_present", [])
        if not isinstance(source_classes, list):
            return None
        return "robot_anomaly_present" if "robot_anomaly" in source_classes else "no_robot_anomaly"
    field = TARGET_FIELDS[topic]
    if field is None:
        return value if isinstance(value, (str, int, float, bool)) else None
    if not isinstance(value, dict) or field not in value:
        return None
    selected = value[field]
    return selected if isinstance(selected, (str, int, float, bool)) else None

def _load_and_verify(root: Path):
    manifest_path = root / "manifest.json"
    if not manifest_path.is_file():
        raise ValueError("manifest.json is missing")
    raw_manifest = manifest_path.read_bytes()
    manifest = json.loads(raw_manifest)
    if manifest.get("training_authorized") is not False:
        raise ValueError("unexpected manifest training gate; expected false for synthetic-only data")
    topics = manifest.get("topics")
    if not isinstance(topics, dict) or set(topics) != EXPECTED_TOPICS:
        raise ValueError("manifest must contain exactly the canonical C01-M02 topic set")
    rows_by_topic = {}
    for topic in sorted(EXPECTED_TOPICS):
        meta = topics[topic]
        relative = Path(meta.get("path", ""))
        if not meta.get("path") or relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"{topic}: unsafe or missing manifest path")
        path = root / relative
        if not path.is_file():
            raise ValueError(f"{topic}: dataset file is missing")
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != meta.get("sha256_jsonl"):
            raise ValueError(f"{topic}: SHA-256 mismatch")
        rows = [json.loads(line) for line in raw.decode("utf-8").splitlines() if line.strip()]
        if len(rows) != meta.get("record_count"):
            raise ValueError(f"{topic}: record count mismatch")
        for index, row in enumerate(rows):
            if row.get("topic_code") != topic or row.get("data_class") != "SYNTHETIC":
                raise ValueError(f"{topic}: row {index} has invalid topic or evidence class")
            gt = row.get("ground_truth", {})
            if not isinstance(gt, dict):
                raise ValueError(f"{topic}: row {index} has invalid ground truth schema")
            if any(gt.get(flag) is not False for flag in FORBIDDEN_LABEL_FLAGS):
                raise ValueError(f"{topic}: forbidden label provenance in row {index}")
            if gt.get("status") == "UNKNOWN" and gt.get("value") is not None:
                raise ValueError(f"{topic}: UNKNOWN label must have null value")
            if gt.get("status") not in ("KNOWN", "UNKNOWN"):
                raise ValueError(f"{topic}: invalid ground-truth status")
        rows_by_topic[topic] = rows
    return manifest, hashlib.sha256(raw_manifest).hexdigest(), rows_by_topic

def _encode(train_rows, test_rows):
    train_maps = [_features(row) for row in train_rows]
    test_maps = [_features(row) for row in test_rows]
    keys = sorted(set().union(*(item.keys() for item in train_maps)))
    if not keys:
        raise ValueError("no non-leaking model input features available")
    numeric, categorical = [], {}
    for key in keys:
        values = [item[key] for item in train_maps if key in item]
        if values and all(isinstance(value, (int, float)) for value in values):
            numeric.append(key)
        else:
            categorical[key] = sorted({str(value) for value in values})
    columns = list(numeric)
    for key, values in categorical.items():
        columns.extend(f"{key}=={value}" for value in values)
    def encode(maps):
        result = []
        for item in maps:
            vector = [float(item.get(key, 0.0)) for key in numeric]
            for key, values in categorical.items():
                current = str(item[key]) if key in item else None
                vector.extend(1.0 if current == value else 0.0 for value in values)
            result.append(vector)
        return result
    return encode(train_maps), encode(test_maps), columns

def _gaussian_nb_predict(x_train, y_train, x_test, classes):
    """Dependency-free Gaussian Naive Bayes baseline over train-fitted features."""
    dimension = len(x_train[0])
    parameters = {}
    for label in classes:
        vectors = [vector for vector, actual in zip(x_train, y_train) if actual == label]
        means = [sum(v[j] for v in vectors) / len(vectors) for j in range(dimension)]
        variances = []
        for j, mean in enumerate(means):
            variance = sum((v[j] - mean) ** 2 for v in vectors) / len(vectors)
            variances.append(max(variance, 1e-9))
        parameters[label] = (means, variances, math.log(len(vectors) / len(y_train)))
    predictions = []
    for vector in x_test:
        scores = {}
        for label in classes:
            means, variances, log_prior = parameters[label]
            score = log_prior
            for value, mean, variance in zip(vector, means, variances):
                score -= 0.5 * (math.log(2 * math.pi * variance) + ((value - mean) ** 2 / variance))
            scores[label] = score
        predictions.append(max(classes, key=lambda label: (scores[label], str(label))))
    return predictions


def _triangulate_c02(inputs):
    """Least-squares 3D reconstruction from calibrated lateral multi-view pinhole observations."""
    intrinsics = inputs["camera_intrinsics"]
    fx, fy = float(intrinsics["fx_px"]), float(intrinsics["fy_px"])
    cx, cy = float(intrinsics["cx_px"]), float(intrinsics["cy_px"])
    offsets = inputs["camera_lateral_offsets_m"]
    observations = []
    for pixel in inputs["projected_pixels"]:
        if pixel.get("occluded"):
            continue
        view_id = int(pixel["view_id"])
        if not 0 <= view_id < len(offsets):
            continue
        ray_x = (float(pixel["u_px"]) - cx) / fx
        ray_y = (float(pixel["v_px"]) - cy) / fy
        observations.append((ray_x, ray_y, float(offsets[view_id])))
    n = len(observations)
    if n < 2:
        return None
    sum_rx = sum(item[0] for item in observations)
    sum_rx2 = sum(item[0] ** 2 for item in observations)
    sum_offset = sum(item[2] for item in observations)
    sum_rx_offset = sum(item[0] * item[2] for item in observations)
    determinant = n * sum_rx2 - sum_rx ** 2
    if abs(determinant) < 1e-12:
        return None
    x = (sum_offset * sum_rx2 - sum_rx * sum_rx_offset) / determinant
    z = (-n * sum_rx_offset + sum_rx * sum_offset) / determinant
    if not math.isfinite(z) or z <= 0:
        return None
    y = z * sum(item[1] for item in observations) / n
    return [x, y, z]


def _c02_reprojection_rmse(inputs, xyz):
    intrinsics = inputs["camera_intrinsics"]
    fx, fy = float(intrinsics["fx_px"]), float(intrinsics["fy_px"])
    cx, cy = float(intrinsics["cx_px"]), float(intrinsics["cy_px"])
    offsets = inputs["camera_lateral_offsets_m"]
    residuals = []
    for pixel in inputs["projected_pixels"]:
        if pixel.get("occluded"):
            continue
        offset = float(offsets[int(pixel["view_id"])])
        predicted_u = fx * (xyz[0] - offset) / xyz[2] + cx
        predicted_v = fy * xyz[1] / xyz[2] + cy
        residuals.extend((float(pixel["u_px"]) - predicted_u, float(pixel["v_px"]) - predicted_v))
    return math.sqrt(sum(value * value for value in residuals) / len(residuals)) if residuals else None


def _c02_monte_carlo_uncertainty(inputs, record_id, draws=64):
    sigma = float(inputs.get("projection_noise_sigma_px", 0.35))
    rng_seed = int(hashlib.sha256(str(record_id).encode()).hexdigest()[:8], 16)
    rng = random.Random(rng_seed)
    estimates = []
    for _ in range(draws):
        perturbed = dict(inputs)
        pixels = []
        for pixel in inputs["projected_pixels"]:
            item = dict(pixel)
            if not item.get("occluded"):
                item["u_px"] = float(item["u_px"]) + rng.gauss(0.0, sigma)
                item["v_px"] = float(item["v_px"]) + rng.gauss(0.0, sigma)
            pixels.append(item)
        perturbed["projected_pixels"] = pixels
        estimate = _triangulate_c02(perturbed)
        if estimate is not None:
            estimates.append(estimate)
    if len(estimates) < max(20, draws // 2):
        return None
    center = [sum(point[i] for point in estimates) / len(estimates) for i in range(3)]
    radii = sorted(math.dist(point, center) for point in estimates)
    ranges = sorted(math.sqrt(sum(value * value for value in point)) for point in estimates)
    q025 = ranges[max(0, math.ceil(.025 * len(ranges)) - 1)]
    q975 = ranges[min(len(ranges) - 1, math.ceil(.975 * len(ranges)) - 1)]
    return {
        "position_radius_95_m": radii[min(len(radii) - 1, math.ceil(.95 * len(radii)) - 1)],
        "range_interval_95_m": [q025, q975],
        "range_interval_width_m": q975 - q025,
        "draws_used": len(estimates)
    }


def _c02_coverage(rows, scale):
    position_hits, range_hits, radii, widths = [], [], [], []
    group_hits = defaultdict(list)
    for row in rows:
        estimate = _triangulate_c02(row["inputs"])
        uncertainty = _c02_monte_carlo_uncertainty(row["inputs"], row["record_id"])
        if estimate is None or uncertainty is None:
            continue
        truth = [float(v) for v in row["ground_truth"]["value"]["center_camera_m"]]
        true_range = float(row["ground_truth"]["value"]["range_m"])
        position_hit = float(math.dist(estimate, truth) <= uncertainty["position_radius_95_m"] * scale)
        low, high = uncertainty["range_interval_95_m"]
        midpoint = (low + high) / 2
        halfwidth = (high - low) * scale / 2
        range_hit = float(midpoint - halfwidth <= true_range <= midpoint + halfwidth)
        position_hits.append(position_hit)
        range_hits.append(range_hit)
        radii.append(uncertainty["position_radius_95_m"] * scale)
        widths.append(uncertainty["range_interval_width_m"] * scale)
        group_hits[row["scenario_group_id"]].append(position_hit)
    return {
        "position_coverage": sum(position_hits) / len(position_hits) if position_hits else None,
        "range_coverage": sum(range_hits) / len(range_hits) if range_hits else None,
        "mean_position_radius_95_m": sum(radii) / len(radii) if radii else None,
        "mean_range_interval_width_95_m": sum(widths) / len(widths) if widths else None,
        "n": len(position_hits),
        "group_position_coverage": [sum(values) / len(values) for values in group_hits.values()]
    }


def _c02_stress_evidence(test_rows, baseline_mean_error):
    rng_groups = defaultdict(list)
    for row in test_rows:
        visible_ids = tuple(sorted(pixel["view_id"] for pixel in row["inputs"]["projected_pixels"]
                                   if not pixel.get("occluded")))
        rng_groups[visible_ids].append(row)
    shuffled_source = {}
    for visible_ids, group in rng_groups.items():
        if len(group) > 1:
            for index, row in enumerate(group):
                shuffled_source[row["record_id"]] = group[(index + 1) % len(group)]["inputs"]["projected_pixels"]
    negative_errors = []
    leave_one_view_errors = []
    noise_errors = {0.35: [], 0.7: []}
    shifted_errors = []
    for row in test_rows:
        truth = [float(v) for v in row["ground_truth"]["value"]["center_camera_m"]]
        inputs = row["inputs"]
        base_ids = [pixel["view_id"] for pixel in inputs["projected_pixels"] if not pixel.get("occluded")]
        if len(base_ids) >= 3:
            for drop_id in base_ids:
                reduced = dict(inputs)
                reduced["projected_pixels"] = [
                    dict(pixel, occluded=True) if pixel["view_id"] == drop_id else dict(pixel)
                    for pixel in inputs["projected_pixels"]
                ]
                estimate = _triangulate_c02(reduced)
                if estimate is not None:
                    leave_one_view_errors.append(math.dist(estimate, truth))
        for sigma in noise_errors:
            rng = random.Random(int(hashlib.sha256(f"{row['record_id']}:{sigma}".encode()).hexdigest()[:8], 16))
            perturbed = dict(inputs)
            pixels = []
            for pixel in inputs["projected_pixels"]:
                item = dict(pixel)
                if not item.get("occluded"):
                    item["u_px"] += rng.gauss(0.0, sigma)
                    item["v_px"] += rng.gauss(0.0, sigma)
                pixels.append(item)
            perturbed["projected_pixels"] = pixels
            estimate = _triangulate_c02(perturbed)
            if estimate is not None:
                noise_errors[sigma].append(math.dist(estimate, truth))
        shifted = dict(inputs)
        shifted["projected_pixels"] = [
            dict(pixel, u_px=float(pixel["u_px"]) + 1.0, v_px=float(pixel["v_px"]) - 1.0)
            if not pixel.get("occluded") else dict(pixel)
            for pixel in inputs["projected_pixels"]
        ]
        estimate = _triangulate_c02(shifted)
        if estimate is not None:
            shifted_errors.append(math.dist(estimate, truth))
        source_pixels = shuffled_source.get(row["record_id"])
        if source_pixels is not None:
            shuffled = dict(inputs)
            source_by_view = {pixel["view_id"]: pixel for pixel in source_pixels if not pixel.get("occluded")}
            shuffled["projected_pixels"] = [
                dict(pixel, u_px=source_by_view[pixel["view_id"]]["u_px"],
                     v_px=source_by_view[pixel["view_id"]]["v_px"])
                if not pixel.get("occluded") and pixel["view_id"] in source_by_view else dict(pixel)
                for pixel in inputs["projected_pixels"]
            ]
            estimate = _triangulate_c02(shuffled)
            if estimate is not None:
                negative_errors.append(math.dist(estimate, truth))
    mean_negative = sum(negative_errors) / len(negative_errors) if negative_errors else None
    return {
        "ablation": {
            "method": "leave_one_camera_view_out",
            "results": {
                "mean_position_error_after_dropping_one_view_m": (
                    sum(leave_one_view_errors) / len(leave_one_view_errors) if leave_one_view_errors else None
                ),
                "n_leave_one_view_evaluations": len(leave_one_view_errors)
            }
        },
        "negative_control": {
            "method": "cross_record_pixel_correspondence_permutation_within_matching_view_masks",
            "mean_position_error_m": mean_negative,
            "baseline_multiview_position_error_m": baseline_mean_error,
            "n": len(negative_errors),
            "status": "PASS" if mean_negative is not None and mean_negative > baseline_mean_error * 1.10 else "HOLD"
        },
        "robustness_and_shift": {
            "method": "pixel_noise_and_systematic_projection_shift",
            "results": {
                "leave_one_camera_view_out": {
                    "mean_position_error_m": sum(leave_one_view_errors) / len(leave_one_view_errors)
                    if leave_one_view_errors else None
                },
                "pixel_noise_sigma_0_35": {
                    "mean_position_error_m": sum(noise_errors[0.35]) / len(noise_errors[0.35])
                    if noise_errors[0.35] else None
                },
                "pixel_noise_sigma_0_70": {
                    "mean_position_error_m": sum(noise_errors[0.7]) / len(noise_errors[0.7])
                    if noise_errors[0.7] else None
                },
                "systematic_pixel_shift_plus_minus_1": {
                    "mean_position_error_m": sum(shifted_errors) / len(shifted_errors)
                    if shifted_errors else None
                }
            },
            "interpretation": "Synthetic projection perturbation stress only; not physical camera robustness."
        }
    }


def _select_c02_validation_scale(validation_coverage_by_scale, target=0.95):
    """Choose the smallest scale that attains nominal coverage on validation data.

    Selecting the nearest observed coverage can under-calibrate when the closest
    grid point is below target. If no scale reaches target, fail closed.
    """
    eligible = [
        float(scale) for scale, coverage in validation_coverage_by_scale.items()
        if coverage is not None and math.isfinite(float(coverage)) and float(coverage) >= target
    ]
    return min(eligible) if eligible else None


def _score_c02(rows):
    groups = defaultdict(set)
    for row in rows:
        group_id, split = row.get("scenario_group_id"), row.get("split")
        if not isinstance(group_id, str) or split not in ("train", "validation", "test"):
            raise ValueError("C02: missing scenario group or invalid split")
        groups[group_id].add(split)
    if any(len(splits) != 1 for splits in groups.values()):
        raise ValueError("C02: scenario-group split leakage")
    known = [row for row in rows if row.get("ground_truth", {}).get("status") == "KNOWN"
             and isinstance(row.get("ground_truth", {}).get("value"), dict)]
    train = [row for row in known if row.get("split") == "train"]
    validation = [row for row in known if row.get("split") == "validation"]
    test = [row for row in known if row.get("split") == "test"]
    unknown = sum(row.get("ground_truth", {}).get("status") == "UNKNOWN" for row in rows)
    if not train or not test:
        return {"status": "NOT_EVALUABLE", "reason": "no known train/test 3D geometry",
                "train_known_records": len(train), "test_known_records": len(test), "unknown_records": unknown}
    train_ranges = [float(row["ground_truth"]["value"]["range_m"]) for row in train]
    train_ranges.sort()
    median_range = train_ranges[len(train_ranges) // 2]
    per_record, group_rows = [], defaultdict(list)
    for row in test:
        estimate = _triangulate_c02(row["inputs"])
        if estimate is None:
            continue
        truth = [float(v) for v in row["ground_truth"]["value"]["center_camera_m"]]
        error = math.dist(estimate, truth)
        baseline = [0.0, 0.0, median_range]
        baseline_error = math.dist(baseline, truth)
        axis_errors = [abs(estimate[i] - truth[i]) for i in range(3)]
        reprojection = _c02_reprojection_rmse(row["inputs"], estimate)
        item = {"group": row["scenario_group_id"], "position_error_m": error,
                "baseline_position_error_m": baseline_error, "axis_errors_m": axis_errors,
                "range_error_m": abs(math.sqrt(sum(v * v for v in estimate)) -
                                     float(row["ground_truth"]["value"]["range_m"])),
                "reprojection_rmse_px": reprojection}
        per_record.append(item)
        group_rows[item["group"]].append(item)
    if not per_record:
        return {"status": "NOT_EVALUABLE", "reason": "no valid multi-view triangulations",
                "train_known_records": len(train), "test_known_records": len(test), "unknown_records": unknown}
    group_errors = [sum(x["position_error_m"] for x in values) / len(values)
                    for values in group_rows.values()]
    group_baseline = [sum(x["baseline_position_error_m"] for x in values) / len(values)
                      for values in group_rows.values()]
    group_improvement = [b - e for b, e in zip(group_baseline, group_errors)]
    enough_groups = len(group_rows) >= 20
    error_ci = bootstrap_mean_ci(group_errors, seed=8901, replicates=5000) if enough_groups else None
    improvement_ci = bootstrap_mean_ci(group_improvement, seed=8902, replicates=5000) if enough_groups else None
    validation_uncertainty = _c02_coverage(validation, 1.0)
    scale_grid = (0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0, 4.0)
    fitted_scale = None
    validation_coverage_by_scale = {}
    if validation_uncertainty["n"] >= 20:
        for scale in scale_grid:
            coverage = _c02_coverage(validation, scale)["position_coverage"]
            validation_coverage_by_scale[str(scale)] = coverage
        fitted_scale = _select_c02_validation_scale(validation_coverage_by_scale, target=0.95)
    test_uncertainty = _c02_coverage(test, fitted_scale) if fitted_scale is not None else None
    coverage_ci = None
    if test_uncertainty and len(test_uncertainty["group_position_coverage"]) >= 20:
        coverage_ci = bootstrap_mean_ci(test_uncertainty["group_position_coverage"],
                                        seed=8905, replicates=5000)
    errors = [x["position_error_m"] for x in per_record]
    baseline_errors = [x["baseline_position_error_m"] for x in per_record]
    axis_mae = [sum(x["axis_errors_m"][i] for x in per_record) / len(per_record) for i in range(3)]
    sorted_errors = sorted(errors)
    p95 = sorted_errors[min(len(sorted_errors) - 1, math.ceil(.95 * len(sorted_errors)) - 1)]
    c02_stress = _c02_stress_evidence(test, sum(errors) / len(errors))
    return {
        "status": "COMPLETED_SYNTHETIC_GEOMETRIC_LOCALIZATION_BASELINE_ONLY",
        **c02_stress,
        "target_field": "ground_truth.value.center_camera_m",
        "algorithm": "calibrated_multiview_least_squares_triangulation",
        "train_known_records": len(train), "test_known_records": len(test),
        "test_valid_triangulations": len(per_record), "unknown_records_all_splits": unknown,
        "test_label_coverage": len(per_record) / max(1, len(test)),
        "position_error_m": {
            "mean": sum(errors) / len(errors), "median": sorted_errors[len(sorted_errors) // 2],
            "p95": p95, "rmse": math.sqrt(sum(x * x for x in errors) / len(errors)),
            "axis_mae_x_y_z": axis_mae,
            "range_mae_m": sum(x["range_error_m"] for x in per_record) / len(per_record)
        },
        "reprojection_rmse_px": {
            "mean": sum(x["reprojection_rmse_px"] for x in per_record if x["reprojection_rmse_px"] is not None)
                    / max(1, sum(x["reprojection_rmse_px"] is not None for x in per_record)),
            "measurement_noise_sigma_px": .35
        },
        "classical_baseline_comparison": {
            "multiview_triangulation_mean_position_error_m": sum(errors) / len(errors),
            "single_view_median_range_mean_position_error_m": sum(baseline_errors) / len(baseline_errors),
            "paired_group_improvement_median_range_minus_triangulation": improvement_ci
        },
        "group_level_statistics": {
            "group_key": "scenario_group_id", "test_group_count": len(group_rows),
            "position_error_95pct_bootstrap_ci_m": error_ci,
            "paired_improvement_95pct_bootstrap_ci_m": improvement_ci,
            "ci_status": "ESTIMABLE_CONDITIONALLY" if enough_groups else "NOT_ESTIMABLE_TOO_FEW_SCENARIO_GROUPS",
            "minimum_groups_for_ci": 20,
            "interpretation": "Conditional synthetic scenario-group bootstrap; not physical-world uncertainty."
        },
        "uncertainty_evaluation": {
            "status": ("CALIBRATED_3D_COVERAGE" if test_uncertainty and test_uncertainty["n"]
                       else "HOLD_VALIDATION_COVERAGE_TARGET_NOT_REACHED"),
            "method": ("64-draw pixel-noise Monte Carlo; smallest validation-only scale achieving "
                       "at least nominal position coverage; fail closed if no scale reaches target"),
            "scale_selection_rule": "smallest_grid_scale_with_validation_position_coverage_at_least_target",
            "validation_target_met": fitted_scale is not None,
            "validation_fitted_scale": fitted_scale,
            "validation_coverage_by_scale": validation_coverage_by_scale,
            "test_position_coverage_95": test_uncertainty["position_coverage"] if test_uncertainty else None,
            "test_range_coverage_95": test_uncertainty["range_coverage"] if test_uncertainty else None,
            "test_position_coverage_95_group_bootstrap_ci": coverage_ci,
            "mean_test_position_radius_95_m": test_uncertainty["mean_position_radius_95_m"] if test_uncertainty else None,
            "mean_test_range_interval_width_95_m": test_uncertainty["mean_range_interval_width_95_m"] if test_uncertainty else None,
            "mean_reprojection_rmse_px": sum(x["reprojection_rmse_px"] for x in per_record if x["reprojection_rmse_px"] is not None)
                / max(1, sum(x["reprojection_rmse_px"] is not None for x in per_record)),
            "target_coverage": 0.95,
            "scope": "Synthetic pixel-noise model only; no physical sensor calibration claim."
        },
        "calibration": {
            "status": ("VALIDATION_FITTED_MONTE_CARLO_3D_UNCERTAINTY"
                       if fitted_scale is not None and test_uncertainty
                       else "HOLD_VALIDATION_COVERAGE_TARGET_NOT_REACHED"),
            "scale_selection_rule": "smallest_grid_scale_with_validation_position_coverage_at_least_target",
            "validation_target_met": fitted_scale is not None,
            "validation_fitted_scale": fitted_scale,
            "test_position_coverage_95": test_uncertainty["position_coverage"] if test_uncertainty else None,
            "test_range_coverage_95": test_uncertainty["range_coverage"] if test_uncertainty else None,
            "target_coverage": 0.95,
            "interpretation": "Synthetic-only coverage calibration; not physical camera calibration."
        }
    }


def _centroid_predict(x_train, y_train, x_test, classes):
    centroids = {
        label: [sum(vector[j] for vector, actual in zip(x_train, y_train) if actual == label)
                / sum(actual == label for actual in y_train) for j in range(len(x_train[0]))]
        for label in classes
    }
    return [min(classes, key=lambda label: sum(
        (a - b) ** 2 for a, b in zip(vector, centroids[label]))) for vector in x_test]



def _negative_control_gate(permutation_accuracies, majority_accuracy):
    """Gate on a one-sided confidence bound for the mean shuffled-label accuracy.

    The sample p95 remains diagnostic only: with 20 permutations it is the
    second-highest draw and can be dominated by a high-variance random partition.
    """
    values = [float(value) for value in permutation_accuracies]
    if not values:
        return {
            "mean_accuracy": 1.0,
            "mean_accuracy_sd": 0.0,
            "mean_accuracy_upper_95_ci": 1.0,
            "p95_accuracy": 1.0,
            "mean_maximum_allowed_accuracy": float(majority_accuracy) + 0.10,
            "mean_upper_95_maximum_allowed_accuracy": float(majority_accuracy) + 0.20,
            "p95_maximum_allowed_accuracy": float(majority_accuracy) + 0.20,
            "p95_is_diagnostic_only": True,
            "gate_method": "one_sided_t_95_upper_confidence_bound_for_permutation_mean",
            "status": "HOLD",
        }
    ordered = sorted(values)
    n = len(values)
    mean_accuracy = sum(values) / n
    variance = (
        sum((value - mean_accuracy) ** 2 for value in values) / (n - 1)
        if n > 1 else 0.0
    )
    standard_deviation = math.sqrt(max(0.0, variance))
    p95_accuracy = ordered[min(n - 1, math.ceil(0.95 * n) - 1)]
    mean_limit = float(majority_accuracy) + 0.10
    upper_limit = float(majority_accuracy) + 0.20
    if n < 20:
        upper_95 = 1.0
        gate_method = "HOLD_requires_at_least_20_permutation_replicates"
    else:
        # One-sided t(19) 95% critical value for the standard 20-replicate run.
        # For larger samples, 1.96 is conservative relative to the t critical value.
        t_critical = 1.729 if n == 20 else 1.96
        upper_95 = min(1.0, mean_accuracy + t_critical * standard_deviation / math.sqrt(n))
        gate_method = "one_sided_t_95_upper_confidence_bound_for_permutation_mean"
    status = "PASS" if (
        n >= 20 and mean_accuracy <= mean_limit and upper_95 <= upper_limit
    ) else "HOLD"
    return {
        "mean_accuracy": mean_accuracy,
        "mean_accuracy_sd": standard_deviation,
        "mean_accuracy_upper_95_ci": upper_95,
        "p95_accuracy": p95_accuracy,
        "mean_maximum_allowed_accuracy": mean_limit,
        "mean_upper_95_maximum_allowed_accuracy": upper_limit,
        "p95_maximum_allowed_accuracy": upper_limit,
        "p95_is_diagnostic_only": True,
        "gate_method": gate_method,
        "status": status,
    }


def _classification_stress_evidence(x_train, y_train, x_test, y_test, columns,
                                    train_rows, test_rows, full_predictions, classes):
    feature_groups = sorted({column.split(".", 1)[0].split("[", 1)[0] for column in columns})
    ablations = {}
    for group in feature_groups:
        keep = [index for index, column in enumerate(columns)
                if column.split(".", 1)[0].split("[", 1)[0] != group]
        if not keep:
            continue
        train_reduced = [[row[index] for index in keep] for row in x_train]
        test_reduced = [[row[index] for index in keep] for row in x_test]
        predictions = _centroid_predict(train_reduced, y_train, test_reduced, classes)
        accuracy = sum(actual == predicted for actual, predicted in zip(y_test, predictions)) / len(y_test)
        group_delta = defaultdict(list)
        for row, actual, full, ablated in zip(test_rows, y_test, full_predictions, predictions):
            group_delta[row["scenario_group_id"]].append(float(actual == full) - float(actual == ablated))
        group_delta_means = [sum(values) / len(values) for values in group_delta.values()]
        ablations[group] = {
            "accuracy_without_feature_group": accuracy,
            "delta_accuracy_vs_full_model": accuracy - (
                sum(actual == predicted for actual, predicted in zip(y_test, full_predictions)) / len(y_test)),
            "paired_group_delta_95pct_ci": (
                bootstrap_mean_ci(group_delta_means, seed=8911, replicates=2000)
                if len(group_delta_means) >= 20 else None
            ),
            "scenario_group_count": len(group_delta_means)
        }
    if len(train_rows) != len(y_train):
        raise ValueError("negative-control row/label alignment mismatch")
    permutation_accuracies = []
    seed_material = "|".join(row["record_id"] for row in train_rows) + "|" + "|".join(columns)
    for replicate in range(20):
        order = sorted(
            range(len(train_rows)),
            key=lambda index: hashlib.sha256(
                f"PUI89-NEGCTRL:{seed_material}:{replicate}:{train_rows[index]['record_id']}".encode("utf-8")
            ).digest()
        )
        source_labels = list(y_train)
        shuffled_labels = [None] * len(y_train)
        for rank, index in enumerate(order):
            shuffled_labels[index] = source_labels[rank]
        negative_predictions = _centroid_predict(x_train, shuffled_labels, x_test, classes)
        permutation_accuracies.append(
            sum(actual == predicted for actual, predicted in zip(y_test, negative_predictions)) / len(y_test)
        )
    majority_accuracy = max(sum(actual == label for actual in y_test) for label in set(y_test)) / len(y_test)
    negative_summary = _negative_control_gate(permutation_accuracies, majority_accuracy)
    negative_mean = negative_summary["mean_accuracy"]
    negative_p95 = negative_summary["p95_accuracy"]
    negative_status = negative_summary["status"]
    stress = {}
    for sigma in (0.25, 0.5, 1.0):
        rng = random.Random(8913 + int(sigma * 100))
        noisy = [[value + rng.gauss(0.0, sigma) for value in row] for row in x_test]
        predictions = _centroid_predict(x_train, y_train, noisy, classes)
        stress[f"gaussian_feature_noise_sigma_{sigma}"] = {
            "accuracy": sum(actual == predicted for actual, predicted in zip(y_test, predictions)) / len(y_test)
        }
    shifted = [[value + 1.0 for value in row] for row in x_test]
    shifted_predictions = _centroid_predict(x_train, y_train, shifted, classes)
    stress["global_feature_shift_plus_1_train_sd"] = {
        "accuracy": sum(actual == predicted for actual, predicted in zip(y_test, shifted_predictions)) / len(y_test)
    }
    return {
        "ablation": {
            "method": "leave_one_top_level_input_feature_group_out",
            "feature_group_count": len(ablations),
            "results": ablations
        },
        "negative_control": {
            "method": "cryptographic_record_id_ordered_training_label_permutation",
            "permutation_replicates": len(permutation_accuracies),
            "mean_accuracy": negative_mean,
            "mean_accuracy_sd": negative_summary["mean_accuracy_sd"],
            "mean_accuracy_upper_95_ci": negative_summary["mean_accuracy_upper_95_ci"],
            "p95_accuracy": negative_p95,
            "p95_is_diagnostic_only": True,
            "majority_class_reference_accuracy": majority_accuracy,
            "mean_maximum_allowed_accuracy": negative_summary["mean_maximum_allowed_accuracy"],
            "mean_upper_95_maximum_allowed_accuracy": negative_summary["mean_upper_95_maximum_allowed_accuracy"],
            "p95_maximum_allowed_accuracy": negative_summary["p95_maximum_allowed_accuracy"],
            "gate_method": negative_summary["gate_method"],
            "status": negative_status,
            "seed_sequence": "SHA256(PUI89-NEGCTRL, training record IDs, feature schema, replicate)"
        },
        "robustness_and_shift": {
            "method": "deterministic_standardized_feature_noise_and_global_shift",
            "results": stress,
            "interpretation": "Synthetic perturbation stress tests only; not physical OOD generalization."
        }
    }


def _topic_regression_evidence(topic, test_rows):
    """Sensor/physics-derived regression baselines against independent simulator references."""
    tasks = defaultdict(lambda: {"truth": [], "prediction": [], "groups": []})
    for row in test_rows:
        inputs = row.get("inputs", {})
        gt = row.get("ground_truth", {}).get("value")
        if not isinstance(gt, dict):
            continue
        if topic == "N01" and isinstance(gt.get("impact_exposure_index"), (int, float)):
            accel = inputs.get("imu_accel_xyz_mps2", [])
            magnitude = math.sqrt(sum(float(x) ** 2 for x in accel if isinstance(x, (int, float))))
            payload = max(float(inputs.get("payload_mass_kg") or 0.1), 0.1)
            prediction = magnitude + float(inputs.get("contact_impulse_ns") or 0.0) / payload
            name, truth = "impact_exposure_index", float(gt["impact_exposure_index"])
        elif topic == "N02" and isinstance(gt.get("thermal_model_residual_c"), (int, float)):
            telemetry = inputs.get("temperature_telemetry_c")
            reference = inputs.get("healthy_reference_temperature_c")
            if telemetry is None or reference is None:
                continue
            prediction = float(telemetry) - float(reference)
            name, truth = "thermal_model_residual_c", float(gt["thermal_model_residual_c"])
        elif topic == "M01" and isinstance(gt.get("scene_water_depth_mm"), (int, float)):
            prediction = float(inputs["rider_view_water_depth_estimate_mm"])
            name, truth = "scene_water_depth_mm", float(gt["scene_water_depth_mm"])
        elif topic == "M02" and isinstance(gt.get("yaw_residual_rad_s"), (int, float)):
            observed, reference = inputs.get("imu_yaw_rate_rad_s"), inputs.get("reference_yaw_rate_rad_s")
            if observed is None or reference is None:
                continue
            prediction = abs(float(observed) - float(reference))
            name, truth = "yaw_residual_rad_s", float(gt["yaw_residual_rad_s"])
        elif topic == "V01":
            if isinstance(gt.get("scene_water_depth_mm"), (int, float)):
                tasks["scene_water_depth_mm"]["truth"].append(float(gt["scene_water_depth_mm"]))
                tasks["scene_water_depth_mm"]["prediction"].append(float(inputs["water_depth_measurement_mm"]))
                tasks["scene_water_depth_mm"]["groups"].append(row["scenario_group_id"])
            if isinstance(gt.get("time_to_collision_s"), (int, float)):
                speed = max(float(inputs["ego_speed_measurement_mps"]), 0.1)
                tasks["time_to_collision_s"]["truth"].append(float(gt["time_to_collision_s"]))
                tasks["time_to_collision_s"]["prediction"].append(float(inputs["hazard_distance_measurement_m"]) / speed)
                tasks["time_to_collision_s"]["groups"].append(row["scenario_group_id"])
            if isinstance(gt.get("scene_friction"), (int, float)):
                tasks["scene_friction"]["truth"].append(float(gt["scene_friction"]))
                tasks["scene_friction"]["prediction"].append(float(inputs["road_friction_estimate"]))
                tasks["scene_friction"]["groups"].append(row["scenario_group_id"])
            continue
        elif topic == "V02" and isinstance(gt.get("latent_hazard_score"), (int, float)):
            usable = [float(value) for name, value in inputs["normalized_hazard_estimates"].items()
                      if inputs["modality_quality"][name] >= .5 and inputs["sensor_timestamp_age_s"][name] <= .2]
            if len(usable) < 3:
                continue
            prediction = sum(usable) / len(usable)
            name, truth = "latent_hazard_score", float(gt["latent_hazard_score"])
        else:
            continue
        tasks[name]["truth"].append(truth)
        tasks[name]["prediction"].append(prediction)
        tasks[name]["groups"].append(row["scenario_group_id"])
    evidence = {}
    for name, values in tasks.items():
        if not values["truth"]:
            continue
        group_errors = defaultdict(list)
        for truth, prediction, group in zip(values["truth"], values["prediction"], values["groups"]):
            group_errors[group].append(abs(prediction - truth))
        group_mae = [sum(errors) / len(errors) for errors in group_errors.values()]
        enough = len(group_mae) >= 20
        evidence[name] = {
            "method": "direct_sensor_or_physics_residual_baseline",
            "metrics": regression_metrics(values["truth"], values["prediction"]),
            "scenario_group_count": len(group_mae),
            "mae_95pct_scenario_group_bootstrap_ci": (
                bootstrap_mean_ci(group_mae, seed=8910, replicates=5000) if enough else None
            ),
            "ci_status": "ESTIMABLE_CONDITIONALLY" if enough else "NOT_ESTIMABLE_TOO_FEW_SCENARIO_GROUPS",
            "interpretation": "Synthetic simulator reference only; not physical sensor accuracy or external validation."
        }
    return evidence


def _solve_least_squares(design, observed, ridge=1e-8):
    width = len(design[0])
    gram = [[sum(row[i] * row[j] for row in design) + (ridge if i == j else 0.0)
             for j in range(width)] for i in range(width)]
    rhs = [sum(row[i] * value for row, value in zip(design, observed)) for i in range(width)]
    matrix = [gram[i][:] + [rhs[i]] for i in range(width)]
    for col in range(width):
        pivot = max(range(col, width), key=lambda row: abs(matrix[row][col]))
        if abs(matrix[pivot][col]) < 1e-12:
            return [0.0] * width
        matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
        scale = matrix[col][col]
        matrix[col] = [value / scale for value in matrix[col]]
        for row in range(width):
            if row == col:
                continue
            factor = matrix[row][col]
            matrix[row] = [a - factor * b for a, b in zip(matrix[row], matrix[col])]
    return [matrix[i][-1] for i in range(width)]


def _s02_fit_components(inputs, measured):
    phases = [float(value) for value in inputs["gait_phase_rad"]]
    contacts = [int(value) for value in inputs["foot_contact_indicator"]]
    fs = float(inputs["sample_rate_hz"])
    n = len(measured)
    segments, start = [], None
    for index, value in enumerate(contacts + [0]):
        if value and start is None:
            start = index
        elif not value and start is not None:
            segments.append((start, index - 1))
            start = None
    event_indices = [round((a + b) / 2) for a, b in segments]
    gait_a = [math.sin(phase) for phase in phases]
    gait_b = [math.sin(2.0 * phase + .3) for phase in phases]
    terrain_templates = []
    for event in event_indices:
        terrain_templates.append([
            math.exp(-(i - event) / 11.0) * math.sin(2.0 * math.pi * 10.0 * (i - event) / fs)
            if i >= event else 0.0 for i in range(n)
        ])
    actuator = [math.sin(2.0 * math.pi * 14.0 * i / fs + .4) for i in range(n)]
    duration = n / fs
    friction = [
        max(0.0, (i / fs - .8) / max(duration - .8, .1)) * math.sin(phases[i] + .9)
        for i in range(n)
    ]
    columns = [gait_a, gait_b] + terrain_templates + [actuator, friction]
    design = [[column[i] for column in columns] for i in range(n)]
    coefficients = _solve_least_squares(design, measured)
    gait = [coefficients[0] * gait_a[i] + coefficients[1] * gait_b[i] for i in range(n)]
    terrain_start = 2
    terrain_end = terrain_start + len(terrain_templates)
    terrain = [sum(coefficients[j] * terrain_templates[j - terrain_start][i]
                   for j in range(terrain_start, terrain_end)) for i in range(n)]
    robot = [coefficients[terrain_end] * actuator[i] + coefficients[terrain_end + 1] * friction[i]
             for i in range(n)]
    return {"gait": gait, "terrain": terrain, "robot": robot,
            "coefficients": coefficients, "event_count": len(event_indices)}


def _rmse(a, b):
    return math.sqrt(sum((float(x) - float(y)) ** 2 for x, y in zip(a, b)) / max(1, len(a)))


def _score_s02_source_separation(rows):
    known_rows = [row for row in rows if row.get("split") == "test" and row.get("ground_truth", {}).get("status") == "KNOWN"
                  and isinstance(row.get("ground_truth", {}).get("simulator_latent_truth_audit_only"), dict)]
    component_errors = {name: defaultdict(list) for name in ("gait", "terrain", "robot")}
    robot_truth, robot_pred = [], []
    no_contact_terrain_errors, no_robot_errors = [], []
    noise_errors = {0.035: defaultdict(lambda: defaultdict(list)), 0.07: defaultdict(lambda: defaultdict(list))}
    for row in known_rows:
        inputs = row["inputs"]
        measured = [float(value) for value in inputs["measured_base_vertical_acceleration_mps2"]]
        latent = row["ground_truth"]["simulator_latent_truth_audit_only"]
        truth = {
            "gait": [float(value) for value in latent["gait_component_mps2"]],
            "terrain": [float(value) for value in latent["terrain_component_mps2"]],
            "robot": [float(value) for value in latent["robot_anomaly_component_mps2"]],
        }
        fitted = _s02_fit_components(inputs, measured)
        for name in component_errors:
            component_errors[name][row["scenario_group_id"]].append(_rmse(fitted[name], truth[name]))
        robot_energy = math.sqrt(sum(value * value for value in truth["robot"]) / len(truth["robot"]))
        predicted_robot_energy = math.sqrt(sum(value * value for value in fitted["robot"]) / len(fitted["robot"]))
        robot_truth.append("present" if robot_energy > .02 else "absent")
        robot_pred.append("present" if predicted_robot_energy > .055 else "absent")
        zero_terrain = [0.0] * len(truth["terrain"])
        no_contact_terrain_errors.append(_rmse(zero_terrain, truth["terrain"]))
        no_robot_errors.append(_rmse([0.0] * len(truth["robot"]), truth["robot"]))
        for sigma in noise_errors:
            rng_seed = int(hashlib.sha256(f"{row['record_id']}:{sigma}".encode()).hexdigest()[:8], 16)
            rng = random.Random(rng_seed)
            noisy = [value + rng.gauss(0.0, sigma) for value in measured]
            noisy_fit = _s02_fit_components(inputs, noisy)
            for name in component_errors:
                noise_errors[sigma][name].setdefault(row["scenario_group_id"], []).append(
                    _rmse(noisy_fit[name], truth[name])
                )
    metrics, group_ci = {}, {}
    for name, grouped in component_errors.items():
        group_means = [sum(values) / len(values) for values in grouped.values()]
        record_errors = [value for values in grouped.values() for value in values]
        metrics[name] = {
            "rmse_mps2": math.sqrt(sum(value * value for value in record_errors) / max(1, len(record_errors))),
            "mean_episode_rmse_mps2": sum(record_errors) / max(1, len(record_errors)),
            "scenario_group_count": len(grouped)
        }
        group_ci[name] = bootstrap_mean_ci(group_means, seed=8920 + len(group_means), replicates=3000)             if len(group_means) >= 20 else None
    robot_presence = per_class_metrics(robot_truth, robot_pred, labels=["absent", "present"]) if robot_truth else {}
    full_terrain_mae = metrics["terrain"]["mean_episode_rmse_mps2"]
    zero_terrain_mae = sum(no_contact_terrain_errors) / max(1, len(no_contact_terrain_errors))
    full_robot_mae = metrics["robot"]["mean_episode_rmse_mps2"]
    zero_robot_mae = sum(no_robot_errors) / max(1, len(no_robot_errors))
    negative_control_status = "PASS" if (
        zero_terrain_mae > full_terrain_mae * 1.10 and zero_robot_mae > full_robot_mae * 1.10
    ) else "HOLD"
    robustness = {}
    for sigma, grouped in noise_errors.items():
        robustness[f"additional_sensor_noise_sigma_{sigma}"] = {
            name: sum(value for values in grouped[name].values() for value in values)
                  / max(1, sum(len(values) for values in grouped[name].values()))
            for name in component_errors
        }
    return {
        "status": "COMPLETED_SYNTHETIC_PHYSICS_GUIDED_SOURCE_SEPARATION",
        "method": "least_squares_gait_harmonics_contact_impulse_templates_and_robot_fault_basis",
        "known_episodes": len(known_rows),
        "component_metrics": metrics,
        "component_group_bootstrap_ci": group_ci,
        "robot_anomaly_presence": robot_presence,
        "ablation": {
            "method": "remove_contact_source_or_robot_source_basis",
            "results": {
                "zero_terrain_mean_episode_rmse_mps2": zero_terrain_mae,
                "zero_robot_mean_episode_rmse_mps2": zero_robot_mae,
                "full_terrain_component_mae_mps2": full_terrain_mae,
                "full_robot_component_mae_mps2": full_robot_mae
            }
        },
        "negative_control": {
            "method": "zero_source_component_reference",
            "status": negative_control_status,
            "zero_terrain_mae_mps2": zero_terrain_mae,
            "estimated_terrain_mean_episode_rmse_mps2": full_terrain_mae,
            "zero_robot_mae_mps2": zero_robot_mae,
            "estimated_robot_mean_episode_rmse_mps2": full_robot_mae
        },
        "robustness_and_shift": {
            "method": "additional_gaussian_sensor_noise",
            "results": robustness,
            "interpretation": "Synthetic component recovery under injected noise only; not physical robot validation."
        },
        "limitations": [
            "The source templates match the declared synthetic generator family and may overstate identifiability.",
            "Ground-truth components are simulator audit references and are used only for evaluation.",
            "Real robot dynamics, terrain transfer, actuator variability and sensor synchronization remain unvalidated."
        ]
    }


def _s01_safety_evidence(test_rows, y_test, predictions):
    false_safe = 0
    actual_nontraversable = 0
    false_unsafe = 0
    actual_traversable = 0
    by_group = defaultdict(lambda: {"false_safe": 0, "nontraversable": 0})
    conservative_false_safe = 0
    conservative_nontraversable = 0
    conservative_false_unsafe = 0
    conservative_traversable = 0
    conservative_decided = 0
    conservative_by_group = defaultdict(lambda: {"false_safe": 0, "nontraversable": 0})
    conservative_decisions = []
    for row, actual, predicted in zip(test_rows, y_test, predictions):
        if actual == "non_traversable":
            actual_nontraversable += 1
            by_group[row["scenario_group_id"]]["nontraversable"] += 1
            if predicted == "traversable":
                false_safe += 1
                by_group[row["scenario_group_id"]]["false_safe"] += 1
        elif actual == "traversable":
            actual_traversable += 1
            if predicted == "non_traversable":
                false_unsafe += 1
        inputs = row["inputs"]
        slope = float(inputs["slope_deg"])
        rough = float(inputs["roughness_index"])
        step = float(inputs["step_height_m"])
        clearance = float(inputs["footprint_clearance_m"])
        friction = float(inputs["friction_coefficient"])
        # Conservative margins are tied to the declared measurement-noise model.
        definitely_safe = (
            slope <= 20.0 and rough <= .45 and step <= .14 and clearance >= .22 and friction >= .45
        )
        definitely_unsafe = (
            slope >= 30.0 or rough >= .65 or step >= .22 or clearance <= .14 or friction <= .25
        )
        decision = "traversable" if definitely_safe else ("non_traversable" if definitely_unsafe else "UNKNOWN")
        conservative_decisions.append(decision)
        if decision != "UNKNOWN":
            conservative_decided += 1
        if actual == "non_traversable":
            conservative_nontraversable += 1
            conservative_by_group[row["scenario_group_id"]]["nontraversable"] += 1
            if decision == "traversable":
                conservative_false_safe += 1
                conservative_by_group[row["scenario_group_id"]]["false_safe"] += 1
        elif actual == "traversable" and decision == "non_traversable":
            conservative_false_unsafe += 1
        if actual == "traversable":
            conservative_traversable += 1
    group_rates = [
        values["false_safe"] / values["nontraversable"]
        for values in by_group.values() if values["nontraversable"] > 0
    ]
    conservative_group_rates = [
        values["false_safe"] / values["nontraversable"]
        for values in conservative_by_group.values() if values["nontraversable"] > 0
    ]
    enough = len(group_rates) >= 20
    conservative_enough = len(conservative_group_rates) >= 20
    n = len(test_rows)
    conservative_coverage = conservative_decided / n if n else 0.0
    return {
        "classifier": {
            "false_safe_count": false_safe,
            "actual_nontraversable_count": actual_nontraversable,
            "false_safe_rate": false_safe / actual_nontraversable if actual_nontraversable else None,
            "false_unsafe_count": false_unsafe,
            "actual_traversable_count": actual_traversable,
            "false_unsafe_rate": false_unsafe / actual_traversable if actual_traversable else None,
            "scenario_groups_with_nontraversable": len(group_rates),
            "false_safe_rate_95pct_scenario_group_bootstrap_ci": (
                bootstrap_mean_ci(group_rates, seed=8925, replicates=5000) if enough else None
            ),
            "ci_status": "ESTIMABLE_CONDITIONALLY" if enough else "NOT_ESTIMABLE_TOO_FEW_SCENARIO_GROUPS",
        },
        "conservative_reference_policy": {
            "method": "uncertainty_margin_rule_with_explicit_UNKNOWN_abstention",
            "margins": {
                "slope_safe_max_deg": 20.0, "roughness_safe_max": .45, "step_safe_max_m": .14,
                "clearance_safe_min_m": .22, "friction_safe_min": .45,
                "slope_unsafe_min_deg": 30.0, "roughness_unsafe_min": .65,
                "step_unsafe_min_m": .22, "clearance_unsafe_max_m": .14,
                "friction_unsafe_max": .25
            },
            "false_safe_count": conservative_false_safe,
            "actual_nontraversable_count": conservative_nontraversable,
            "false_safe_rate": (
                conservative_false_safe / conservative_nontraversable if conservative_nontraversable else None
            ),
            "false_unsafe_count": conservative_false_unsafe,
            "actual_traversable_count": conservative_traversable,
            "coverage": conservative_coverage,
            "abstention_rate": 1.0 - conservative_coverage,
            "scenario_groups_with_nontraversable": len(conservative_group_rates),
            "false_safe_rate_95pct_scenario_group_bootstrap_ci": (
                bootstrap_mean_ci(conservative_group_rates, seed=8926, replicates=5000)
                if conservative_enough else None
            ),
            "ci_status": "ESTIMABLE_CONDITIONALLY" if conservative_enough else "NOT_ESTIMABLE_TOO_FEW_SCENARIO_GROUPS",
            "decisions": {
                "traversable": conservative_decisions.count("traversable"),
                "non_traversable": conservative_decisions.count("non_traversable"),
                "UNKNOWN": conservative_decisions.count("UNKNOWN")
            },
            "interpretation": "Synthetic conservative decision policy only; not a certified robot safety threshold."
        },
        "safety_interpretation": "Synthetic false-safe diagnostics only; no physical or certified safety claim."
    }


def _score_topic(rows, topic):
    if topic == "C02":
        return _score_c02(rows)
    groups = defaultdict(set)
    for row in rows:
        group_id, split = row.get("scenario_group_id"), row.get("split")
        if not isinstance(group_id, str) or not group_id.startswith(f"{topic}-scenario-") or split not in ("train", "validation", "test"):
            raise ValueError(f"{topic}: missing scenario_group_id or invalid split")
        groups[group_id].add(split)
    if any(len(splits) != 1 for splits in groups.values()):
        raise ValueError(f"{topic}: sequence-group split leakage")
    known = [(row, _label(row, topic)) for row in rows]
    unknown_count = sum(label is None for _, label in known)
    evidence_unknown_count = sum(row.get("ground_truth", {}).get("status") == "UNKNOWN" for row in rows)
    evidence_known_count = len(rows) - evidence_unknown_count
    train = [(row, label) for row, label in known if row.get("split") == "train" and label is not None]
    validation = [(row, label) for row, label in known if row.get("split") == "validation" and label is not None]
    test = [(row, label) for row, label in known if row.get("split") == "test" and label is not None]
    if not train or not test:
        return {"status": "NOT_EVALUABLE", "known_records": len(train) + len(test),
                "unknown_records": unknown_count, "reason": "no known train or test labels"}
    train_rows, y_train = zip(*train)
    test_rows, y_test = zip(*test)
    validation_rows, y_validation = zip(*validation) if validation else ((), ())
    x_train, x_test, columns = _encode(train_rows, test_rows)
    x_validation = _encode(train_rows, validation_rows)[1] if validation_rows else []
    means = [sum(vector[j] for vector in x_train) / len(x_train) for j in range(len(columns))]
    scales = []
    for j, mean in enumerate(means):
        variance = sum((vector[j] - mean) ** 2 for vector in x_train) / len(x_train)
        scales.append(math.sqrt(variance) or 1.0)
    def normalize(matrix):
        return [[(value - means[j]) / scales[j] for j, value in enumerate(vector)]
                for vector in matrix]
    x_train, x_test = normalize(x_train), normalize(x_test)
    x_validation = normalize(x_validation) if x_validation else []
    classes = sorted(set(y_train), key=str)
    centroids = {}
    for label in classes:
        vectors = [vector for vector, actual in zip(x_train, y_train) if actual == label]
        centroids[label] = [sum(vector[j] for vector in vectors) / len(vectors)
                            for j in range(len(columns))]
    def distance_logits(vector):
        return {label: -sum((a - b) ** 2 for a, b in zip(vector, centroids[label]))
                for label in classes}

    def softmax_probabilities(logits, temperature):
        scaled = {label: value / temperature for label, value in logits.items()}
        peak = max(scaled.values())
        exps = {label: math.exp(value - peak) for label, value in scaled.items()}
        total = sum(exps.values())
        return {str(label): exps[label] / total for label in classes}

    calibration_result = {"status": "NOT_COMPUTED",
                          "reason": "No known validation labels available for temperature fitting."}
    if validation_rows and x_validation:
        val_logits = [distance_logits(vector) for vector in x_validation]
        usable_val = [(logits, label) for logits, label in zip(val_logits, y_validation) if label in classes]
        if usable_val:
            temperatures = (0.1, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0)
            losses = {}
            for temperature in temperatures:
                losses[temperature] = -sum(
                    math.log(max(softmax_probabilities(logits, temperature)[str(label)], 1e-15))
                    for logits, label in usable_val
                ) / len(usable_val)
            fitted_temperature = min(temperatures, key=lambda value: (losses[value], abs(value - 1.0)))
            test_logits = [distance_logits(vector) for vector in x_test]
            calibrated_rows = [
                (str(label), softmax_probabilities(logits, fitted_temperature))
                for logits, label in zip(test_logits, y_test) if label in classes
            ]
            if calibrated_rows:
                metrics = calibration_metrics(
                    [label for label, _ in calibrated_rows],
                    [probabilities for _, probabilities in calibrated_rows],
                    labels=[str(label) for label in classes],
                )
                calibration_result = {
                    "status": "TEMPERATURE_SCALED_ON_VALIDATION",
                    "method": "nearest_centroid_squared_distance_softmax",
                    "temperature": fitted_temperature,
                    "validation_known_records": len(usable_val),
                    "test_known_records": len(calibrated_rows),
                    "test_coverage": len(calibrated_rows) / len(test),
                    "validation_nll_by_temperature": {str(k): v for k, v in losses.items()},
                    **metrics,
                    "interpretation": "Synthetic held-out calibration only; no physical or real-world calibration claim."
                }
    predictions = [min(classes, key=lambda label: sum(
        (a - b) ** 2 for a, b in zip(vector, centroids[label]))) for vector in x_test]
    nb_predictions = _gaussian_nb_predict(x_train, y_train, x_test, classes)
    correct = sum(actual == predicted for actual, predicted in zip(y_test, predictions))
    nb_metrics = per_class_metrics([str(v) for v in y_test], [str(v) for v in nb_predictions])
    evaluated_classes = sorted(set(y_test) | set(predictions), key=str)
    per_class, f1_values = {}, []
    for label in evaluated_classes:
        tp = sum(a == label and p == label for a, p in zip(y_test, predictions))
        fp = sum(a != label and p == label for a, p in zip(y_test, predictions))
        fn = sum(a == label and p != label for a, p in zip(y_test, predictions))
        precision = tp / (tp + fp) if tp + fp else 0.0
        recall = tp / (tp + fn) if tp + fn else 0.0
        f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
        per_class[str(label)] = {"support": sum(a == label for a in y_test),
                                 "precision": round(precision, 6),
                                 "recall": round(recall, 6), "f1": round(f1, 6)}
        f1_values.append(f1)
    test_group_rows = defaultdict(list)
    for row, actual, predicted in zip(test_rows, y_test, predictions):
        test_group_rows[str(row["scenario_group_id"])].append((actual, predicted))
    group_accuracy = [sum(actual == predicted for actual, predicted in members) / len(members)
                      for members in test_group_rows.values()]
    group_macro_f1 = [
        per_class_metrics([str(actual) for actual, _ in members],
                          [str(predicted) for _, predicted in members])["macro_f1"]
        for members in test_group_rows.values()
    ]
    majority_label = max(classes, key=lambda label: sum(value == label for value in y_train))
    group_majority_delta, group_nb_delta = [], []
    for group_id, members in test_group_rows.items():
        group_majority_delta.append(
            sum(actual == predicted for actual, predicted in members) / len(members)
            - sum(actual == majority_label for actual, _ in members) / len(members))
        nb_members = [(actual, nb) for row, actual, nb in zip(test_rows, y_test, nb_predictions)
                      if str(row["scenario_group_id"]) == group_id]
        if not nb_members:
            raise ValueError(f"{topic}: missing Gaussian NB predictions for scenario group {group_id}")
        group_nb_delta.append(
            sum(actual == predicted for actual, predicted in nb_members) / len(nb_members)
            - sum(actual == predicted for actual, predicted in members) / len(members))
    enough_groups = len(test_group_rows) >= 20
    ci = bootstrap_mean_ci(group_accuracy, seed=8901, replicates=5000) if enough_groups else None
    f1_ci = bootstrap_mean_ci(group_macro_f1, seed=8904, replicates=5000) if enough_groups else None
    effect_ci = bootstrap_mean_ci(group_majority_delta, seed=8902, replicates=5000) if enough_groups else None
    nb_effect_ci = bootstrap_mean_ci(group_nb_delta, seed=8903, replicates=5000) if enough_groups else None
    raw_feature_keys = set().union(*(_flatten(row.get("inputs", {})).keys() for row in rows))
    return {
        "status": "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY",
        "target_field": ("ground_truth.evaluation_reference.latent_hazard_present" if topic == "H02" else ("robot_anomaly_presence_derived_from_deterministic_source_classes" if topic == "S02" else (TARGET_FIELDS[topic] or "ground_truth.value"))),
        "target_interpretation": ("latent hazard presence; simulator-only independent outcome label, not the deterministic evidence-state label" if topic == "H02" else "topic-specific synthetic target"),
        "algorithm": "standardized_nearest_centroid",
        "classical_baseline_comparison": {
            "nearest_centroid": {"accuracy": round(correct / len(test), 6),
                                 "macro_f1": round(sum(f1_values) / len(f1_values), 6) if f1_values else 0.0},
            "gaussian_naive_bayes": {"accuracy": nb_metrics["accuracy"],
                                     "macro_f1": nb_metrics["macro_f1"],
                                     "per_class": nb_metrics["per_class"],
                                     "confusion_matrix": nb_metrics["confusion_matrix"]},
            "majority_class": {"label": str(majority_label),
                               "accuracy": round(sum(value == majority_label for value in y_test) / len(test), 6)},
            "paired_group_accuracy_difference_gaussian_nb_minus_nearest_centroid": nb_effect_ci,
            "paired_group_accuracy_difference_nearest_centroid_minus_majority": effect_ci,
        },
        "train_known_records": len(train), "test_known_records": len(test),
        "unknown_records_all_splits": unknown_count,
        "test_label_coverage": round(len(test) / max(1, sum(r.get("split") == "test" for r in rows)), 6),
        "evidence_state_known_records_all_splits": evidence_known_count if topic == "H02" else None,
        "evidence_state_unknown_records_all_splits": evidence_unknown_count if topic == "H02" else None,
        "evidence_state_known_coverage_all_splits": round(evidence_known_count / len(rows), 6) if topic == "H02" and rows else None,
        "test_evidence_state_known_coverage": round(sum(r.get("split") == "test" and r.get("ground_truth", {}).get("status") == "KNOWN" for r in rows) / max(1, sum(r.get("split") == "test" for r in rows)), 6) if topic == "H02" else None,
        "feature_count": len(columns),
        "excluded_leakage_features": sorted(key for key in raw_feature_keys
            if any(token in key.lower() for token in FORBIDDEN_FEATURE_TOKENS)),
        "accuracy": round(correct / len(test), 6),
        "macro_f1": round(sum(f1_values) / len(f1_values), 6) if f1_values else 0.0,
        "per_class": per_class,
        "regression_evidence": _topic_regression_evidence(topic, test_rows),
        "source_separation_evidence": _score_s02_source_separation(rows) if topic == "S02" else None,
        "safety_evidence": _s01_safety_evidence(test_rows, y_test, predictions) if topic == "S01" else None,
        **_classification_stress_evidence(x_train, y_train, x_test, y_test, columns,
                                          train_rows, test_rows, predictions, classes),
        "confusion_matrix": confusion_matrix([str(v) for v in y_test], [str(v) for v in predictions]),
        "group_level_statistics": {
            "group_key": "scenario_group_id",
            "test_group_count": len(test_group_rows),
            "row_count": len(test_rows),
            "accuracy_mean": round(sum(group_accuracy) / len(group_accuracy), 6) if group_accuracy else None,
            "accuracy_95pct_bootstrap_ci": ci,
            "macro_f1_group_mean": round(sum(group_macro_f1) / len(group_macro_f1), 6) if group_macro_f1 else None,
            "macro_f1_95pct_bootstrap_ci": f1_ci,
            "ci_status": "ESTIMABLE_CONDITIONALLY" if enough_groups else "NOT_ESTIMABLE_TOO_FEW_SCENARIO_GROUPS",
            "minimum_groups_for_ci": 20,
            "independence_assumption": "scenario_group_id encodes a held-out combination of simulator condition factors; groups must be interpreted as independent simulated condition units, not physical-world samples",
            "warning": "Intervals are conditional synthetic-simulator uncertainty only; they do not establish real-world or physical generalization."
        },
        "calibration": calibration_result,
        "unseen_test_labels": sorted({str(label) for label in y_test if label not in classes}),
    }

def run(root: Path, output: Path, authorize: bool):
    if not authorize:
        raise PermissionError("model fitting is gated; rerun with --authorize-synthetic-baseline to acknowledge SYNTHETIC_ONLY evaluation")
    started = time.perf_counter()
    manifest, manifest_sha, rows_by_topic = _load_and_verify(root)
    results = {topic: _score_topic(rows, topic) for topic, rows in rows_by_topic.items()}
    report = {
        "schema_version": "1.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY",
        "evidence_class": "SYNTHETIC_ONLY",
        "physical_validated": False,
        "model": "topic_specific_classical_and_physics_baselines",
        "manifest_sha256": manifest_sha,
        "dataset_seed": manifest.get("seed"),
        "dataset_record_count": manifest.get("total_records"),
        "topic_count": len(results), "topics": results,
        "limitations": [
            "Classical ML and direct sensor/physics baselines only; no deep-learning weights or model checkpoint.",
            "Simulator/latent/true-state feature fields are excluded from model inputs.",
            "UNKNOWN evidence-state records are excluded from supervised scoring where the task target is the evidence state; H02 instead uses simulator-only latent hazard truth across KNOWN and UNKNOWN evidence states and reports operational evidence coverage separately.",
            "Confidence intervals are conditional on independent scenario-group definitions and synthetic scenario sampling.",
            "Synthetic calibration and stress tests do not establish physical validation, real-world performance, novelty or Q1 readiness.",
        ],
        "duration_seconds": round(time.perf_counter() - started, 6),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("reports/benchmarks/pui89_integrated_12topic_baseline.json"))
    parser.add_argument("--authorize-synthetic-baseline", action="store_true",
                        help="acknowledge classical model fitting on SYNTHETIC_ONLY data")
    args = parser.parse_args()
    try:
        report = run(args.dataset_dir, args.output, args.authorize_synthetic_baseline)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, PermissionError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc), "training_authorized": False}, ensure_ascii=False))
        return 2
    print(json.dumps({"status": report["status"], "topic_count": report["topic_count"],
                      "output": str(args.output), "evidence_class": report["evidence_class"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())