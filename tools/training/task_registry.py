"""PUI89 task contracts. No model weights, inference backend, or training code is bundled."""
from dataclasses import dataclass
from typing import Dict, Tuple

@dataclass(frozen=True)
class TaskContract:
    workstream_id: str
    product_id: str
    task_type: str
    required_modalities: Tuple[str, ...]
    primary_metrics: Tuple[str, ...]
    output_fields: Tuple[str, ...]

TASKS: Dict[str, TaskContract] = {
    "P01": TaskContract("P01","coconut-harvest-ai","classification+detection",("rgb",),("macro_f1","per_class_recall","ece"),("fruit_instance_id","maturity_label","confidence","abstain")),
    "P02": TaskContract("P02","coconut-harvest-ai","instance_detection+3d_localisation",("rgb","depth_or_pointcloud"),("ap50_95","count_mae","3d_position_error_m"),("instance_id","count","position_3d","uncertainty")),
    "P03": TaskContract("P03","ai-home","identity_free_hazard_perception",("rgb_or_rgbd",),("hazard_recall","false_alarm_rate","privacy_audit_pass"),("hazard_class","region","severity","identity_data_absent")),
    "P04": TaskContract("P04","ai-home","navigation_state_estimation",("rgbd_or_lidar","pose"),("navigation_success","minimum_clearance","safe_hold_recall"),("free_space","occupancy","safe_hold","uncertainty")),
    "P05": TaskContract("P05","sentinel","terrain_and_slip_perception",("rgbd_or_lidar","imu"),("miou","obstacle_recall","slip_auprc"),("terrain_class","obstacle","slip_risk","confidence")),
    "P06": TaskContract("P06","sentinel","stability_event_prediction",("imu","joint_or_contact_state"),("auroc","auprc","lead_time_ms"),("stability_state","risk_horizon_ms","safe_hold","uncertainty")),
    "P07": TaskContract("P07","ai-nomad","traversability_perception",("rgbd_or_lidar",),("miou","traversability_macro_f1","calibration_error"),("traversability","clearance_mm","uncertainty")),
    "P08": TaskContract("P08","ai-nomad","wheel_terrain_failure_prediction",("wheel_odometry","imu","terrain_context"),("event_auprc","failure_lead_time_s","false_alarm_per_hour"),("wheel_slip","traction_state","failure_risk","uncertainty")),
    "P09": TaskContract("P09","global-suv","temporal_road_hazard_world_model",("camera_sequence","vehicle_state","weather_context"),("map","track_idf1","forecast_ade_fde","ece"),("hazard_tracks","future_state","risk","evidence_refs")),
    "P10": TaskContract("P10","global-suv","evidence_conditioned_risk_assessment",("evidence_bundle",),("selective_risk","coverage","false_safe_rate"),("claim","supporting_evidence","counter_evidence","decision","abstain_reason")),
    "P11": TaskContract("P11","step-through-scooter","flood_hazard_and_depth_estimation",("camera","depth_reference_or_calibration"),("miou","depth_mae_cm","unsafe_hazard_recall"),("water_region","depth_cm","risk","uncertainty")),
    "P12": TaskContract("P12","step-through-scooter","action_conditioned_future_state_prediction",("past_state","action_context","road_weather"),("ade_fde","state_rmse","risk_auprc"),("future_state","risk","uncertainty","abstain")),
}

def get_task(workstream_id: str) -> TaskContract:
    try:
        return TASKS[workstream_id]
    except KeyError as exc:
        raise ValueError(f"Unknown PUI89 workstream: {workstream_id}") from exc
