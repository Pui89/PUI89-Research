"""Synthetic-only tests for PUI89 baseline trainer. No product data is included."""
import importlib.util
import unittest
from pathlib import Path

MODULE=Path(__file__).with_name("multitask_baseline_trainer.py")
spec=importlib.util.spec_from_file_location("pui89_trainer",MODULE)
trainer=importlib.util.module_from_spec(spec)
spec.loader.exec_module(trainer)

def sample(i, split, group, x, y, mode="classification"):
    return {"sample_id":f"s{i}","workstream_id":"P01","group_id":group,"split":split,
            "commercial_training":True,"rights_review":"approved","provenance_review":"verified",
            "china_control_review":"pass","privacy_review":"pass","origin_country":"Thailand",
            "beneficial_owner_country":"Thailand","processing_country":"Thailand",
            "feature_vector":x,"target":y}

class BaselineTests(unittest.TestCase):
    def test_classification_learns_separable_synthetic_features(self):
        rows=[]
        for i in range(20):
            split="train" if i<12 else "test"
            label="ripe" if i%2 else "green"
            rows.append(sample(i,split,f"group-{i}",[float(i%2)*3.0,1.0],label))
        artifact,metrics=trainer.run_training(rows,"classification","target")
        self.assertEqual(artifact["model_type"],"softmax_logistic_regression")
        self.assertGreaterEqual(metrics["test"]["accuracy"],0.99)

    def test_regression_learns_linear_synthetic_features(self):
        rows=[]
        for i in range(20):
            split="train" if i<12 else "test"
            x=float(i)
            rows.append(sample(i,split,f"group-{i}",[x,1.0],2*x+1))
        artifact,metrics=trainer.run_training(rows,"regression","target")
        self.assertEqual(artifact["model_type"],"ridge_regularized_linear_regression")
        self.assertLess(metrics["test"]["rmse"],0.1)

    def test_unapproved_rights_fails_closed(self):
        row=sample(1,"train","g1",[1.0],"x")
        row["commercial_training"]=False
        self.assertTrue(any("commercial_training" in e for e in trainer.validate_sample(row,1,"P01")))

    def test_china_origin_fails_closed(self):
        row=sample(1,"train","g1",[1.0],"x")
        row["origin_country"]="China"
        self.assertTrue(any("prohibited China" in e for e in trainer.validate_sample(row,1,"P01")))

    def test_group_leakage_fails(self):
        rows=[sample(1,"train","same",[1.0],"a"),sample(2,"test","same",[2.0],"b")]
        import tempfile, json
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"rows.jsonl"
            p.write_text("".join(json.dumps(r)+"\\n" for r in rows),encoding="utf-8")
            with self.assertRaisesRegex(ValueError,"group leakage"):
                trainer.load_dataset(p,"P01")

if __name__=="__main__":
    unittest.main()
