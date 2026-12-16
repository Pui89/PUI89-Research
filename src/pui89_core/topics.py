"""Canonical topic metadata for the PUI89 6-product / 12-topic portfolio.

Topic identity and scope are governed by:
docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md

This module is a compact runtime index. It does not assert that any topic
has been trained, tested, or validated.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Topic:
    code: str
    product: str
    title: str
    target: str
    label_source: str


TOPICS = (
    Topic("C01", "Coconut Harvest AI", "Automatic Coconut Appearance-Group Classification under Visual Variations", "appearance_group", "synthetic appearance parameters and deterministic appearance-group rules"),
    Topic("C02", "Coconut Harvest AI", "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction", "3d_localization", "known 3D object geometry, transforms, camera calibration and rendered depth"),
    Topic("S01", "PUI89 Sentinel", "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation", "robot_conditioned_traversability", "terrain mesh, height map, contact/support state and declared robot configuration"),
    Topic("S02", "PUI89 Sentinel", "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies", "disturbance_vs_robot_anomaly", "simulator dynamics, contact forces, injected faults and deterministic event rules"),
    Topic("H01", "AI HOME", "Privacy-Preserving Identity-Free Occupancy Estimation", "identity_free_occupancy", "simulator occupancy geometry, agent positions, obstacle geometry and sensor state"),
    Topic("H02", "AI HOME", "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment", "home_hazard_evidence_state", "simulator hazard/event state, physical-source parameters, sensor response and injected faults"),
    Topic("N01", "AI NOMAD", "Luggage Handling-Event Reconstruction from Multimodal Sensor Data", "luggage_handling_event", "rigid-body simulator state, contact events/impulses, sensor transforms and deterministic event rules"),
    Topic("N02", "AI NOMAD", "Privacy-Preserving Context-Aware Travel Environment Perception", "travel_free_space_and_dynamic_obstacles", "simulator scene/free-space geometry, obstacle position/velocity, camera pose and occlusion"),
    Topic("V01", "PUI89 AI Global SUV", "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions", "road_water_hazard_state", "road elevation, water-surface geometry, camera calibration and simulator hazard state"),
    Topic("V02", "PUI89 AI Global SUV", "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention", "fault_aware_vehicle_risk_state", "simulator world/vehicle state, timestamps, calibration state and injected sensor faults"),
    Topic("M01", "AI Step-Through Scooter", "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment", "rider_view_water_depth_and_hazard", "road profile/elevation, water-surface geometry and calibrated rider-view camera pose"),
    Topic("M02", "AI Step-Through Scooter", "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults", "two_wheel_instability_vs_sensor_fault", "simulator vehicle/rider state, contact state, inputs, parameters and deterministic instability rules"),
)
TOPIC_BY_CODE = {topic.code: topic for topic in TOPICS}


def get_topic(code: str) -> Topic:
    try:
        return TOPIC_BY_CODE[code.upper()]
    except KeyError as exc:
        raise ValueError(f"Unknown PUI89 topic code: {code}") from exc
