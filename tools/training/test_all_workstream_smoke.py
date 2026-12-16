"""Tests for the canonical task-contract smoke check; no model training is run."""
import unittest
from tools.training.run_canonical_task_contract_smoke import run_smoke

class CanonicalTaskContractSmokeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=run_smoke()

    def test_registry_has_twelve_canonical_topics(self):
        self.assertEqual(self.report["registry_topics"],12)
        self.assertEqual(self.report["topics_passed"],12)
        self.assertEqual(self.report["topics_failed"],0,self.report["failures"])

    def test_every_topic_has_a_contract(self):
        self.assertEqual(len(self.report["results"]),12)
        for result in self.report["results"]:
            self.assertEqual(result["status"],"CONTRACT_PRESENT")
            self.assertTrue(result["required_modalities"])
            self.assertTrue(result["ground_truth_source"])

    def test_smoke_check_never_trains_or_authorizes(self):
        self.assertEqual(self.report["report_type"],"CANONICAL_TASK_CONTRACT_SMOKE_NOT_TRAINING")
        self.assertFalse(self.report["training_started"])
        self.assertFalse(self.report["training_authorized"])
        self.assertTrue(all(x["adapter_status"]=="NOT_IMPLEMENTED" for x in self.report["results"]))

if __name__=="__main__":
    unittest.main()
