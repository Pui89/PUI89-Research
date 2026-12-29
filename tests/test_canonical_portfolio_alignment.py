import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
CANONICAL_IDS = ("C01","C02","S01","S02","H01","H02","N01","N02","V01","V02","M01","M02")

class CanonicalPortfolioAlignmentTests(unittest.TestCase):
    def read_json(self, relative):
        return json.loads((ROOT / relative).read_text(encoding="utf-8"))

    def test_portfolio_product_names_match_canonical_six_product_order(self):
        data = self.read_json("tools/shared_ai_core/portfolio_12x6.json")
        self.assertEqual(
            tuple(data["products"]),
            (
                "Coconut Harvest AI", "PUI89 Sentinel", "AI HOME", "AI NOMAD",
                "PUI89 AI Global SUV", "AI Step-Through Scooter",
            ),
        )

    def test_portfolio_has_twelve_canonical_topics_and_seventy_two_slots(self):
        data = self.read_json("tools/shared_ai_core/portfolio_12x6.json")
        self.assertEqual(tuple(t["id"] for t in data["topics"]), CANONICAL_IDS)
        self.assertEqual(len(data["workstreams"]), 72)
        self.assertEqual({w["topic_id"] for w in data["workstreams"]}, set(CANONICAL_IDS))

    def test_model_registry_uses_canonical_topic_ids(self):
        data = self.read_json("tools/shared_ai_core/model_registry.json")
        self.assertEqual(len(data["workstreams"]), 72)
        self.assertEqual({w["topic_id"] for w in data["workstreams"]}, set(CANONICAL_IDS))
        self.assertTrue(all(w["topic_owner_product"] for w in data["workstreams"]))

    def test_q1_dossiers_match_canonical_topic_ids(self):
        data = self.read_json("config/q1_topic_submission_dossiers.v1.json")
        self.assertEqual(tuple(t["topic_id"] for t in data["topics"]), CANONICAL_IDS)
        self.assertFalse(data["shared_standards"]["human_annotation"])
        self.assertFalse(data["shared_standards"]["ai_pseudo_labels"])

    def test_tiny_mode_registry_reports_twelve_topics(self):
        data = self.read_json("tools/shared_ai_core/tiny_ai_robotics_mode_registry.json")
        self.assertEqual(data["portfolio"]["active_research_topics"], 12)
        self.assertFalse(data["policy"]["human_annotation"])
        self.assertFalse(data["policy"]["pseudo_labels"])

if __name__ == "__main__":
    unittest.main()
