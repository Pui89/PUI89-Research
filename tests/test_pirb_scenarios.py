import unittest

from pui89_core.pirb_scenarios import TOPICS, generate_all_bundles, generate_topic_bundle


class TestPIRBSyntheticScenarios(unittest.TestCase):
    def test_all_twelve_topics_are_generated(self):
        bundles = generate_all_bundles(samples=24, seed=89)
        self.assertEqual(set(bundles), set(TOPICS))
        for topic, bundle in bundles.items():
            self.assertEqual(bundle["topic"], topic)
            self.assertEqual(len(bundle["records"]), 24)
            self.assertTrue(bundle["generator"]["synthetic_only"])
            self.assertFalse(bundle["generator"]["human_annotation"])
            self.assertFalse(bundle["generator"]["pseudo_labels"])
            self.assertFalse(bundle["generator"]["research_evidence"])

    def test_generation_is_reproducible_for_same_seed(self):
        first = generate_topic_bundle("S01", samples=20, seed=7)
        second = generate_topic_bundle("S01", samples=20, seed=7)
        self.assertEqual(first, second)

    def test_different_seeds_change_nuisance_draws(self):
        first = generate_topic_bundle("C02", samples=20, seed=7)
        second = generate_topic_bundle("C02", samples=20, seed=8)
        self.assertNotEqual(first["geometric_pairs"], second["geometric_pairs"])

    def test_unknown_cases_remain_unknown_and_abstained(self):
        bundle = generate_topic_bundle("H01", samples=12, seed=89)
        unknown = [r for r in bundle["records"] if r["ground_truth"] is None]
        self.assertTrue(unknown)
        for row in unknown:
            self.assertIsNone(row["prediction"])
            self.assertTrue(row["abstain"])

    def test_topic_specific_geometry_masks_and_faults(self):
        self.assertTrue(generate_topic_bundle("C02", 8)["geometric_pairs"])
        self.assertTrue(generate_topic_bundle("S01", 8)["segmentation_pairs"])
        self.assertTrue(generate_topic_bundle("S02", 8)["records"][0].get("fault_injected"))
        self.assertEqual(generate_topic_bundle("C01", 8)["geometric_pairs"], [])

    def test_invalid_topic_and_sample_count_rejected(self):
        with self.assertRaises(ValueError):
            generate_topic_bundle("X99")
        with self.assertRaises(ValueError):
            generate_topic_bundle("C01", samples=0)


if __name__ == "__main__":
    unittest.main()
