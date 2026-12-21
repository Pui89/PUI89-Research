"""Machine-readable frozen experiment protocol registry for all Section 1 topics.

This registry defines experiment controls; it does not establish novelty, authorize
training, or claim that any experiment has been run.
"""
from __future__ import annotations

from typing import Any

REGISTRY_VERSION = "pui89.section1.protocol-registry.v1"
TRAINING_AUTHORIZED = False

PROTOCOLS: dict[str, dict[str, Any]] = {
    "C01": {
        "product": "Coconut Harvest AI",
        "unit": "rendered coconut appearance instance",
        "estimand": "four-group observable external appearance classification; not biological maturity",
        "ground_truth": "synthetic_material_parameters_and_deterministic_four_bin_rule",
        "baselines": ["deterministic_rule", "compact_image_classifier", "illumination_robust_classifier"],
        "ablations": ["illumination", "viewpoint", "texture", "occlusion", "ambiguous_boundaries"],
        "metrics": ["macro_f1", "balanced_accuracy", "per_group_recall", "calibration_error", "abstention_coverage"],
        "prohibited_claims": ["biological_maturity", "harvest_readiness", "cultivar_identification"],
    },
    "C02": {
        "product": "Coconut Harvest AI",
        "unit": "multi-view coconut scene",
        "estimand": "occlusion-aware 3D centre localization from calibrated multi-view observations",
        "ground_truth": "known_3d_geometry_and_calibrated_projection",
        "baselines": ["single_view_triangulation", "multi_view_least_squares", "visibility_weighted_reconstruction"],
        "ablations": ["visible_view_count", "occlusion_pattern", "pixel_noise", "intrinsic_calibration_error", "baseline_geometry"],
        "metrics": ["3d_centre_error_m", "range_mae_m", "reprojection_error_px", "valid_prediction_coverage"],
        "prohibited_claims": ["physical_harvester_accuracy", "unmeasured_camera_calibration"],
    },
    "S01": {
        "product": "PUI89 Sentinel",
        "unit": "terrain patch × declared robot configuration",
        "estimand": "robot-conditioned geometric traversability under an explicit synthetic envelope",
        "ground_truth": "terrain_geometry_and_declared_robot_limits",
        "baselines": ["declared_envelope_rule", "geometry_only_classifier", "uncertainty_aware_classifier"],
        "ablations": ["slope", "roughness", "step_height", "footprint_clearance", "friction", "robot_configuration"],
        "metrics": ["macro_f1", "balanced_accuracy", "false_safe_rate", "calibration_error", "risk_coverage"],
        "prohibited_claims": ["real_robot_traversability", "unvalidated_friction_estimation", "safety_certification"],
    },
    "S02": {
        "product": "PUI89 Sentinel",
        "unit": "continuous vibration episode",
        "estimand": "separation of terrain excitation, robot anomaly and sensor fault",
        "ground_truth": "declared_simulator_excitation_component_fault_and_sensor_fault_states",
        "baselines": ["time_domain_features", "frequency_domain_features", "physics_residual"],
        "ablations": ["terrain_excitation", "robot_fault", "sensor_bias", "sensor_drift", "dropout", "synchronization"],
        "metrics": ["source_attribution_macro_f1", "event_recall", "false_alarm_rate", "unknown_rate"],
        "prohibited_claims": ["calibrated_robot_vibration", "physical_fault_diagnosis"],
    },
    "H01": {
        "product": "AI HOME",
        "unit": "identity-free room-time window",
        "estimand": "occupancy state without identity inference or persistent identity features",
        "ground_truth": "synthetic_agent_presence_and_room_geometry",
        "baselines": ["motion_only", "thermal_only", "late_fusion"],
        "ablations": ["room_layout", "occlusion", "sensor_dropout", "sensitive_zone_masking", "cross_room_shift"],
        "metrics": ["macro_f1", "balanced_accuracy", "calibration_error", "coverage", "privacy_policy_violations"],
        "prohibited_claims": ["person_identity", "biometric_recognition", "identity_tracking"],
    },
    "H02": {
        "product": "AI HOME",
        "unit": "hazard episode × sensor condition",
        "estimand": "fault-aware evidence assessment for multimodal home hazards with abstention",
        "ground_truth": "simulated_physical_event_state_and_injected_sensor_fault_state",
        "baselines": ["single_modality", "majority_evidence", "fault_aware_fusion"],
        "ablations": ["sensor_fault", "stale_data", "missing_modality", "threshold_shift", "conflicting_evidence"],
        "metrics": ["hazard_recall", "false_alarm_rate", "macro_f1", "unknown_rate", "risk_coverage"],
        "prohibited_claims": ["certified_fire_or_leak_detection", "real_home_safety_performance"],
    },
    "N01": {
        "product": "AI NOMAD",
        "unit": "complete luggage-handling trajectory",
        "estimand": "handling-event class and event timing from inertial/contact evidence",
        "ground_truth": "simulator_rigid_body_event_state_and_contact_impulse",
        "baselines": ["threshold_imu", "event_window_features", "multimodal_fusion"],
        "ablations": ["payload_mass", "orientation", "overlapping_events", "contact_impulse", "timestamp_skew"],
        "metrics": ["event_macro_f1", "onset_error_s", "offset_error_s", "impact_exposure_mae"],
        "prohibited_claims": ["damage_prediction", "validated_luggage_drop_protection"],
    },
    "N02": {
        "product": "AI NOMAD",
        "unit": "complete thermal operating trajectory",
        "estimand": "cooling-degradation evidence from healthy-model residuals under declared workload and control",
        "ground_truth": "lumped_thermal_rc_state_and_injected_degradation_parameters",
        "baselines": ["healthy_rc_residual", "alternative_rc_residual", "energy_aware_control_baseline"],
        "ablations": ["ambient_temperature", "workload", "thermal_resistance", "fan_efficiency", "airflow_obstruction", "sensor_fault"],
        "metrics": ["degradation_macro_f1", "residual_mae_c", "detection_delay_s", "fan_energy_wh", "unknown_rate"],
        "prohibited_claims": ["validated_luggage_thermal_safety", "physical_cooling_performance"],
    },
    "V01": {
        "product": "PUI89 AI Global SUV",
        "unit": "vehicle-centred road/water scene",
        "estimand": "road and water hazard state from geometry with adverse-condition observations",
        "ground_truth": "latent_road_water_geometry_and_vehicle_state",
        "baselines": ["camera_geometry", "range_proxy", "fused_hazard_rule"],
        "ablations": ["visibility", "water_depth", "friction", "range_noise", "modality_quality"],
        "metrics": ["hazard_macro_f1", "depth_mae_mm", "time_to_collision_error_s", "false_safe_rate"],
        "prohibited_claims": ["700mm_wading_validation", "vehicle_safety_certification", "real_sensor_range_accuracy"],
    },
    "V02": {
        "product": "PUI89 AI Global SUV",
        "unit": "asynchronous multimodal risk window",
        "estimand": "fault-aware vehicle risk estimation with evidence sufficiency and abstention",
        "ground_truth": "latent_hazard_state_and_injected_timestamp_quality_faults",
        "baselines": ["latest_sample", "timestamp_gated_fusion", "fault_aware_abstention"],
        "ablations": ["timestamp_skew", "dropout", "modality_disagreement", "quality_threshold", "sensor_age"],
        "metrics": ["risk_macro_f1", "calibration_error", "risk_error", "unknown_rate", "risk_coverage"],
        "prohibited_claims": ["autonomous_driving_safety", "real_vehicle_validation"],
    },
    "M01": {
        "product": "AI Step-Through Scooter",
        "unit": "rider-view water/road scene",
        "estimand": "water-depth and mobility-hazard evidence under visibility-dependent observation noise",
        "ground_truth": "synthetic_water_surface_and_road_geometry",
        "baselines": ["geometric_depth", "visibility_aware_depth", "hazard_threshold_rule"],
        "ablations": ["visibility", "surface_reference", "water_current", "edge_clearance", "depth_noise"],
        "metrics": ["depth_mae_mm", "hazard_recall", "false_safe_rate", "unknown_rate"],
        "prohibited_claims": ["safe_riding_advice", "validated_flood_crossing_limit"],
    },
    "M02": {
        "product": "AI Step-Through Scooter",
        "unit": "two-wheel dynamics episode",
        "estimand": "stability-anomaly evidence under declared simplified dynamics and sensor faults",
        "ground_truth": "declared_reference_dynamics_and_injected_sensor_fault_state",
        "baselines": ["yaw_residual_rule", "imu_wheel_fusion", "fault_aware_residual"],
        "ablations": ["imu_bias", "wheel_speed_dropout", "friction_mismatch", "speed", "steering"],
        "metrics": ["anomaly_macro_f1", "residual_mae", "detection_delay_s", "unknown_rate"],
        "prohibited_claims": ["motorcycle_safety_model", "physical_stability_validation"],
    },
}


def validate_protocol_registry(protocols: dict[str, dict[str, Any]] | None = None) -> dict[str, Any]:
    """Fail-closed structural audit; does not validate scientific truth or run experiments."""
    registry = PROTOCOLS if protocols is None else protocols
    required = {"product", "unit", "estimand", "ground_truth", "baselines", "ablations", "metrics", "prohibited_claims"}
    errors: list[str] = []
    expected = set(PROTOCOLS)
    actual = set(registry)
    if actual != expected:
        errors.append(f"topic coverage mismatch: missing={sorted(expected-actual)} extra={sorted(actual-expected)}")
    for code in sorted(actual):
        item = registry[code]
        missing = sorted(required - set(item)) if isinstance(item, dict) else sorted(required)
        if missing:
            errors.append(f"{code}: missing fields {missing}")
            continue
        for field in ("product", "unit", "estimand", "ground_truth"):
            if not isinstance(item[field], str) or not item[field].strip():
                errors.append(f"{code}: {field} must be a non-empty string")
        for field in ("baselines", "ablations", "metrics", "prohibited_claims"):
            values = item[field]
            if not isinstance(values, list) or not values or any(not isinstance(x, str) or not x.strip() for x in values):
                errors.append(f"{code}: {field} must be a non-empty list of non-empty strings")
            elif len(values) != len(set(values)):
                errors.append(f"{code}: {field} contains duplicates")
    return {
        "registry_version": REGISTRY_VERSION,
        "topic_count_expected": len(expected),
        "topic_count_found": len(actual),
        "product_count": len({item.get("product") for item in registry.values() if isinstance(item, dict)}),
        "status": "PASS" if not errors else "FAIL",
        "errors": errors,
        "training_authorized": False,
        "experiments_executed": False,
        "novelty_cleared": False,
    }
