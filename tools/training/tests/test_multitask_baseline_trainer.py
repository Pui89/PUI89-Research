import unittest
from multitask_baseline_trainer import run_training, validate_sample

class TrainerSmokeTests(unittest.TestCase):
    def rows(self):
        rows=[]
        for i in range(32):
            rows.append({
                "sample_id":str(i),"workstream_id":"P01","group_id":str(i),
                "split":"train" if i<20 else ("validation" if i<26 else "test"),
                "commercial_training":True,"rights_review":"approved",
                "provenance_review":"verified","china_control_review":"pass",
                "privacy_review":"pass","origin_country":"Synthetic",
                "beneficial_owner_country":"Synthetic","processing_country":"Local",
                "feature_vector":[-1.0 if i%2==0 else 1.0,float(i%3),1.0],
                "target":"a" if i%2==0 else "b"
            })
        return rows
    def test_classifier_runs_all_splits(self):
        artifact,metrics=run_training(self.rows(),"classification","target")
        self.assertTrue(artifact["synthetic_smoke_only"])
        self.assertEqual(set(metrics),{"train","validation","test"})
        self.assertGreaterEqual(metrics["test"]["accuracy"],0.9)
    def test_unapproved_rights_are_blocked(self):
        row=self.rows()[0]
        row["rights_review"]="hold"
        self.assertIn("sample_1:rights_not_approved",validate_sample(row,1,"P01"))
    def test_wrong_workstream_is_blocked(self):
        self.assertIn("sample_1:workstream_mismatch",validate_sample(self.rows()[0],1,"P02"))

if __name__=="__main__":
    unittest.main()
