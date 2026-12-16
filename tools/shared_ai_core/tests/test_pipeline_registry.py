import unittest
from tools.shared_ai_core.pipeline_registry import (
    FAMILIES, PRODUCTS, TOPICS, FUSION_LAYER, family, families_for_topic,
    iter_workstreams, routes_for_product, validate_registry, workstream_count,
)

class PipelineRegistryTests(unittest.TestCase):
    def test_scope_is_72(self):
        self.assertEqual(TOPICS, ("C01", "C02", "S01", "S02", "H01", "H02", "N01", "N02", "V01", "V02", "M01", "M02"))
        self.assertEqual(workstream_count(), 72)
        self.assertEqual(len(list(iter_workstreams())), 72)

    def test_six_families(self):
        self.assertEqual([f.family_id for f in FAMILIES],
                         ["PF-01", "PF-02", "PF-03", "PF-04", "PF-05", "PF-06"])

    def test_priority_order(self):
        self.assertEqual([f.name for f in FAMILIES if f.wave == 1],
                         ["video", "segmentation", "temporal"])

    def test_fusion_consumes_all_families(self):
        self.assertEqual(set(FUSION_LAYER["consumes"]), {f.family_id for f in FAMILIES})

    def test_all_products_share_same_family_registry(self):
        for product in PRODUCTS:
            self.assertEqual(len(routes_for_product(product)), 6)

    def test_lookup_and_invalid_name(self):
        self.assertEqual(family("PF-03").name, "temporal")
        with self.assertRaises(KeyError):
            family("unknown")

    def test_all_topics_have_valid_family_routes(self):
        for topic in TOPICS:
            self.assertTrue(families_for_topic(topic))
        self.assertIn("PF-01", families_for_topic("C01"))
        self.assertIn("PF-04", families_for_topic("C02"))
        self.assertIn("PF-06", families_for_topic("N01"))
        with self.assertRaises(KeyError):
            families_for_topic("P13")

    def test_registry_invariants(self):
        validate_registry()

if __name__ == "__main__":
    unittest.main()
