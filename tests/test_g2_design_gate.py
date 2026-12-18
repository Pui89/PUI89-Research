import json
import tempfile
import unittest
from pathlib import Path
from research_tools.g2_design_gate import evaluate, REQUIRED

class G2GateTests(unittest.TestCase):
    def complete_topic(self):
        return {
            "g1_decision": "PASS", "g1_evidence_refs": ["audit.md#decision"],
            "g2_decision": "PASS",
            "design": {key: "Documented design evidence with measurable details." for key in REQUIRED},
            "approval": {"reviewer": "Independent reviewer", "approval_date": "2026-12-19",
                         "evidence_refs": ["protocol.md#review"], "decision_note": "Approved after review."}
        }

    def test_complete_explicit_approval_is_eligible(self):
        self.assertEqual(evaluate(self.complete_topic()), [])

    def test_g1_hold_blocks_even_complete_design(self):
        topic = self.complete_topic()
        topic["g1_decision"] = "HOLD"
        self.assertTrue(any("G1" in x for x in evaluate(topic)))

    def test_missing_design_field_blocks(self):
        topic = self.complete_topic()
        topic["design"]["automatic_ground_truth_definition"] = None
        self.assertTrue(any("automatic_ground_truth_definition" in x for x in evaluate(topic)))

    def test_missing_approval_blocks(self):
        topic = self.complete_topic()
        topic["approval"]["reviewer"] = None
        self.assertTrue(any("reviewer" in x for x in evaluate(topic)))

    def test_g2_hold_blocks(self):
        topic = self.complete_topic()
        topic["g2_decision"] = "HOLD"
        self.assertTrue(any("G2 decision" in x for x in evaluate(topic)))

if __name__ == "__main__":
    unittest.main()
