import json
import unittest
from pathlib import Path

from tools.validate_q1_submission_dossiers import validate

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "config/q1_topic_submission_dossiers.v1.json"


class Q1SemanticConsistencyContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        cls.by_id = {row["topic_id"]: row for row in cls.data["topics"]}

    def test_current_portfolio_passes_fail_closed_semantic_validator(self):
        self.assertEqual(validate(self.data), [])

    def test_n01_is_event_reconstruction_not_slip_estimation(self):
        n01 = self.by_id["N01"]
        self.assertEqual(n01["product"], "AI-Mobile-Assistant-Robot")
        self.assertIn("handling episode", n01["unit"])
        self.assertIn("event-level", n01["primary"].lower())
        self.assertIn("macro-f1", n01["primary"].lower())
        self.assertNotIn("slip", n01["primary"].lower())

    def test_n02_is_a_distinct_thermal_research_task(self):
        n02 = self.by_id["N02"]
        self.assertEqual(n02["product"], "AI-Mobile-Assistant-Robot")
        self.assertIn("thermal", n02["unit"].lower())
        self.assertIn("thermal", n02["primary"].lower())
        self.assertIn("thermal-network", n02["independent"].lower())
        self.assertNotIn("kinematic", n02["independent"].lower())

    def test_s02_has_one_source_attribution_primary_endpoint(self):
        s02 = self.by_id["S02"]
        self.assertIn("source-attribution", s02["primary"].lower())
        self.assertIn("macro-f1", s02["primary"].lower())
        self.assertNotIn("recovery", s02["novelty"].lower())

    def test_h02_unknown_is_not_a_safe_decision(self):
        h02 = self.by_id["H02"]
        self.assertIn("home hazard episode", h02["unit"].lower())
        self.assertIn("false-safe-go", h02["primary"].lower())
        self.assertIn("unknown", h02["primary"].lower())
        self.assertIn("independent hazard", h02["independent"].lower())
        self.assertIn("sensor-response", h02["independent"].lower())

    def test_all_five_collision_controls_are_scope_specific(self):
        controls = self.data["collision_controls"]
        self.assertEqual(len(controls), 5)
        self.assertIn("handling-event", controls["N01_vs_N02"])
        self.assertIn("thermal", controls["N01_vs_N02"])
        self.assertIn("source attribution", controls["S01_vs_S02"])
        self.assertIn("hazard evidence", controls["H01_vs_H02"])


if __name__ == "__main__":
    unittest.main()
