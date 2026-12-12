import hashlib, unittest
from tools.training.real_media_downloader import gate

class RealMediaDownloaderTests(unittest.TestCase):
    def item(self):
        return {"asset_id":"media-1","url":"https://datasets.example.org/a.mp4","allowed_host":"datasets.example.org",
                "expected_sha256":"a"*64,"rights_evidence_ref":"rights-1","provenance_evidence_ref":"prov-1",
                "licence_id":"CC0-1.0","source_country":"CN","beneficial_owner_country":"US",
                "controller_country":"US","processing_country":"US","commercial_use_permission":True,
                "ai_training_permission":True,"adaptation_permission":True,"privacy_review_passed":True,
                "rights_review_passed":True,"founder_download_approval":True}
    def test_china_origin_real_media_can_pass_asset_gate(self):
        self.assertEqual(gate(self.item()),[])
    def test_china_control_is_blocked(self):
        x=self.item(); x["controller_country"]="CN"
        self.assertIn("prohibited_controller_country",gate(x))
    def test_china_processing_is_blocked(self):
        x=self.item(); x["processing_country"]="CN"
        self.assertIn("prohibited_processing_country",gate(x))
    def test_no_ai_training_permission_is_blocked(self):
        x=self.item(); x["ai_training_permission"]=False
        self.assertIn("ai_training_permission_not_verified",gate(x))
    def test_host_must_match_allowlist(self):
        x=self.item(); x["allowed_host"]="elsewhere.example"
        self.assertIn("host_allowlist_mismatch",gate(x))
    def test_http_is_blocked(self):
        x=self.item(); x["url"]="http://datasets.example.org/a.mp4"
        self.assertIn("https_url_required",gate(x))

if __name__=="__main__": unittest.main()
