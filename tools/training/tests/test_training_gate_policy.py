import unittest
from tools.training.training_gate import validate_training_manifest_data

def manifest(origin="CN",owner="US",processing="US"):
    return {"rights_reviewed":True,"commercial_ml_cleared":True,"asset_provenance_reviewed":True,
    "privacy_reviewed":True,"training_approved":True,"founder_approval":True,"annotation_approved":True,
    "split_approved":True,"origin_control_passed":True,"zero_cost_compute_approved":True,
    "files":[{"status":"TRAIN-READY","sha256":"a"*64,"source_country":origin,
    "beneficial_owner_country":owner,"controller_country":"US","processing_country":processing,
    "commercial_use_permission":"verified","training_permission":"verified"}]}

class RealTrainingGatePolicyTests(unittest.TestCase):
    def test_china_origin_media_allowed_when_other_gates_pass(self):
        self.assertEqual(validate_training_manifest_data(manifest()),[])
    def test_china_beneficial_owner_blocked(self):
        self.assertIn("file_0_prohibited_beneficial_owner_country",validate_training_manifest_data(manifest(owner="CN")))
    def test_china_controller_blocked(self):
        self.assertIn("file_0_prohibited_controller_country",validate_training_manifest_data(manifest()))
        m=manifest(); m["files"][0]["controller_country"]="CN"
        self.assertIn("file_0_prohibited_controller_country",validate_training_manifest_data(m))
    def test_china_processing_blocked(self):
        self.assertIn("file_0_prohibited_processing_country",validate_training_manifest_data(manifest(processing="CN")))
    def test_missing_founder_approval_blocks_training(self):
        m=manifest(); m["founder_approval"]=False
        self.assertIn("founder_approval",validate_training_manifest_data(m))

if __name__=="__main__": unittest.main()
