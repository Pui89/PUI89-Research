import unittest
from tools.training.task_registry import TASKS, get_task

EXPECTED = {
    "C01":"coconut-harvest-ai","C02":"coconut-harvest-ai",
    "S01":"sentinel","S02":"sentinel","H01":"ai-home","H02":"ai-home",
    "N01":"ai-nomad","N02":"ai-nomad","V01":"global-suv","V02":"global-suv",
    "M01":"step-through-scooter","M02":"step-through-scooter",
}

class CanonicalTaskRegistryTests(unittest.TestCase):
    def test_exactly_twelve_canonical_topics_and_product_owners(self):
        self.assertEqual(set(TASKS),set(EXPECTED))
        for topic_id,product_id in EXPECTED.items():
            task=get_task(topic_id)
            self.assertEqual(task.topic_id,topic_id)
            self.assertEqual(task.product_id,product_id)
            self.assertTrue(task.required_modalities)
            self.assertTrue(task.ground_truth_source)

    def test_legacy_p01_p12_ids_are_rejected(self):
        for topic_id in (f"P{i:02d}" for i in range(1,13)):
            with self.assertRaises(ValueError):
                get_task(topic_id)

    def test_no_task_contract_authorizes_training_or_human_labels(self):
        for task in TASKS.values():
            self.assertFalse(task.training_authorized)
            self.assertFalse(task.human_annotation_allowed)
            self.assertFalse(task.pseudo_labels_allowed)
            self.assertEqual(task.adapter_status,"NOT_IMPLEMENTED")

    def test_H02_is_home_hazard_evidence_not_navigation(self):
        task=get_task("H02")
        self.assertEqual(task.task_type,"multimodal_hazard_evidence_assessment")
        self.assertIn("sensor_health_and_timestamps",task.required_modalities)
        self.assertIn("unknown_reason",task.output_fields)

    def test_NOMAD_topics_match_suitcase_and_travel_perception(self):
        self.assertEqual(get_task("N01").task_type,"luggage_handling_event_reconstruction")
        self.assertEqual(get_task("N02").task_type,"travel_free_space_and_dynamic_obstacle_perception")

if __name__ == "__main__":
    unittest.main()
