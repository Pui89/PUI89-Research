"""Canonical registry for the 12 proposed PUI89 research topics.

Source of truth: docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md
Registry membership does not imply novelty clearance or completed experiments.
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
    Topic("C01", "Coconut Harvest AI", "Automatic Coconut Appearance-Group Classification under Visual Variations", "appearance_group", "synthetic material/appearance parameters and deterministic rules"),
    Topic("C02", "Coconut Harvest AI", "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction", "3d_localization", "known 3D geometry, camera calibration and rendered depth"),
    Topic("S01", "PUI89 Sentinel", "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation", "traversability", "terrain geometry, contact/support state and declared robot configuration"),
    Topic("S02", "PUI89 Sentinel", "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies", "source_attribution", "simulator dynamics, contact forces and injected faults"),
    Topic("H01", "AI HOME", "Adaptive Household Activity and Appliance-State Estimation", "activity_and_appliance_state", "scripted simulator task/activity states, appliance state-machine transitions and deterministic sensor outputs"),
    Topic("H02", "AI HOME", "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment", "hazard_evidence", "simulator hazard state, sensor response and injected faults"),
    Topic("N01", "AI NOMAD", "Luggage Handling-Event Reconstruction from Multimodal Sensor Data", "handling_event", "rigid-body simulator state, contact events and aligned sensor measurements"),
    Topic("N02", "AI NOMAD", "Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage", "thermal_cooling_diagnosis", "deterministic thermal-network simulation, known heat inputs, boundary conditions and injected cooling faults"),
    Topic("V01", "PUI89 AI Global SUV", "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions", "road_water_hazard", "road elevation, water geometry and simulator hazard state"),
    Topic("V02", "PUI89 AI Global SUV", "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention", "vehicle_risk", "simulator state, timestamps, calibration and injected sensor faults"),
    Topic("M01", "AI Step-Through Scooter", "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment", "water_depth_hazard", "road profile, water-surface geometry and calibrated rider-view pose"),
    Topic("M02", "AI Step-Through Scooter", "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults", "stability_anomaly", "simulator vehicle/rider state, contact state and deterministic rules"),
)
TOPIC_BY_CODE = {topic.code: topic for topic in TOPICS}


def get_topic(code: str) -> Topic:
    try:
        return TOPIC_BY_CODE[code.upper()]
    except (AttributeError, KeyError) as exc:
        raise ValueError(f"Unknown PUI89 topic code: {code}") from exc
