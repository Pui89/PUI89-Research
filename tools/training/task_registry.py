"""Canonical PUI89 task contracts for the 12 active research topics.

This registry describes research task inputs, deterministic GT provenance and
candidate baseline families. It does not implement model adapters, approve
datasets, authorize training, or establish experimental performance.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Dict, Tuple

@dataclass(frozen=True)
class TaskContract:
    topic_id: str
    product_id: str
    canonical_title: str
    task_type: str
    required_modalities: Tuple[str, ...]
    primary_metrics: Tuple[str, ...]
    output_fields: Tuple[str, ...]
    ground_truth_source: str
    candidate_baseline_family: str
    adapter_status: str = "NOT_IMPLEMENTED"
    training_authorized: bool = False
    human_annotation_allowed: bool = False
    pseudo_labels_allowed: bool = False

TASKS: Dict[str, TaskContract] = {
    "C01": TaskContract("C01","coconut-harvest-ai","Automatic Coconut Appearance-Group Classification under Visual Variations","appearance_group_classification",("rgb_image_or_video","calibrated_colour_reference","appearance_metadata"),("macro_f1","per_group_recall","ece","brier_score","unknown_rate"),("appearance_group","visibility","uncertainty","abstain_reason"),"synthetic_material_parameters_and_deterministic_appearance_rules","deterministic_colourimetry_then_numeric_feature_classifier",adapter_status="IMPLEMENTED_METADATA_PILOT_NOT_RUNTIME_VERIFIED"),
    "C02": TaskContract("C02","coconut-harvest-ai","Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction","3d_localization_and_geometry_reconstruction",("multi_view_rgb","depth_or_point_cloud","camera_intrinsics_extrinsics"),("3d_position_error_m","range_mae_m","reprojection_error_px","visibility_recall"),("target_center_3d","range_m","visibility","occlusion","uncertainty"),"known_3d_geometry_camera_transforms_and_rendered_depth","geometry_only_reference_then_3d_regression"),
    "S01": TaskContract("S01","sentinel","Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation","robot_conditioned_traversability",("terrain_mesh_or_heightmap","rgbd_or_lidar","robot_configuration","contact_support_state"),("macro_f1","traversability_recall","geometric_error","ece","unknown_rate"),("terrain_properties","traversability","support_margin","uncertainty"),"terrain_mesh_contact_support_state_and_declared_robot_limits","deterministic_geometry_physics_reference"),
    "S02": TaskContract("S02","sentinel","Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies","temporal_vibration_source_separation",("synchronized_imu","joint_and_foot_contact","body_pose","terrain_excitation","injected_fault_state"),("auroc","auprc","false_alarm_per_hour","event_f1","calibration_error"),("terrain_excitation_component","robot_anomaly","fault_state","uncertainty"),"simulator_dynamics_contact_forces_and_independently_injected_faults","physics_residual_reference_then_temporal_model"),
    "H01": TaskContract("H01","ai-home","Privacy-Preserving Identity-Free Occupancy Estimation","identity_free_occupancy_estimation",("privacy_minimised_depth_or_rgbd","thermal_or_range","room_geometry","sensor_state"),("occupancy_f1","count_mae","privacy_leakage","unknown_rate"),("occupancy_state","anonymous_count","privacy_state","uncertainty"),"simulator_occupancy_geometry_anonymous_agent_positions_and_sensor_state","geometry_counter_reference_then_numeric_classifier"),
    "H02": TaskContract("H02","ai-home","Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment","multimodal_hazard_evidence_assessment",("water_leak_sensor","smoke_or_air_sensor","temperature","electrical_current","humidity","sensor_health_and_timestamps"),("hazard_recall","false_alarm_rate","evidence_coverage","abstention_quality","brier_score"),("hazard_evidence_state","sensor_faults","conflict_state","unknown_reason"),"simulator_physical_hazard_state_sensor_response_and_injected_faults","deterministic_evidence_rule_baseline_then_multimodal_classifier",adapter_status="IMPLEMENTED_METADATA_PILOT_NOT_RUNTIME_VERIFIED"),
    "N01": TaskContract("N01","ai-nomad","Luggage Handling-Event Reconstruction from Multimodal Sensor Data","luggage_handling_event_reconstruction",("imu_acceleration_angular_velocity","contact_impulse","orientation","payload","synchronized_timestamps"),("event_macro_f1","event_time_error_ms","impact_exposure_mae","unknown_rate"),("handling_event","event_time_s","impact_exposure","uncertainty"),"rigid_body_simulator_state_contact_events_impulses_and_sensor_transforms","physics_event_rule_baseline_then_temporal_event_model",adapter_status="IMPLEMENTED_METADATA_PILOT_NOT_RUNTIME_VERIFIED"),
    "N02": TaskContract("N02","ai-nomad","Privacy-Preserving Context-Aware Travel Environment Perception","travel_free_space_and_dynamic_obstacle_perception",("rgbd_or_depth","camera_pose","scene_geometry","dynamic_obstacle_state","occlusion"),("free_space_iou","obstacle_position_error_m","velocity_error_mps","privacy_leakage","ece"),("free_space","obstacle_position_velocity","occlusion","privacy_mask","uncertainty"),"simulator_scene_geometry_obstacle_state_camera_pose_and_occlusion","geometry_projection_reference_then_spatial_temporal_model"),
    "V01": TaskContract("V01","global-suv","Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions","road_water_geometry_and_hazard_perception",("road_video","calibrated_depth_or_range","road_elevation","water_surface","weather_visibility","vehicle_state"),("road_geometry_error_m","water_depth_mae_m","hazard_recall","false_alarm_rate","ece"),("road_geometry","water_surface","hazard_state","uncertainty"),"road_elevation_water_surface_geometry_camera_calibration_and_simulator_hazard_state","geometry_reference_then_perception_model"),
    "V02": TaskContract("V02","global-suv","Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention","asynchronous_multimodal_risk_and_abstention",("camera","radar","lidar","imu","wheel_speed","gnss_vehicle_state","per_sensor_timestamps"),("selective_risk","coverage","false_safe_rate","timestamp_error_ms","fault_detection_recall"),("risk_state","evidence_sufficiency","sensor_fault","time_uncertainty","abstain_reason"),"simulator_world_vehicle_state_timestamp_schedule_calibration_and_injected_faults","time_alignment_and_evidence_rule_baseline_then_fusion_model"),
    "M01": TaskContract("M01","step-through-scooter","Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment","rider_view_water_depth_and_two_wheel_hazard",("rider_view_rgb_or_stereo","calibrated_camera_pose","road_profile","water_surface_or_gauge"),("depth_mae_cm","waterline_error_px","hazard_recall","unknown_rate"),("water_depth_m","waterline","road_edge_relation","hazard_state","uncertainty"),"road_elevation_water_surface_geometry_camera_projection_and_independent_gauge_when_available","geometry_reference_then_depth_regression"),
    "M02": TaskContract("M02","step-through-scooter","Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults","two_wheel_stability_anomaly_under_sensor_faults",("imu","wheel_speed","steering_throttle_brake","rider_vehicle_state","contact_and_friction","sensor_fault_state"),("auroc","auprc","false_alarm_per_hour","instability_lead_time_ms","fault_separation_accuracy"),("stability_state","disturbance_state","sensor_fault","uncertainty"),"simulator_vehicle_rider_state_contact_inputs_physical_parameters_and_deterministic_dynamics","physics_dynamics_reference_then_temporal_anomaly_model"),
}

def get_task(topic_id: str) -> TaskContract:
    """Return the canonical contract; legacy P01-P12 identifiers are rejected."""
    try:
        return TASKS[topic_id]
    except KeyError as exc:
        raise ValueError(f"Unknown PUI89 canonical topic ID: {topic_id}") from exc
