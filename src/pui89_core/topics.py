"""Canonical registry for the 12 PUI89 research topics."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Topic:
    code: str
    product: str
    title: str
    target: str
    label_source: str

TOPICS = (
    Topic("C01", "Coconut Harvest AI", "Automatic Coconut Appearance-Stage Classification", "appearance_group", "synthetic appearance attributes"),
    Topic("C02", "Coconut Harvest AI", "Multi-View Coconut Localization", "localization_valid", "synthetic camera geometry"),
    Topic("S01", "PUI89 Sentinel", "Terrain Perception and Uncertainty-Aware Traversability", "traversability", "synthetic terrain geometry and robot limits"),
    Topic("S02", "PUI89 Sentinel", "Vibration and Sensor-Anomaly Assessment", "signal_anomaly", "synthetic signal parameters"),
    Topic("H01", "AI HOME", "Privacy-Aware Visual Event Processing", "privacy_action", "synthetic scene/privacy state"),
    Topic("H02", "AI HOME", "Multisensor Home-Risk Monitoring", "home_risk", "synthetic sensor thresholds"),
    Topic("N01", "AI NOMAD", "Luggage Localization and Motion Safety", "motion_safety", "synthetic trajectory geometry"),
    Topic("N02", "AI NOMAD", "Privacy-Aware Travel Event Detection", "travel_event", "synthetic event state"),
    Topic("V01", "PUI89 AI Global SUV", "Road and Flood-Scenario Risk Estimation", "vehicle_risk", "synthetic road and water geometry"),
    Topic("V02", "PUI89 AI Global SUV", "Vehicle Sensor-Fusion Safety Assessment", "sensor_consistency", "synthetic sensor agreement"),
    Topic("M01", "AI Step-Through Scooter", "Scooter Energy and Assist-State Modeling", "assist_state", "synthetic energy and load model"),
    Topic("M02", "AI Step-Through Scooter", "Water and Surface-Risk Assessment", "surface_risk", "synthetic water and surface geometry"),
)
TOPIC_BY_CODE = {topic.code: topic for topic in TOPICS}

def get_topic(code: str) -> Topic:
    try:
        return TOPIC_BY_CODE[code.upper()]
    except KeyError as exc:
        raise ValueError(f"Unknown PUI89 topic code: {code}") from exc
