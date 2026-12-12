import unittest
from tools.shared_ai_core.task_adapters import TRAINER_SPECS, audit_dataset, NonTrainableTaskError, task_loss
from tools.shared_ai_core.task_evaluators import EVALUATORS, evaluate

class TaskAdapterTests(unittest.TestCase):
    def test_all_twelve_topics_have_trainer_or_audit_contract(self):
        self.assertEqual(set(TRAINER_SPECS),{f"P{i:02d}" for i in range(1,13)})
    def test_all_twelve_evaluators_registered(self):
        self.assertEqual(set(EVALUATORS),{f"P{i:02d}" for i in range(1,13)})
    def test_test_split_required(self):
        with self.assertRaises(ValueError):
            evaluate("P11","VALIDATION",[{"asset_id":"a"}])
    def test_p11_audit_fails_closed_on_missing_rights_and_origin(self):
        report=audit_dataset([{"asset_id":"a","sha256":"a"*64,"source_url":"https://example.org/a",
          "origin_country":"France","controller":"Org","license_id":"CC-BY-4.0",
          "commercial_training_rights":False,"privacy_review":True,"technology_dependency_review":True,"technology_dependency_origin_countries":[],"technology_controller_country":"France","annotation_version":"v1","split":"TRAIN"}])
        self.assertEqual(report["status"],"BLOCKED")
    def test_p11_is_not_misrepresented_as_neural_training(self):
        with self.assertRaises(NonTrainableTaskError):
            task_loss("P11",{},{})

if __name__=="__main__": unittest.main()
