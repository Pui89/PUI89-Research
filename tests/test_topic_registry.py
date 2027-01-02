from pui89_core.topics import TOPICS, TOPIC_BY_CODE, get_topic
from pui89_core.synthetic_semantics import EXPECTED_TARGETS


EXPECTED = {
    "C01": ("Coconut Harvest AI", "Automatic Coconut Appearance-Group Classification under Visual Variations"),
    "C02": ("Coconut Harvest AI", "Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction"),
    "S01": ("PUI89 Sentinel", "Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation"),
    "S02": ("PUI89 Sentinel", "Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies"),
    "H01": ("AI HOME", "Privacy-Preserving Identity-Free Occupancy Estimation"),
    "H02": ("AI HOME", "Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment"),
    "N01": ("AI NOMAD", "Luggage Handling-Event Reconstruction from Multimodal Sensor Data"),
    "N02": ("AI NOMAD", "Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage"),
    "V01": ("PUI89 AI Global SUV", "Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions"),
    "V02": ("PUI89 AI Global SUV", "Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention"),
    "M01": ("AI Step-Through Scooter", "Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment"),
    "M02": ("AI Step-Through Scooter", "Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults"),
}


def test_python_registry_has_exactly_twelve_canonical_topics():
    assert len(TOPICS) == 12
    assert set(TOPIC_BY_CODE) == set(EXPECTED)
    for code, (product, title) in EXPECTED.items():
        topic = get_topic(code)
        assert topic.product == product
        assert topic.title == title
        assert topic.target == EXPECTED_TARGETS[code]
        assert topic.label_source


def test_nomad_n02_is_only_the_canonical_thermal_topic():
    n02 = get_topic("N02")
    assert "Thermal-Model Residual-Based" in n02.title
    assert n02.target == "cooling_degradation_and_energy_aware_control"
    assert "thermal-network" in n02.label_source
    assert "Travel" not in n02.title
    assert "Privacy-Aware" not in n02.title


def test_topic_lookup_is_case_insensitive_and_unknown_ids_fail_closed():
    assert get_topic("c01") == get_topic("C01")
    try:
        get_topic("X99")
    except ValueError as exc:
        assert "Unknown PUI89 topic code" in str(exc)
    else:
        raise AssertionError("unknown topic IDs must be rejected")
