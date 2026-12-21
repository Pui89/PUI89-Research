import unittest
try:
    from .generate_synthetic_12topic_v1 import TOPICS, generate, manifest
except ImportError:
    from generate_synthetic_12topic_v1 import TOPICS, generate, manifest

class PortfolioSyntheticTests(unittest.TestCase):
    def test_all_topics_generate(self):
        for topic in TOPICS:
            with self.subTest(topic=topic):
                rows=generate(topic,25,89)
                self.assertEqual(len(rows),25)
                self.assertTrue(all(r["data_origin"]=="PUI89_GENERATED_SYNTHETIC" for r in rows))
                self.assertTrue(all(r["features"] and r["ground_truth"] for r in rows))
                self.assertTrue(all("latent" not in r for r in rows))
    def test_reproducible(self):
        self.assertEqual(generate("C01",20,12),generate("C01",20,12))
    def test_seed_changes_data(self):
        self.assertNotEqual(generate("S01",20,12),generate("S01",20,13))
    def test_noise_fraction_is_configurable(self):\n        clean=generate("C01",10,4,0.0)\n        noisy=generate("C01",10,4,0.2)\n        self.assertNotEqual(clean[0]["features"],noisy[0]["features"])\n    def test_group_ids_support_disjoint_split(self):
        rows=generate("N01",41,9)
        self.assertEqual(rows[0]["group_id"],rows[19]["group_id"])
        self.assertNotEqual(rows[19]["group_id"],rows[20]["group_id"])
    def test_manifest_hash(self):
        rows=generate("M02",30,7); m=manifest(rows,7,.02)
        self.assertEqual(len(m["sha256_canonical_rows"]),64)
        self.assertEqual(m["data_origin"],"PUI89_GENERATED_SYNTHETIC")
    def test_invalid_inputs(self):
        with self.assertRaises(ValueError): generate("BAD",10,1)
        with self.assertRaises(ValueError): generate("C01",0,1)
        with self.assertRaises(ValueError): generate("C01",10,1,-.1)

if __name__=="__main__": unittest.main()
