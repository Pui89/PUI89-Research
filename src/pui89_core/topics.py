"""Canonical registry mirror for the 12 PUI89 research topics.

The dated canonical Markdown registry remains the authority. This Python
registry is a runtime mirror and is tested against the exact topic IDs,
products and working titles. Do not invent aliases or infer scope from old
topic definitions.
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
    Topic(
        "C01",
        "Coconut Harvest AI",
        "Automatic Coconut Appearance-Group Classification under Visual Variations",
        "external_appearance_group",
        "synthetic material/appearance parameters and deterministic appearance-group rules",
    ),
    Topic(
        "C02",
        "Coconut Harvest AI",
        "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction",
        "3d_harvest_target_localization",
        "known 3D geometry, calibrated camera projection, depth and visibility state",
    ),
    Topic(
        "S01",
        "PUI89 Sentinel",
        "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation",
        "robot_specific_traversability",
        "terrain mesh/height map, contact/support state and declared robot configuration",
    ),
    Topic(
        "S02",
        "PUI89 Sentinel",
        "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies",
        "terrain_induced_vs_robot_originated_vibration_source_attribution",
        "simulator dynamics, separated excitation components, contact state and injected faults",
    ),
    Topic(
        "H01",
        "AI HOME",
        "Privacy-Preserving Identity-Free Occupancy Estimation",
        "identity_free_occupancy_state",
        "anonymous simulator occupancy geometry, agent presence and sensor state",
    ),
    Topic(
        "H02",
        "AI HOME",
        "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment",
        "multimodal_home_hazard_evidence_state",
        "simulator hazard state, physical-source parameters, sensor response and injected faults",
    ),
    Topic(
        "N01",
        "AI NOMAD",
        "Luggage Handling-Event Reconstruction from Multimodal Sensor Data",
        "luggage_handling_event_reconstruction",
        "rigid-body simulator state, contact events/impulses and deterministic event rules",
    ),
    Topic(
        "N02",
        "AI NOMAD",
        "Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage",
        "cooling_degradation_and_energy_aware_control",
        "deterministic thermal-network state, known heat inputs, boundary conditions and injected cooling faults",
    ),
    Topic(
        "V01",
        "PUI89 AI Global SUV",
        "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions",
        "temporal_road_hazard_state",
        "road/water scene geometry, latent hazard state and calibrated observation model",
    ),
    Topic(
        "V02",
        "PUI89 AI Global SUV",
        "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention",
        "asynchronous_multimodal_vehicle_risk_evidence",
        "simulator world/vehicle state, source timestamps, calibration and injected sensor faults",
    ),
    Topic(
        "M01",
        "AI Step-Through Scooter",
        "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment",
        "rider_view_flood_hazard_assessment",
        "road profile, water-surface geometry, camera pose and visibility state",
    ),
    Topic(
        "M02",
        "AI Step-Through Scooter",
        "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults",
        "two_wheel_stability_anomaly_under_sensor_faults",
        "declared two-wheel dynamics, simulator state, contact state and injected sensor faults",
    ),
)

TOPIC_BY_CODE = {topic.code: topic for topic in TOPICS}


def get_topic(code: str) -> Topic:
    """Return a topic by canonical ID; reject unknown identifiers."""
    try:
        return TOPIC_BY_CODE[code.upper()]
    except (AttributeError, KeyError) as exc:
        raise ValueError(f"Unknown PUI89 topic code: {code}") from exc
