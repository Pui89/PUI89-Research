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
    def test_noise_fraction_is_configurable(self):
        clean=generate("C01",10,4,0.0)
        noisy=generate("C01",10,4,0.2)
        self.assertNotEqual(clean[0]["features"],noisy[0]["features"])
    def test_group_ids_support_disjoint_split(self):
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


    def test_features_are_finite_and_labels_are_not_latent_fields(self):
        import math
        for topic in TOPICS:
            rows=generate(topic,50,89)
            for row in rows:
                self.assertTrue(all(math.isfinite(float(v)) for v in row["features"].values()))
                self.assertNotIn("latent",row)
                self.assertNotIn("latent",row["features"])
                self.assertEqual(row["topic_id"],topic)

    def test_parallel_writer_emits_verifiable_portfolio(self):
        import hashlib, json, tempfile
        from pathlib import Path
        try:
            from .generate_synthetic_12topic_v1 import write_all
        except ImportError:
            from generate_synthetic_12topic_v1 import write_all
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)
            summary=write_all(out,41,89,.02,workers=2)
            self.assertEqual(summary["topic_count"],12)
            self.assertEqual(summary["total_records"],12*41)
            self.assertEqual(summary["data_origin"],"PUI89_GENERATED_SYNTHETIC")
            portfolio=json.loads((out/"portfolio_manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(portfolio["total_records"],492)
            for topic in TOPICS:
                data=out/(topic.lower()+"_synthetic.jsonl")
                manifest_path=out/(topic.lower()+"_manifest.json")
                self.assertTrue(data.is_file())
                self.assertTrue(manifest_path.is_file())
                rows=[json.loads(line) for line in data.read_text(encoding="utf-8").splitlines()]
                manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
                self.assertEqual(len(rows),41)
                self.assertEqual(manifest["n"],41)
                self.assertEqual(manifest["topic_id"],topic)
                self.assertEqual(manifest["group_count"],3)
                canonical=json.dumps(rows,sort_keys=True,separators=(",",":")).encode()
                self.assertEqual(hashlib.sha256(canonical).hexdigest(),manifest["sha256_canonical_rows"])
                self.assertTrue(all(r["data_origin"]=="PUI89_GENERATED_SYNTHETIC" for r in rows))

if __name__=="__main__": unittest.main()
