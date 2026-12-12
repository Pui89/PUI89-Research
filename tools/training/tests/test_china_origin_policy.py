import unittest
from tools.training.training_gate import validate_training_manifest_data
from tools.training.multitask_baseline_trainer import validate_sample

class ChinaOriginPolicyTests(unittest.TestCase):
    def manifest(self, **overrides):
        data={
            "rights_reviewed":True,"commercial_ml_cleared":True,"asset_provenance_reviewed":True,
            "privacy_reviewed":True,"training_approved":True,"founder_approval":True,
            "annotation_approved":True,"split_approved":True,"origin_control_passed":True,
            "zero_cost_compute_approved":True,
            "files":[{
                "status":"TRAIN-READY","sha256":"a"*64,"source_country":"China",
                "control_country":"Germany","beneficial_owner_country":"Germany",
                "processing_country":"Thailand","commercial_use_permission":"verified",
                "training_permission":"verified","privacy_review_status":"passed",
                "provenance_review_status":"verified"
            }]
        }
        data.update(overrides)
        return data

    def test_china_origin_real_media_is_not_rejected_by_origin_alone(self):
        self.assertEqual(validate_training_manifest_data(self.manifest()), [])

    def test_china_control_is_rejected(self):
        data=self.manifest()
        data["files"][0]["control_country"]="CN"
        self.assertIn("file_0_prohibited_control_country", validate_training_manifest_data(data))

    def test_china_beneficial_owner_is_rejected(self):
        data=self.manifest()
        data["files"][0]["beneficial_owner_country"]="PRC"
        self.assertIn("file_0_prohibited_beneficial_owner_country", validate_training_manifest_data(data))

    def test_china_processing_is_rejected(self):
        data=self.manifest()
        data["files"][0]["processing_country"]="Mainland China"
        self.assertIn("file_0_prohibited_processing_country", validate_training_manifest_data(data))

    def test_trainer_accepts_china_capture_when_control_and_processing_clear(self):
        row={
            "sample_id":"x","workstream_id":"P01","group_id":"g","split":"train",
            "feature_vector":[1.0],"target":"ripe","commercial_training":True,
            "rights_review":"approved","provenance_review":"verified",
            "china_control_review":"pass","privacy_review":"pass",
            "origin_country":"China","control_country":"Germany",
            "beneficial_owner_country":"Germany","processing_country":"Thailand"
        }
        self.assertEqual(validate_sample(row,1,"P01"), [])

    def test_trainer_rejects_china_processing(self):
        row={
            "sample_id":"x","workstream_id":"P01","group_id":"g","split":"train",
            "feature_vector":[1.0],"target":"ripe","commercial_training":True,
            "rights_review":"approved","provenance_review":"verified",
            "china_control_review":"pass","privacy_review":"pass",
            "origin_country":"Thailand","control_country":"Germany",
            "beneficial_owner_country":"Germany","processing_country":"China"
        }
        self.assertIn("sample_1:china_processing_country_prohibited", validate_sample(row,1,"P01"))

if __name__=="__main__":
    unittest.main()
