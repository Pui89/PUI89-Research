"""Canonical registry for the 12 PUI89 research topics.
Source of truth: PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md.
Legacy P01-P12 identifiers are not canonical topic IDs.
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
    Topic("C01", "Coconut Harvest AI", "Automatic Coconut Appearance-Group Classification under Visual Variations", "appearance_group", "synthetic appearance attributes, material properties and controlled illumination"),
    Topic("C02", "Coconut Harvest AI", "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction", "coconut_3d_pose", "synthetic scene geometry, camera calibration and occlusion state"),
    Topic("S01", "PUI89 Sentinel", "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation", "robot_conditioned_traversability", "terrain geometry, robot footprint, gait/capability limits and simulator state"),
    Topic("S02", "PUI89 Sentinel", "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies", "vibration_source", "known terrain excitation, actuator/structural fault injection and simulated sensor measurements"),
    Topic("H01", "AI HOME", "Privacy-Preserving Identity-Free Occupancy Estimation", "identity_free_occupancy", "synthetic occupancy state and scene geometry without identity labels"),
    Topic("H02", "AI HOME", "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment", "home_hazard_evidence", "simulator hazard state, deterministic rules and injected sensor faults"),
    Topic("N01", "AI NOMAD", "Luggage Handling-Event Reconstruction from Multimodal Sensor Data", "handling_event", "simulated event state, motion/contact geometry and sensor traces"),
    Topic("N02", "AI NOMAD", "Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage", "thermal_fault_and_control", "thermal-network physics, known heat inputs, ambient/workload state and simulated temperature/power measurements"),
    Topic("V01", "PUI89 AI Global SUV", "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions", "road_water_hazard", "synthetic road/water geometry, vehicle pose and controlled visibility/weather state"),
    Topic("V02", "PUI89 AI Global SUV", "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention", "asynchronous_vehicle_risk", "simulator event time, sensor timestamps, injected faults and deterministic risk state"),
    Topic("M01", "AI Step-Through Scooter", "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment", "rider_view_water_depth", "synthetic road-reference geometry, water surface/depth and camera pose"),
    Topic("M02", "AI Step-Through Scooter", "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults", "two_wheel_stability", "two-wheel dynamics, road excitation, simulated vehicle state and injected IMU faults"),
)
TOPIC_BY_CODE = {topic.code: topic for topic in TOPICS}

def get_topic(code: str) -> Topic:
    try:
        return TOPIC_BY_CODE[code.upper()]
    except KeyError as exc:
        raise ValueError(f"Unknown PUI89 topic code: {code}") from exc
