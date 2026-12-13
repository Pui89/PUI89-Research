"""Fail-closed tests for PUI89 held-out topic evaluator routing."""
import unittest
from tools.shared_ai_core.task_evaluators import evaluate

class HeldOutEvaluatorTests(unittest.TestCase):
    def test_validation_split_is_rejected(self):
        with self.assertRaises(ValueError):
            evaluate("P11","VALIDATION",[{"asset_id":"a"}])

    def test_p11_runs_on_held_out_test(self):
        rows=[{"asset_id":"a","sha256":"a"*64,"source_url":"https://example.org/a",
               "license_id":"CC-BY-4.0","origin_country":"US","controller":"US",
               "split":"TEST","annotation_version":"v1"}]
        result=evaluate("P11","TEST",rows)
        self.assertEqual(result["status"],"EVALUATED")
        self.assertEqual(result["provenance_completeness"],1.0)

if __name__=="__main__":
    unittest.main()
