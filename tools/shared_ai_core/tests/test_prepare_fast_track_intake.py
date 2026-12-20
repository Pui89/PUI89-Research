import json
import unittest
from pathlib import Path

from tools.shared_ai_core.prepare_fast_track_intake import build_intake_queue

ROOT = Path(__file__).resolve().parents[4]
PORTFOLIO = ROOT / "tools" / "shared_ai_core" / "portfolio_12x6.json"


class FastTrackIntakeQueueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.portfolio = json.loads(PORTFOLIO.read_text(encoding="utf-8"))

    def test_emits_all_72_workstreams_and_correct_lanes(self):
        queue = build_intake_queue(self.portfolio)
        self.assertEqual(queue["workstreams"], 72)
        self.assertEqual(queue["lane_counts"]["PRIMARY_FAST_TRACK"], 12)
        self.assertEqual(queue["lane_counts"]["ADAPTATION_GATE"], 60)

    def test_all_gates_start_unreviewed_and_blocked(self):
        queue = build_intake_queue(self.portfolio)
        for item in queue["workstream_records"]:
            self.assertFalse(item["execution_authorized"])
            self.assertFalse(item["dataset_download_authorized"])
            self.assertFalse(item["training_authorized"])
            for gate in item["gates"].values():
                self.assertEqual(gate["status"], "NOT_REVIEWED")
                self.assertFalse(gate["approval"])
                self.assertEqual(gate["evidence_refs"], [])

    def test_topic_specific_ground_truth_is_carried_forward(self):
        queue = build_intake_queue(self.portfolio)
        primary = [x for x in queue["workstream_records"] if x["lane"] == "PRIMARY_FAST_TRACK"]
        self.assertEqual(len(primary), 12)
        self.assertTrue(all(x["automatic_ground_truth_strategy"] for x in primary))

    def test_adaptation_lanes_cannot_bypass_review(self):
        queue = build_intake_queue(self.portfolio)
        adaptations = [x for x in queue["workstream_records"] if x["lane"] == "ADAPTATION_GATE"]
        self.assertTrue(all(x["intake_status"] == "ADAPTATION_REVIEW_REQUIRED" for x in adaptations))

    def test_policy_forbids_manual_or_pseudo_labels(self):
        policy = build_intake_queue(self.portfolio)["policy"]
        self.assertTrue(policy["no_human_annotation"])
        self.assertTrue(policy["no_manual_label_correction"])
        self.assertTrue(policy["no_ai_pseudo_labels"])


if __name__ == "__main__":
    unittest.main()
