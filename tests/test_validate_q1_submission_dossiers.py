import json
import unittest
from pathlib import Path
from tools.validate_q1_submission_dossiers import TOPICS, validate

MANIFEST=Path("config/q1_topic_submission_dossiers.v1.json")

class Q1DossierValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_all_twelve_dossiers_are_structurally_complete(self):
        self.assertEqual(validate(self.data),[])
        self.assertEqual({r["topic_id"] for r in self.data["topics"]},set(TOPICS))

    def test_dossier_titles_and_scopes_follow_canonical_registry(self):
        expected={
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
          "M02":"Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults"}
        self.assertEqual({r["topic_id"]:r["title"] for r in self.data["topics"]},expected)
        n02=next(r for r in self.data["topics"] if r["topic_id"]=="N02")
        self.assertIn("thermal-model residuals",n02["question"])
        self.assertIn("fan energy Wh",n02["secondary"])
        self.assertIn("cooling degradation",n02["novelty"])
        self.assertNotIn("wheel slip",n02["question"].lower())
        s02=next(r for r in self.data["topics"] if r["topic_id"]=="S02")
        self.assertIn("vibration",s02["question"].lower())
        self.assertIn("terrain",s02["question"].lower())
        n01=next(r for r in self.data["topics"] if r["topic_id"]=="N01")
        self.assertIn("handling events",n01["question"].lower())
        m02=next(r for r in self.data["topics"] if r["topic_id"]=="M02")
        self.assertIn("two-wheel stability",m02["question"].lower())
    def test_missing_topic_fails_closed(self):
        data=json.loads(json.dumps(self.data))
        data["topics"].pop()
        self.assertTrue(validate(data))

    def test_missing_primary_endpoint_fails(self):
        data=json.loads(json.dumps(self.data))
        data["topics"][0]["primary"]=""
        self.assertTrue(any("primary" in e for e in validate(data)))

    def test_human_annotation_and_pseudo_labels_stay_disabled(self):
        data=json.loads(json.dumps(self.data))
        data["shared_standards"]["pseudo_labels"]=True
        self.assertTrue(validate(data))

    def test_q1_gate_cannot_be_marked_ready_without_evidence(self):
        data=json.loads(json.dumps(self.data))
        data["shared_standards"]["q1_gate"]["status"]="READY"
        self.assertTrue(validate(data))

    def test_topic_collision_controls_are_required(self):
        data=json.loads(json.dumps(self.data))
        data["collision_controls"].pop("V01_vs_M01")
        self.assertTrue(validate(data))

if __name__=="__main__":
    unittest.main()
