"""Single shared registry: six pipeline families mapped to all 12 PUI89 topics."""
from .pipeline_contracts import ExperimentRoute

PIPELINES = {
 "video": {"inputs": ("mp4","mov","mkv","avi","image_sequence"), "outputs": ("frame_ref","timestamp_ms","video_metadata"), "description": "Decode/validate video and preserve source timestamps."},
 "segmentation": {"inputs": ("image","frame_ref","mask","polygon","rle"), "outputs": ("label_map_ref","instance_map_ref","annotation_qc"), "description": "Validate semantic/instance masks, class maps and annotation quality."},
 "temporal": {"inputs": ("timestamped_observation","track","state_sequence"), "outputs": ("ordered_window","history_context","future_target_ref"), "description": "Build causal windows, tracks and future targets without temporal leakage."},
 "depth": {"inputs": ("depth_map","rgbd","stereo_depth"), "outputs": ("depth_ref","unit","validity_mask","calibration_ref"), "description": "Validate metric units, calibration, invalid pixels and alignment."},
 "lidar": {"inputs": ("pcd","ply","las","bin","pointcloud"), "outputs": ("pointcloud_ref","frame_id","unit","calibration_ref"), "description": "Validate point-cloud schema, coordinate frame, units and calibration."},
 "rosbag": {"inputs": ("ros2_bag","mcap","db3"), "outputs": ("topic_index","timestamped_messages","sensor_metadata"), "description": "Extract ROS 2 topics/messages via optional rosbag2_py or MCAP reader."},
 "sensor_fusion": {"inputs": ("timestamp_aligned_modalities","calibrated_features","common_frame"), "outputs": ("fused_feature_vector","sync_quality","calibration_ref"), "description": "Synchronize calibrated multi-sensor features and train/evaluate CPU fusion baselines."},
}
ROUTES = {
 "P01": ("coconut-harvest-ai","classification+detection",("video","segmentation","temporal"),("macro_f1","per_class_recall","ece")),
 "P02": ("coconut-harvest-ai","instance_detection+3d_localisation",("video","segmentation","temporal","depth","lidar"),("ap50_95","count_mae","3d_position_error_m")),
 "P03": ("ai-home","identity_free_hazard_perception",("video","segmentation","temporal"),("hazard_recall","false_alarm_rate","privacy_audit_pass")),
 "P04": ("ai-home","navigation_state_estimation",("video","segmentation","temporal","depth","lidar","rosbag","sensor_fusion"),("navigation_success","minimum_clearance","safe_hold_recall")),
 "P05": ("sentinel","terrain_and_slip_perception",("video","segmentation","temporal","depth","lidar","rosbag","sensor_fusion"),("miou","obstacle_recall","slip_auprc")),
 "P06": ("sentinel","stability_event_prediction",("temporal","rosbag"),("auroc","auprc","lead_time_ms")),
 "P07": ("ai-nomad","traversability_perception",("video","segmentation","temporal","depth","lidar"),("miou","traversability_macro_f1","calibration_error")),
 "P08": ("ai-nomad","wheel_terrain_failure_prediction",("temporal","depth","lidar","rosbag","sensor_fusion"),("event_auprc","failure_lead_time_s","false_alarm_per_hour")),
 "P09": ("global-suv","temporal_road_hazard_world_model",("video","segmentation","temporal","depth","lidar","rosbag","sensor_fusion"),("map","track_idf1","forecast_ade_fde","ece")),
 "P10": ("global-suv","evidence_conditioned_risk_assessment",("video","segmentation","temporal"),("selective_risk","coverage","false_safe_rate")),
 "P11": ("step-through-scooter","flood_hazard_and_depth_estimation",("video","segmentation","temporal","depth","rosbag","sensor_fusion"),("miou","depth_mae_cm","unsafe_hazard_recall")),
 "P12": ("step-through-scooter","action_conditioned_future_state_prediction",("temporal","rosbag","sensor_fusion"),("ade_fde","state_rmse","risk_auprc")),
}
def get_route(workstream_id: str) -> ExperimentRoute:
    if workstream_id not in ROUTES: raise ValueError(f"Unknown workstream: {workstream_id}")
    product, task, families, metrics = ROUTES[workstream_id]
    return ExperimentRoute(workstream_id, product, task, families, f"PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0:{workstream_id}", metrics)
def validate_registry():
    if set(ROUTES) != {f"P{i:02d}" for i in range(1,13)}: raise ValueError("P01-P12 route coverage incomplete")
    for route in ROUTES.values():
        if not route[2] or any(f not in PIPELINES for f in route[2]): raise ValueError("invalid pipeline family route")
    return {"pipeline_families": len(PIPELINES), "workstreams": len(ROUTES), "products": len(set(v[0] for v in ROUTES.values()))}
