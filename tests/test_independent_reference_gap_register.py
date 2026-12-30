import json
import unittest
from pathlib import Path

from tools.validate_independent_reference_gaps import TOPICS, validate

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "config/independent_reference_gaps.v1.json"


class IndependentReferenceGapRegisterTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(MANIFEST.read_text(encoding="utf-8"))

    def test_current_register_covers_all_canonical_topics(self):
        self.assertEqual(len(TOPICS), 12)
        self.assertEqual(validate(self.data), [])

    def test_no_topic_is_promoted_to_independent_or_physical_validation(self):
        for row in self.data["topics"]:
            self.assertIn(row["independent_computational_reference_status"], {"NOT_IMPLEMENTED", "IMPLEMENTED_CANDIDATE_PENDING_CI", "IMPLEMENTED_ANALYTICAL_CANDIDATE_TESTS_PASS"})
            self.assertEqual(row["independent_physical_reference_status"], "NOT_AVAILABLE")
            self.assertEqual(row["independent_computational_reference_module"], "pui89_core.independent_references")
            self.assertTrue(row["independent_computational_reference_function"])
            self.assertEqual(row["independent_reference_test_status"], "PASS")
            self.assertEqual(row["synthetic_reference_candidate_audit_status"], "COMPLETE")
            self.assertEqual(row["synthetic_reference_candidate_audit_seed_count"], 10)
            self.assertEqual(row["synthetic_reference_candidate_audit_records"], 12000)
            self.assertEqual(row["synthetic_reference_candidate_audit_agreement"] + row["synthetic_reference_candidate_audit_disagreement"], row["synthetic_reference_candidate_audit_evaluable"])
            self.assertEqual(row["physical_validation_status"], "NOT_PERFORMED")
            self.assertEqual(row["q1_readiness"], "BLOCKED")

    def test_generator_truth_is_not_independent_ground_truth(self):
        self.assertIs(self.data["policy"]["generator_derived_synthetic_labels_are_independent_reference"], False)
        self.assertIs(self.data["policy"]["synthetic_seed_replicates_are_physical_validation"], False)

    def test_validator_rejects_false_independent_reference_promotion(self):
        altered = json.loads(json.dumps(self.data))
        altered["topics"][0]["independent_computational_reference_status"] = "VERIFIED"
        self.assertTrue(validate(altered))

    def test_validator_rejects_missing_topic(self):
        altered = json.loads(json.dumps(self.data))
        altered["topics"].pop()
        self.assertTrue(validate(altered))


if __name__ == "__main__":
    unittest.main()
