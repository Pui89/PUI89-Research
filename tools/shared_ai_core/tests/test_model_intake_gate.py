import unittest
from tools.shared_ai_core.model_intake_gate import screen_model_candidate

class ModelIntakeGateTests(unittest.TestCase):
    def candidate(self):
        return {"model_id":"test-model","revision":"v1","source_url":"https://example.org/model",
                "weights_license_id":"MIT","code_license_id":"Apache-2.0","commercial_use":True,"rights_evidence_ref":"rights-1",
                "source_country":"US","control_country":"US","processing_country":"US",
                "weights_sha256":"a"*64,"code_sha256":"b"*64,"provenance_evidence_ref":"evidence://test"}
    def test_complete_commercial_candidate_is_metadata_pass_only(self):
        result=screen_model_candidate(self.candidate())
        self.assertEqual(result["status"],"PASS")
        self.assertFalse(result["downloaded"])
        self.assertFalse(result["training_authorized"])
    def test_missing_provenance_is_hold(self):
        c=self.candidate(); c.pop("provenance_evidence_ref")
        self.assertEqual(screen_model_candidate(c)["status"],"HOLD")
    def test_china_source_control_or_processing_is_rejected(self):
        for key in ("source_country","control_country","processing_country"):
            c=self.candidate(); c[key]="CN"
            self.assertEqual(screen_model_candidate(c)["status"],"REJECT")
    def test_noncommercial_license_is_rejected(self):
        c=self.candidate(); c["weights_license_id"]="CC-BY-NC-4.0"
        self.assertEqual(screen_model_candidate(c)["status"],"REJECT")

if __name__=="__main__": unittest.main()
