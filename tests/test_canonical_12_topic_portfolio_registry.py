import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
TOPICS=("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")
EXPECTED={
 "C01":"Automatic Coconut Appearance-Group Classification under Visual Variations",
 "C02":"Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction",
 "S01":"Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation",
 "S02":"Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies",
 "H01":"Privacy-Preserving Identity-Free Occupancy Estimation",
 "H02":"Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment",
 "N01":"Luggage Handling-Event Reconstruction from Multimodal Sensor Data",
 "N02":"Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage",
 "V01":"Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions",
 "V02":"Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention",
 "M01":"Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment",
 "M02":"Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults"
}
def read_json(path):
    return json.loads((ROOT/path).read_text(encoding="utf-8"))

def test_shared_ai_portfolio_has_exact_canonical_topics_and_72_workstreams():
    data=read_json("tools/shared_ai_core/portfolio_12x6.json")
    assert {row["id"]:row["title"] for row in data["topics"]}==EXPECTED
    assert data["topic_count"]==12 and data["workstream_count"]==72
    assert len(data["workstreams"])==72
    assert all(row["title"]==EXPECTED[row["topic_id"]] for row in data["workstreams"])
    assert all(sum(w["topic_id"]==topic for w in data["workstreams"])==6 for topic in TOPICS)

def test_tiny_robotics_registry_declares_canonical_twelve_not_eleven():
    data=read_json("tools/shared_ai_core/tiny_ai_robotics_mode_registry.json")
    assert data["portfolio"]["active_research_topics"]==12
    assert tuple(data["portfolio"]["canonical_topic_ids"])==TOPICS
    assert data["portfolio"]["shared_ai_core_is_product"] is False

def test_q1_dossiers_have_canonical_titles_and_thermal_nomad_n02():
    data=read_json("config/q1_topic_submission_dossiers.v1.json")
    assert {row["topic_id"]:row["title"] for row in data["topics"]}==EXPECTED
    n02=next(row for row in data["topics"] if row["topic_id"]=="N02")
    assert "thermal-model residuals" in n02["question"]
    assert "fan energy Wh" in n02["secondary"]
    assert "wheel slip" not in n02["question"].lower()
