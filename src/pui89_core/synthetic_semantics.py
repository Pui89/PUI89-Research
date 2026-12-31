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
        "C01": {"appearance_score", "appearance_group"},
        "S01": {"slope_true_deg", "roughness_true_index", "step_height_true_m",
                "footprint_clearance_true_m", "surface_friction_true"},
        "C02": {"target_center_camera_m", "range_m", "reprojection_error_px"},
        "S02": {"simulator_latent_truth_audit_only", "gait_component_mps2", "terrain_component_mps2",
                "robot_anomaly_component_mps2", "sensor_noise_component_mps2", "terrain_event_indices",
                "robot_fault_type", "terrain_type", "sensor_fault_injected"},
        "H02": {"simulator_hazard_state"},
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
        latent = gt.get("simulator_latent_truth_audit_only")
        score = latent.get("appearance_score") if isinstance(latent, dict) else None
        if not isinstance(score, (int, float)) or not 0 <= score <= 1:
            errors.append("C01_missing_or_invalid_audit_only_appearance_score")
        elif gt["status"] == "KNOWN":
            expected = "appearance_group_" + str(1 + sum(score >= t for t in (.25,.5,.75)))
            if gt.get("value") != expected:
                errors.append("C01_appearance_group_rule_mismatch")
        elif min(abs(score-t) for t in (.25,.5,.75)) >= .013:
            errors.append("C01_unknown_not_near_declared_decision_boundary")
        for key in ("visible_hue_deg", "saturation", "brightness", "surface_texture_index"):
            if not isinstance(x.get(key), (int, float)):
                errors.append("C01_missing_camera_feature_observation")

    elif code == "C02":
        detections = x.get("projected_pixels", [])
        visible = len(detections) if isinstance(detections, list) else -1
        if visible != x.get("visible_views"):
            errors.append("C02_visible_detection_count_mismatch")
        if "occlusion_mask" in x or "target_geometry_known" in x:
            errors.append("C02_visibility_or_geometry_oracle_exposed")
        value = gt.get("value") or {}
        xyz = value.get("center_camera_m")
        if gt["status"] != "KNOWN" or not isinstance(xyz, list) or len(xyz) != 3 or xyz[2] <= 0:
            errors.append("C02_simulator_geometry_ground_truth_missing")
        if not isinstance(value.get("localization_valid"), bool):
            errors.append("C02_localization_validity_label_missing")
        if value.get("localization_valid") and (visible < 2 or not isinstance(value.get("reprojection_error_px"), (int, float)) or value["reprojection_error_px"] > 1.0):
            errors.append("C02_valid_localization_without_multiview_evidence")
        if not x.get("camera_calibration_known"):
            errors.append("C02_camera_calibration_must_be_declared")

    elif code == "S01":
        latent = gt.get("simulator_latent_truth_audit_only")
        if not isinstance(latent, dict):
            errors.append("S01_missing_audit_only_terrain_truth")
        else:
            expected = (latent.get("slope_true_deg", 999) <= 25
                        and latent.get("roughness_true_index", 999) <= .55
                        and latent.get("step_height_true_m", 999) <= .18
                        and latent.get("footprint_clearance_true_m", -1) >= .18
                        and latent.get("surface_friction_true", 0) >= .35)
            if not x.get("geometry_known") and gt["status"] != "UNKNOWN":
                errors.append("S01_unknown_geometry_must_abstain")
            if x.get("geometry_known") and gt["status"] == "KNOWN":
                if gt.get("value") != ("traversable" if expected else "non_traversable"):
                    errors.append("S01_declared_robot_limit_rule_mismatch")
        for key in ("slope_estimate_deg", "roughness_estimate_index",
                    "step_height_estimate_m", "footprint_clearance_estimate_m",
                    "friction_estimate"):
            if not isinstance(x.get(key), (int, float)):
                errors.append("S01_missing_noisy_terrain_observation")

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
        if not all(isinstance(row.get(key),str) and row.get(key) for key in ("episode_id","site_device_group_id","room_layout_group_id")):
            errors.append("H01_room_episode_and_site_device_group_ids_required")
        if gt["status"] == "KNOWN" and gt.get("value") not in {"occupied", "unoccupied"}:
            errors.append("H01_invalid_occupancy_label")
        if gt["status"] == "UNKNOWN" and not (x.get("motion_sensor_fault") and x.get("thermal_sensor_fault")):
            errors.append("H01_unknown_without_both_primary_sensor_faults")
        if x.get("motion_sensor_fault") != (x.get("motion_energy_index") is None):
            errors.append("H01_motion_fault_observation_mismatch")
        if x.get("thermal_sensor_fault") != (x.get("thermal_presence_index") is None):
            errors.append("H01_thermal_fault_observation_mismatch")
        nuisance_truth = gt.get("simulator_latent_truth_audit_only", {})
        for key in ("pet_motion","moving_curtain","heater_active","motionless_occupant","thermal_occlusion"):
            if not isinstance(nuisance_truth.get(key),bool):
                errors.append("H01_required_nuisance_truth_missing")
        if any(key in x for key in ("pet_motion_confounder","moving_curtain_confounder","heater_confounder",
                                    "motionless_occupant_case","thermal_occlusion_case")):
            errors.append("H01_simulator_nuisance_oracle_exposed")
        grid = x.get("tof_range_grid_m")
        if (not isinstance(grid, list) or len(grid) != 4
                or any(not isinstance(row, list) or len(row) != 4 for row in grid)):
            errors.append("H01_tof_range_grid_must_be_4x4")
        else:
            values = [value for row in grid for value in row]
            if any(value is not None and (
                    not isinstance(value, (int, float)) or not math.isfinite(float(value)) or value <= 0
            ) for value in values):
                errors.append("H01_tof_range_grid_contains_invalid_range")
            valid_count = sum(value is not None for value in values)
            if not _close(x.get("tof_range_coverage_fraction"), valid_count / 16.0, 1e-4):
                errors.append("H01_tof_grid_coverage_fraction_mismatch")
            if x.get("tof_sensor_fault") and valid_count:
                errors.append("H01_faulty_tof_sensor_must_abstain_with_empty_grid")
        if x.get("tof_range_grid_shape") != [4, 4]:
            errors.append("H01_tof_range_grid_shape_metadata_mismatch")
        if "tof_anonymous_range_count_proxy" in x:
            errors.append("H01_precomputed_count_proxy_must_not_replace_raw_range_grid")
        for key in ("motion_energy_index","thermal_presence_index"):
            if x.get(key) is not None and not 0.0 <= x[key] <= 1.0:
                errors.append("H01_sensor_observation_out_of_range")
        if x.get("room_layout_profile") not in {"compact_rectangular","wide_rectangular","open_plan","offset_l_shape"}:
            errors.append("H01_room_layout_profile_invalid")
        if not 12.0 <= float(x.get("room_area_m2",0)) <= 48.0:
            errors.append("H01_room_area_out_of_declared_range")
        if not 1.8 <= float(x.get("sensor_mount_height_m",0)) <= 2.6:
            errors.append("H01_sensor_mount_height_out_of_declared_range")
        if not .1 <= float(x.get("sensor_wall_offset_m",0)) <= .6:
            errors.append("H01_sensor_wall_offset_out_of_declared_range")

    elif code == "H02":
        names = ("water", "smoke", "temperature", "electrical", "humidity")
        faults, ages = x.get("sensor_fault", {}), x.get("sensor_age_ms", {})
        usable = sum(not faults.get(k, True) and ages.get(k, float("inf")) <= 1000 for k in names)
        if usable != x.get("usable_sensor_count"):
            errors.append("H02_usable_sensor_count_mismatch")
        if (gt["status"] == "KNOWN") != (usable >= 3):
            errors.append("H02_evidence_threshold_contract_mismatch")
        readings = x.get("sensor_readings", {})
        required_readings = {"water_level_mm", "smoke_ppm", "temperature_c", "electrical_current_a", "humidity_pct"}
        if not required_readings.issubset(readings):
            errors.append("H02_noisy_physical_sensor_readings_missing")
        if "observed_hazard_flags" in x or "cross_sensor_conflict" in x:
            errors.append("H02_thresholded_hazard_or_conflict_oracle_exposed")
        latent = gt.get("simulator_latent_truth_audit_only", {})
        hazard = (latent.get("water_leak") is True or latent.get("smoke_level", 0) > .25
                  or latent.get("temperature_c", 0) > 55
                  or latent.get("electrical_current_a", 0) > 18
                  or latent.get("humidity_pct", 0) > 85)
        expected = "hazard_supported" if hazard else "no_hazard_supported"
        if gt["status"] == "KNOWN" and gt.get("value") != expected:
            errors.append("H02_ground_truth_not_independent_latent_hazard_state")

    elif code == "N01":
        event = (gt.get("value") or {}).get("event_type")
        if event not in {"pickup", "set_down", "tilt", "impact", "rolling", "stationary"}:
            errors.append("N01_event_reconstruction_label_invalid")
        if x.get("contact_event") != (event in {"set_down", "impact"}):
            errors.append("N01_contact_event_physics_rule_mismatch")
        if event in {"pickup", "tilt", "rolling", "stationary"} and x.get("contact_impulse_ns") != 0:
            errors.append("N01_noncontact_event_has_contact_impulse")
    elif code == "N02":
        if gt["status"] == "KNOWN" and (gt.get("value") or {}).get("degradation_state") not in {
            "healthy", "heatsink_resistance_increase", "fan_efficiency_loss", "airflow_obstruction"
        }:
            errors.append("N02_degradation_state_label_invalid")
        if x.get("temperature_sensor_fault") or x.get("temperature_sensor_stale"):
            if gt["status"] != "UNKNOWN": errors.append("N02_faulty_or_stale_temperature_must_abstain")
        if not all(isinstance(row.get(key),str) and row.get(key) for key in ("thermal_group_id","thermal_parameter_set_id","episode_id")):
            errors.append("N02_thermal_parameter_and_episode_group_ids_required")
        if gt["status"] == "KNOWN":
            for key in ("core_temperature_telemetry_c","heatsink_temperature_telemetry_c",
                        "thermal_model_core_residual_c","thermal_model_heatsink_residual_c",
                        "fan_rpm","fan_current_a","airflow_proxy"):
                if not isinstance(x.get(key),(int,float)):
                    errors.append("N02_missing_observable_thermal_or_residual_channel")
            if x.get("residual_model_revision") != "nominal_two_node_rc_healthy_reference_v1":
                errors.append("N02_residual_model_revision_missing")
            trace=x.get("thermal_model_residual_trace_c")
            if not isinstance(trace,list) or len(trace)!=30 or any(not isinstance(pair,list) or len(pair)!=2 or any(not isinstance(v,(int,float)) for v in pair) for pair in trace):
                errors.append("N02_residual_trace_requires_30_numeric_pairs")
        elif any(x.get(key) is not None for key in
                 ("thermal_model_core_residual_c","thermal_model_heatsink_residual_c")):
            errors.append("N02_unavailable_residual_must_be_null")
        if not isinstance(x.get("fan_energy_wh"),(int,float)) or x["fan_energy_wh"]<0:
            errors.append("N02_invalid_fan_energy_integral")
        if ("healthy_reference_temperature_c" in x or "thermal_model_residual_c" in x
                or "thermal_model_core_residual_c" in (gt.get("value") or {})
                or "thermal_model_heatsink_residual_c" in (gt.get("value") or {})):
            errors.append("N02_reference_or_ground_truth_residual_shortcut_exposed")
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
        wheel_valid = x.get("wheel_speed_valid") is True
        if not all(isinstance(row.get(key),str) and row.get(key) for key in ("dynamics_group_id","vehicle_rider_parameter_set_id","road_condition_group_id","episode_id")):
            errors.append("M02_dynamics_road_and_episode_group_ids_required")
        if not wheel_valid and gt["status"] != "UNKNOWN":
            errors.append("M02_missing_wheel_speed_must_abstain")
        if wheel_valid and (not isinstance(x.get("front_wheel_speed_mps"),(int,float))
                            or not isinstance(x.get("rear_wheel_speed_mps"),(int,float))):
            errors.append("M02_front_rear_wheel_observations_missing")
        if not wheel_valid and (x.get("front_wheel_speed_mps") is not None
                                or x.get("rear_wheel_speed_mps") is not None):
            errors.append("M02_dropped_wheel_observation_must_be_null")
        if any(key in x for key in ("reference_yaw_rate_rad_s","yaw_residual_rad_s","sensor_quality",
                                    "left_wheel_speed_mps","right_wheel_speed_mps")):
            errors.append("M02_reference_or_wrong_axle_oracle_exposed")
        for key in ("imu_sample_timestamp_s","front_wheel_sample_timestamp_s",
                    "rear_wheel_sample_timestamp_s","sample_period_s"):
            if not isinstance(x.get(key),(int,float)):
                errors.append("M02_sensor_timestamp_missing")
        if isinstance(x.get("imu_sample_timestamp_s"),(int,float)):
            for key in ("front_wheel_sample_timestamp_s","rear_wheel_sample_timestamp_s"):
                if isinstance(x.get(key),(int,float)) and abs(x[key]-x["imu_sample_timestamp_s"]) > .02:
                    errors.append("M02_sensor_timestamp_skew_exceeds_contract")
        if gt["status"] == "KNOWN":
            value=gt.get("value") or {}
            if value.get("stability_state") not in {"stable","unstable"}:
                errors.append("M02_stability_state_invalid")
            for key in ("timestamped_imu_roll_rad","timestamped_imu_roll_rate_rad_s",
                        "timestamped_imu_yaw_rate_rad_s","steering_angle_rad","vehicle_speed_mps",
                        "surface_friction_estimate","contact_load_n","imu_roll_abs_peak_rad",
                        "imu_roll_rate_abs_peak_rad_s","imu_yaw_rate_abs_peak_rad_s",
                        "imu_roll_rms_rad","imu_roll_rate_rms_rad_s"):
                if not isinstance(x.get(key),(int,float)):
                    errors.append("M02_missing_dynamic_observation")
            if value.get("roll_angle_peak_rad") is None or value.get("roll_rate_peak_rad_s") is None:
                errors.append("M02_missing_latent_roll_trajectory_metric")
            if value.get("fault_injected") not in {"none","imu_bias","wheel_speed_dropout","friction_mismatch"}:
                errors.append("M02_fault_state_invalid")
            audit=gt.get("simulator_latent_truth_audit_only",{})
            for key in ("mass_kg","track_width_m","com_height_m","roll_inertia_kg_m2","wheelbase_m",
                        "speed_mps","surface_friction","steering_angle_rad"):
                if not isinstance(audit.get(key),(int,float)):
                    errors.append("M02_latent_physics_audit_missing")
        audit=gt.get("simulator_latent_truth_audit_only",{})
        scenario=audit.get("scenario_mode")
        if scenario not in {"nominal_stable","road_disturbance_only","instability","sensor_only_fault","sensor_dropout","randomized_exploratory"}:
            errors.append("M02_negative_control_scenario_missing_or_invalid")
        if scenario=="sensor_dropout" and gt["status"]!="UNKNOWN":
            errors.append("M02_sensor_dropout_must_abstain")
        if scenario=="road_disturbance_only" and gt["status"]=="KNOWN":
            value=gt.get("value") or {}
            if value.get("stability_state")!="stable" or value.get("fault_injected")!="none":
                errors.append("M02_road_disturbance_negative_control_failed")
        if scenario=="sensor_only_fault" and gt["status"]=="KNOWN":
            value=gt.get("value") or {}
            if value.get("stability_state")!="stable" or value.get("fault_injected")!="imu_bias":
                errors.append("M02_sensor_only_negative_control_failed")
        if scenario=="instability" and gt["status"]=="KNOWN":
            if (gt.get("value") or {}).get("stability_state")!="unstable":
                errors.append("M02_instability_positive_control_failed")
    return errors

def validate_semantic_records(rows: list[dict[str, Any]]) -> dict[str, Any]:
    errors = []
    if not rows:
        errors.append("dataset_empty")
    h01_episode_groups = {}
    h01_site_device_groups = {}
    n02_thermal_groups = {}
    m02_dynamics_groups = {}
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"row_{index}:record_not_object")
            continue
        for error in validate_semantic_record(row):
            errors.append(f"row_{index}:{error}")
        if row.get("topic_code") == "H01":
            gt = row.get("ground_truth") or {}
            audit = gt.get("simulator_latent_truth_audit_only") or {}
            episode_id = row.get("episode_id")
            group_id = row.get("site_device_group_id")
            episode_signature = (
                group_id, audit.get("heater_active"),
                audit.get("motion_sensor_bias_audit_only"),
                audit.get("thermal_sensor_bias_audit_only"),
            )
            if episode_id in h01_episode_groups and h01_episode_groups[episode_id] != episode_signature:
                errors.append(f"row_{index}:H01_episode_group_or_shared_confounder_inconsistent")
            h01_episode_groups[episode_id] = episode_signature
            site_device_signature = (row.get("site_id"), row.get("device_id"), row.get("room_layout_group_id"),
                                     audit.get("motion_sensor_bias_audit_only"),
                                     audit.get("thermal_sensor_bias_audit_only"))
            if group_id in h01_site_device_groups and h01_site_device_groups[group_id] != site_device_signature:
                errors.append(f"row_{index}:H01_site_device_group_identity_inconsistent")
            h01_site_device_groups[group_id] = site_device_signature
        elif row.get("topic_code") == "N02":
            group_id=row.get("thermal_group_id")
            signature=(row.get("thermal_parameter_set_id"),)
            if group_id in n02_thermal_groups and n02_thermal_groups[group_id] != signature:
                errors.append(f"row_{index}:N02_thermal_group_parameter_set_inconsistent")
            n02_thermal_groups[group_id]=signature
        elif row.get("topic_code") == "M02":
            group_id=row.get("dynamics_group_id")
            audit=(row.get("ground_truth") or {}).get("simulator_latent_truth_audit_only") or {}
            signature=tuple(audit.get(key) for key in ("mass_kg","track_width_m","com_height_m","roll_inertia_kg_m2","wheelbase_m","surface_friction","requested_lateral_accel_peak_mps2"))
            parameter_signature=signature[:6]
            if group_id in m02_dynamics_groups and m02_dynamics_groups[group_id] != parameter_signature:
                errors.append(f"row_{index}:M02_dynamics_group_parameters_inconsistent")
            m02_dynamics_groups[group_id]=parameter_signature
    return {
        "status": "PASS" if not errors else "FAIL",
        "records_checked": len(rows),
        "topic_codes": sorted({r.get("topic_code") for r in rows if isinstance(r, dict)}),
        "errors": errors,
        "scope": "Topic-specific synthetic label/input consistency only; not model, real-world or physical validation.",
        "training_authorized": False,
    }
