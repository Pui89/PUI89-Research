"""Canonical PUI89 research task contracts. No model weights or training is implied."""
from dataclasses import dataclass
from typing import Dict, Tuple

@dataclass(frozen=True)
class TaskContract:
    topic_id: str
    product_id: str
    product: str
    title: str
    task_type: str
    required_modalities: Tuple[str, ...]
    primary_metrics: Tuple[str, ...]
    output_fields: Tuple[str, ...]

TASKS: Dict[str, TaskContract] = {
    "C01": TaskContract("C01","coconut-harvest-ai","Coconut Harvest AI","Automatic Coconut Appearance-Group Classification under Visual Variations","appearance_group_classification",("rgb",),("macro_f1","per_group_recall","ece","unknown_coverage"),("appearance_group","confidence","uncertainty","abstain")),
    "C02": TaskContract("C02","coconut-harvest-ai","Coconut Harvest AI","Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction","3d_localisation",("rgb","depth_or_pointcloud","camera_calibration"),("ap50_95","3d_position_error_m","reprojection_error","uncertainty_coverage"),("instance_id","position_3d","range_m","uncertainty","unknown")),
    "S01": TaskContract("S01","sentinel","PUI89 Sentinel","Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation","robot_conditioned_traversability",("rgbd_or_lidar","robot_configuration","contact_state"),("traversability_macro_f1","false_safe_rate","route_success","calibration_error"),("terrain_state","traversability","robot_envelope","uncertainty","unknown")),
    "S02": TaskContract("S02","sentinel","PUI89 Sentinel","Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies","vibration_source_attribution",("imu","joint_state","contact_force","timestamps"),("event_macro_f1","source_attribution_accuracy","detection_delay_ms","false_alarms"),("excitation_source","anomaly_event","fault_state","uncertainty","unknown")),
    "H01": TaskContract("H01","ai-home","AI HOME","Privacy-Preserving Identity-Free Occupancy Estimation","identity_free_occupancy",("depth_or_range","anonymous_presence_state","room_geometry"),("occupancy_f1","count_mae","transition_delay_s","identity_leakage_rate"),("occupancy_state","count","environment_state","uncertainty")),
    "H02": TaskContract("H02","ai-home","AI HOME","Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment","fault_aware_hazard_evidence",("water_sensor","humidity","temperature","electrical_load","timestamps"),("hazard_recall","false_alarm_rate","fault_detection_rate","evidence_state_accuracy"),("hazard_state","evidence_state","sensor_faults","supporting_evidence","abstain_reason")),
    "N01": TaskContract("N01","ai-nomad","AI NOMAD","Luggage Handling-Event Reconstruction from Multimodal Sensor Data","handling_event_reconstruction",("imu","contact_sensor","payload_state","timestamps"),("event_macro_f1","sequence_accuracy","timing_error_ms","impulse_error"),("handling_event","event_interval","impact_exposure","uncertainty","unknown")),
    "N02": TaskContract("N02","ai-nomad","AI NOMAD","Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage","thermal_residual_fault_detection_and_control",("temperature_sensors","fan_rpm","fan_current","power","workload","ambient_temperature"),("fault_auprc","detection_delay_s","thermal_prediction_rmse","energy_wh","temperature_limit_violations"),("thermal_state","model_residual","cooling_degradation","fan_command","load_safety_state","uncertainty")),
    "V01": TaskContract("V01","global-suv","PUI89 AI Global SUV","Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions","road_water_hazard_perception",("camera_sequence","depth_or_stereo","vehicle_pose","weather_context"),("hazard_recall","geometry_error","track_idf1","false_alarm_rate"),("road_geometry","water_region","hazard_tracks","uncertainty","unknown")),
    "V02": TaskContract("V02","global-suv","PUI89 AI Global SUV","Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention","asynchronous_fault_aware_risk",("camera","vehicle_state","timestamps","sensor_health","calibration"),("risk_auprc","false_safe_rate","calibration_error","abstention_coverage"),("risk_state","timestamp_uncertainty","sensor_conflict","evidence_refs","abstain_reason")),
    "M01": TaskContract("M01","step-through-scooter","AI Step-Through Scooter","Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment","rider_view_water_depth",("rider_view_camera","camera_calibration","road_profile","water_surface"),("depth_mae_cm","hazard_recall","miou","uncertainty_coverage"),("water_region","depth_cm","two_wheel_hazard_state","uncertainty","unknown")),
    "M02": TaskContract("M02","step-through-scooter","AI Step-Through Scooter","Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults","two_wheel_stability_anomaly",("imu","wheel_speed","steering_state","contact_state","timestamps"),("anomaly_auprc","false_alarm_rate","detection_lead_time_ms","fault_attribution_accuracy"),("stability_state","road_disturbance","sensor_fault","risk_horizon_ms","uncertainty")),
}

def get_task(topic_id: str) -> TaskContract:
    try:
        return TASKS[topic_id]
    except KeyError as exc:
        raise ValueError(f"Unknown PUI89 canonical topic: {topic_id}") from exc
