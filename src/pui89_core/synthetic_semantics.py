"""Topic-aware semantic checks for deterministic PUI89 synthetic records.

This audit checks internal consistency of generated labels and their declared
simulator provenance. PASS is not evidence of physical validity or model skill.
"""
from __future__ import annotations
import math
from typing import Any

EXPECTED_TARGETS = {
    "C01": "external_appearance_group",
    "C02": "3d_harvest_target_localization",
    "S01": "robot_specific_traversability",
    "S02": "terrain_induced_vs_robot_originated_vibration_source_attribution",
    "H01": "identity_free_occupancy_state",
    "H02": "multimodal_home_hazard_evidence_state",
    "N01": "luggage_handling_event_reconstruction",
    "N02": "cooling_degradation_and_energy_aware_control",
    "V01": "temporal_road_hazard_state",
    "V02": "asynchronous_multimodal_vehicle_risk_evidence",
    "M01": "rider_view_flood_hazard_assessment",
    "M02": "two_wheel_stability_anomaly_under_sensor_faults",
}

def _close(a: Any, b: float, tol: float = 1e-3) -> bool:
    return isinstance(a, (int, float)) and math.isfinite(float(a)) and abs(float(a)-b) <= tol

def validate_semantic_record(row: dict[str, Any]) -> list[str]:
    """Return topic-specific consistency errors for one generated record."""
    errors: list[str] = []
    code = row.get("topic_code")
    x = row.get("inputs")
    gt = row.get("ground_truth")
    if code not in EXPECTED_TARGETS or not isinstance(x, dict) or not isinstance(gt, dict):
        return ["record_missing_supported_topic_inputs_or_ground_truth"]
    if gt.get("target") != EXPECTED_TARGETS[code]:
        errors.append("ground_truth_target_does_not_match_canonical_topic")
    if gt.get("status") not in {"KNOWN", "UNKNOWN"}:
        return errors + ["invalid_ground_truth_status"]
    if (gt.get("status") == "UNKNOWN") != (gt.get("value") is None):
        errors.append("known_unknown_value_contract_violation")

    forbidden_inputs = {
        "C02": {"target_center_camera_m", "range_m", "reprojection_error_px"},
        "S02": {"simulator_latent_truth_audit_only", "gait_component_mps2", "terrain_component_mps2",
                "robot_anomaly_component_mps2", "sensor_noise_component_mps2", "terrain_event_indices",
                "robot_fault_type", "terrain_type", "sensor_fault_injected"},
        "H02": {"simulator_hazard_state", "latent_hazard_present", "hazard_families", "sensor_fault_truth", "sensor_fault_mode"},
        "N01": {"simulator_event_state", "peak_impact_exposure_index"},
        "N02": {"simulator_thermal_resistance_k_per_w", "cooling_degradation_injected",
                "degradation_severity", "fan_efficiency_factor", "airflow_factor",
                "simulator_true_temperature_c", "thermal_model_residual_c"},
        "V02": {"latent_hazard_score"},
        "M02": {"surface_friction_true", "simulator_true_yaw_rate_rad_s", "sensor_fault_injected"},
    }
    if forbidden_inputs.get(code, set()).intersection(x):
        errors.append(f"{code}_simulator_oracle_input_leakage")

    if code == "C01":
        score = x.get("appearance_score")
        if not isinstance(score, (int, float)) or not 0 <= score <= 1:
            errors.append("C01_appearance_score_out_of_range")
        elif gt["status"] == "KNOWN":
            expected = "appearance_group_" + str(1 + sum(score >= t for t in (.25,.5,.75)))
            if gt.get("value") != expected:
                errors.append("C01_appearance_group_rule_mismatch")
        elif min(abs(score-t) for t in (.25,.5,.75)) >= .013:
            errors.append("C01_unknown_not_near_declared_decision_boundary")

    elif code == "C02":
        mask = x.get("occlusion_mask", [])
        visible = sum(v is False for v in mask) if isinstance(mask, list) else -1
        if visible != x.get("visible_views"):
            errors.append("C02_visible_view_count_mismatch")
        if gt["status"] == "KNOWN":
            if visible < 2 or not x.get("target_geometry_known") or not x.get("camera_calibration_known"):
                errors.append("C02_known_target_without_geometry_and_multiview_visibility")
            if not isinstance(gt.get("value"), dict) or gt["value"].get("localization_valid") is not True:
                errors.append("C02_known_localization_flag_invalid")

    elif code == "S01":
        reference = gt.get("evaluation_reference")
        if not isinstance(reference, dict):
            errors.append("S01_missing_independent_latent_geometry_reference")
            reference = {}
        expected = (reference.get("slope_deg", 999) <= 25 and reference.get("roughness_index", 999) <= .55
                    and reference.get("step_height_m", 999) <= .18
                    and reference.get("footprint_clearance_m", -1) >= .18
                    and reference.get("friction_coefficient", 0) >= .35)
        if not x.get("geometry_known") and gt["status"] != "UNKNOWN":
            errors.append("S01_unknown_geometry_must_abstain")
        if x.get("geometry_known") and gt["status"] == "KNOWN":
            if gt.get("value") != ("traversable" if expected else "non_traversable"):
                errors.append("S01_declared_robot_limit_rule_mismatch")

    elif code == "S02":
        measured = x.get("measured_base_vertical_acceleration_mps2", [])
        gait = x.get("gait_phase_rad", [])
        contacts = x.get("foot_contact_indicator", [])
        expected_known = x.get("sensor_quality_indicator") == "NOMINAL"
        if len(measured) != 256 or len(gait) != 256 or len(contacts) != 256:
            errors.append("S02_observable_signal_length_mismatch")
        if (gt["status"] == "KNOWN") != expected_known:
            errors.append("S02_sensor_quality_abstention_contract_mismatch")
        latent = gt.get("simulator_latent_truth_audit_only")
        if not isinstance(latent, dict):
            errors.append("S02_missing_audit_only_latent_truth")
        else:
            component_names = ("gait_component_mps2", "terrain_component_mps2",
                               "robot_anomaly_component_mps2", "sensor_noise_component_mps2")
            if any(not isinstance(latent.get(name), list) or len(latent[name]) != 256 for name in component_names):
                errors.append("S02_latent_component_length_mismatch")
            if gt["status"] == "KNOWN" and all(isinstance(latent.get(name), list) and len(latent[name]) == 256 for name in component_names):
                for i, observed in enumerate(measured):
                    reconstructed = sum(float(latent[name][i]) for name in component_names)
                    if observed is None or abs(float(observed) - reconstructed) > 1e-5:
                        errors.append("S02_observed_signal_reconstruction_mismatch")
                        break
            if gt["status"] == "KNOWN":
                value = gt.get("value") or {}
                if value.get("robot_fault_type") != latent.get("robot_fault_type"):
                    errors.append("S02_robot_fault_ground_truth_mismatch")
                if value.get("terrain_event_indices") != latent.get("terrain_event_indices"):
                    errors.append("S02_terrain_event_ground_truth_mismatch")
                if value.get("robot_fault_type") not in {"none", "actuator_imbalance", "joint_friction_increase"}:
                    errors.append("S02_robot_fault_label_invalid")
    elif code == "H01":
        if x.get("identity_features_required") is not False or x.get("raw_identity_data_collected") is not False:
            errors.append("H01_identity_free_input_policy_violation")
        if gt.get("value") not in {"occupied", "unoccupied"}:
            errors.append("H01_invalid_occupancy_label")

    elif code == "H02":
        names = ("water", "smoke", "temperature", "electrical", "humidity")
        coverage = {
            "water": ("water_leak", "humidity_event"),
            "smoke": ("smoke_event",),
            "temperature": ("smoke_event", "overheat_event", "electrical_overload_event"),
            "electrical": ("overheat_event", "electrical_overload_event"),
            "humidity": ("water_leak", "humidity_event"),
        }
        families = ("water_leak", "smoke_event", "overheat_event",
                    "electrical_overload_event", "humidity_event")
        faults, ages = x.get("sensor_fault", {}), x.get("sensor_age_ms", {})
        quality, health = x.get("sensor_quality", {}), x.get("sensor_health_score", {})
        evaluation = gt.get("evaluation_reference", {})
        modes = evaluation.get("sensor_fault_mode", {}) if isinstance(evaluation, dict) else {}
        fault_truth = evaluation.get("sensor_fault_truth", {}) if isinstance(evaluation, dict) else {}
        latent_families = evaluation.get("hazard_families", {}) if isinstance(evaluation, dict) else {}
        flags = x.get("observed_hazard_flags", {})
        if "sensor_fault_mode" in x or "sensor_fault_truth" in x or "latent_hazard_present" in x:
            errors.append("H02_injected_fault_oracle_leaked_into_inputs")
        if x.get("sensor_coverage") != {k: list(v) for k, v in coverage.items()}:
            errors.append("H02_sensor_coverage_contract_mismatch")
        for name in names:
            if modes.get(name) not in {"none", "false_positive", "false_negative",
                                       "stuck_positive", "stuck_negative"}:
                errors.append("H02_sensor_fault_mode_invalid")
            if fault_truth.get(name) is not (modes.get(name) != "none"):
                errors.append("H02_sensor_fault_truth_mismatch")
            score = health.get(name)
            if not isinstance(score, (int, float)) or not 0.0 <= score <= 1.0:
                errors.append("H02_sensor_health_score_invalid")
            elif faults.get(name) is not (score < .5):
                errors.append("H02_fault_diagnostic_threshold_mismatch")
            if not isinstance(quality.get(name), (int, float)) or not 0.0 <= quality[name] <= 1.0:
                errors.append("H02_sensor_quality_invalid")
        usable_names = [k for k in names
                        if faults.get(k, True) is False
                        and isinstance(ages.get(k), (int, float)) and ages[k] <= 1000
                        and isinstance(quality.get(k), (int, float)) and quality[k] >= .10]
        flags_valid = isinstance(flags, dict) and set(flags) == set(names)
        if not flags_valid:
            errors.append("H02_sensor_reports_invalid")
        reports_by_family = {
            family: [flags[name].get(family) for name in usable_names
                     if family in coverage[name] and isinstance(flags.get(name), dict)]
            for family in families
        }
        usable_by_family = {family: len(reports) for family, reports in reports_by_family.items()}
        if usable_by_family != x.get("usable_sensor_count_by_family"):
            errors.append("H02_family_usable_count_mismatch")
        conflict_by_family = {family: len(set(reports)) > 1 for family, reports in reports_by_family.items()}
        if conflict_by_family != x.get("cross_sensor_conflict_by_family"):
            errors.append("H02_family_conflict_map_mismatch")
        conflict = any(conflict_by_family.values())
        if conflict != x.get("cross_sensor_conflict"):
            errors.append("H02_sensor_conflict_flag_mismatch")
        if len(usable_names) != x.get("usable_sensor_count"):
            errors.append("H02_usable_sensor_count_mismatch")
        positive_supported = any(len(reports) >= 2 and all(reports) for reports in reports_by_family.values())
        all_negative = all(len(reports) >= 2 and all(not flag for flag in reports)
                           for reports in reports_by_family.values())
        expected_known = (not conflict) and (positive_supported or all_negative)
        if (gt["status"] == "KNOWN") != expected_known:
            errors.append("H02_evidence_threshold_contract_mismatch")
        expected_value = ("hazard_supported" if positive_supported else "no_hazard_supported") if expected_known else None
        if gt.get("value") != expected_value:
            errors.append("H02_evidence_state_mismatch")
        if isinstance(flags, dict):
            for name in names:
                if not isinstance(flags.get(name), dict) or set(flags[name]) != set(coverage[name]):
                    errors.append("H02_sensor_coverage_observations_invalid")
                elif any(not isinstance(v, bool) for v in flags[name].values()):
                    errors.append("H02_sensor_reports_invalid")
        if not isinstance(evaluation, dict) or not isinstance(evaluation.get("latent_hazard_present"), bool):
            errors.append("H02_invalid_latent_hazard_reference")
        elif not isinstance(latent_families, dict) or set(latent_families) != set(families) or any(not isinstance(v, bool) for v in latent_families.values()):
            errors.append("H02_invalid_hazard_family_reference")
        elif evaluation["latent_hazard_present"] is not any(latent_families.values()):
            errors.append("H02_latent_aggregate_hazard_mismatch")
    elif code == "N01":
        if gt["status"] == "UNKNOWN":
            if x.get("imu_valid") is not False and x.get("contact_sensor_valid") is not False:
                errors.append("N01_unknown_without_invalid_sensor")
        else:
            event = (gt.get("value") or {}).get("event_type")
            if event not in {"pickup", "set_down", "tilt", "impact", "rolling", "stationary"}:
                errors.append("N01_event_reconstruction_label_invalid")
            if x.get("imu_valid") is not True or x.get("contact_sensor_valid") is not True:
                errors.append("N01_known_with_invalid_sensor")
            if x.get("contact_event") != (event in {"set_down", "impact"}):
                errors.append("N01_contact_event_physics_rule_mismatch")
            if event in {"pickup", "tilt", "rolling", "stationary"} and not 0 <= x.get("contact_impulse_ns", -1) <= 6:
                errors.append("N01_noncontact_impulse_outside_noise_bound")
    elif code == "N02":
        if x.get("temperature_sensor_fault") or x.get("temperature_sensor_stale"):
            if gt["status"] != "UNKNOWN":
                errors.append("N02_faulty_or_stale_temperature_must_abstain")
        evaluation = gt.get("evaluation_reference") if gt["status"] == "KNOWN" else None
        residual = (gt.get("value") or {}).get("thermal_model_residual_c") if gt["status"] == "KNOWN" else None
        if gt["status"] == "KNOWN":
            if not isinstance(evaluation, dict) or not isinstance(residual, (int, float)):
                errors.append("N02_known_record_missing_independent_thermal_reference")
            elif not _close(residual, float(evaluation.get("true_temperature_c", 0.0)) -
                            float(evaluation.get("healthy_reference_temperature_c", 0.0)), .002):
                errors.append("N02_latent_thermal_residual_reference_mismatch")
            elif not _close(residual, float(evaluation.get("thermal_model_residual_c", 0.0)), .002):
                errors.append("N02_thermal_residual_reference_value_mismatch")
            if x.get("temperature_telemetry_c") is None or x.get("healthy_reference_temperature_c") is None:
                errors.append("N02_known_record_missing_observed_temperature")
        if not isinstance(x.get("fan_energy_wh"), (int, float)) or x["fan_energy_wh"] < 0:
            errors.append("N02_invalid_fan_energy_integral")
        elif gt["status"] == "KNOWN" and not _close((gt.get("value") or {}).get("fan_energy_wh"), x["fan_energy_wh"], 1e-6):
            errors.append("N02_ground_truth_energy_mismatch")
    elif code == "V01":
        usable = sum(x.get(k, 0) >= .35 for k in
                     ("camera_quality","radar_quality","wheel_speed_quality"))
        if usable != x.get("usable_modality_count"):
            errors.append("V01_usable_modality_count_mismatch")
        if gt["status"] == "KNOWN" and usable < 2:
            errors.append("V01_known_hazard_without_minimum_sensor_coverage")

    elif code == "V02":
        quality, age = x.get("modality_quality", {}), x.get("sensor_timestamp_age_s", {})
        usable = [k for k in quality if quality[k] >= .5 and age.get(k, float("inf")) <= .2]
        if len(usable) != x.get("usable_modality_count"):
            errors.append("V02_asynchronous_modality_count_mismatch")
        if gt["status"] == "KNOWN":
            if len(usable) < 3 or x.get("estimate_spread") is None or x["estimate_spread"] > .2:
                errors.append("V02_known_risk_without_sufficient_aligned_evidence")

    elif code == "M01":
        should_be_known = bool(x.get("water_surface_reference_known")) and x.get("camera_quality", 0) >= .25
        if (gt["status"] == "KNOWN") != should_be_known:
            errors.append("M01_reference_visibility_abstention_mismatch")
        if not 8 <= x.get("depth_measurement_noise_sigma_mm", -1) <= 43:
            errors.append("M01_visibility_noise_scale_out_of_range")

    elif code == "M02":
        if not x.get("wheel_speed_valid") and gt["status"] != "UNKNOWN":
            errors.append("M02_missing_wheel_speed_must_abstain")
        if gt["status"] == "KNOWN":
            value = gt.get("value") or {}
            evaluation = gt.get("evaluation_reference")
            if value.get("fault_injected") not in {"none", "imu_bias", "wheel_speed_dropout", "friction_mismatch"}:
                errors.append("M02_ground_truth_fault_state_invalid")
            if value.get("yaw_residual_rad_s") is None or not isinstance(evaluation, dict):
                errors.append("M02_known_record_missing_independent_yaw_reference")
            else:
                latent = max(float(evaluation.get("sensor_yaw_error_rad_s", 0.0)),
                             float(evaluation.get("friction_model_error_rad_s", 0.0)))
                if not _close(value["yaw_residual_rad_s"], latent, .002):
                    errors.append("M02_latent_yaw_residual_reference_mismatch")
                observed = x.get("imu_yaw_rate_rad_s")
                reference = x.get("reference_yaw_rate_rad_s")
                estimate = x.get("yaw_residual_estimate_rad_s")
                if observed is None or reference is None or estimate is None:
                    errors.append("M02_missing_observable_yaw_residual_estimate")
                elif not _close(estimate, abs(float(observed)-float(reference)), .002):
                    errors.append("M02_observable_yaw_residual_estimate_mismatch")
    return errors

def validate_semantic_records(rows: list[dict[str, Any]]) -> dict[str, Any]:
    errors = []
    if not rows:
        errors.append("dataset_empty")
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"row_{index}:record_not_object")
            continue
        for error in validate_semantic_record(row):
            errors.append(f"row_{index}:{error}")
    return {
        "status": "PASS" if not errors else "FAIL",
        "records_checked": len(rows),
        "topic_codes": sorted({r.get("topic_code") for r in rows if isinstance(r, dict)}),
        "errors": errors,
        "scope": "Topic-specific synthetic label/input consistency only; not model, real-world or physical validation.",
        "training_authorized": False,
    }