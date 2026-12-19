import json
import unittest
from pathlib import Path

from scripts.build_model_benchmark_plan import EXPECTED_TOPICS, build_rows, load_register


ROOT = Path(__file__).resolve().parents[1]
REGISTER = ROOT / "config" / "pui89_non_china_model_register.v1.json"


class ModelRegisterTests(unittest.TestCase):
    def test_register_contains_exactly_canonical_twelve_topics(self):
        data = load_register(REGISTER)
        self.assertEqual({item["id"] for item in data["topics"]}, EXPECTED_TOPICS)
        self.assertEqual(len(data["topics"]), 12)

    def test_download_and_training_are_not_authorized(self):
        data = load_register(REGISTER)
        self.assertFalse(data["policy"]["downloads_authorized"])
        self.assertFalse(data["policy"]["training_authorized"])
        self.assertTrue(all(not item["download_approved"] for item in data["candidates"]))
        self.assertTrue(all(not item["training_approved"] for item in data["candidates"]))

    def test_plan_rows_cover_each_topic_and_never_claim_execution(self):
        data = load_register(REGISTER)
        rows = build_rows(data)
        self.assertEqual({row["topic_id"] for row in rows}, EXPECTED_TOPICS)
        self.assertTrue(rows)
        self.assertTrue(all(row["execution_status"] == "PLAN_ONLY_NOT_RUN" for row in rows))
        self.assertTrue(all(not row["download_approved"] for row in rows))
        self.assertTrue(all(not row["training_approved"] for row in rows))

    def test_predictions_are_not_ground_truth(self):
        data = load_register(REGISTER)
        self.assertFalse(data["policy"]["model_predictions_are_ground_truth"])


if __name__ == "__main__":
    unittest.main()
