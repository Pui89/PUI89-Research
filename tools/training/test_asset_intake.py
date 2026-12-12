import hashlib, tempfile, unittest
from pathlib import Path
from tools.training.asset_intake_gate import screen_asset_candidate
from tools.training.quarantine_intake import quarantine_local_file, QuarantineBlocked

class AssetIntakeTests(unittest.TestCase):
    def metadata(self):
        return {"asset_id":"asset-1","source_country":"US","control_country":"US","beneficial_owner_country":"US",
                "processing_country":"US","access_method":"authorized_contributor_upload",
                "contributor_authorization_ref":"permission-1","access_evidence_ref":"access-1",
                "provenance_evidence_ref":"source-1"}
    def test_candidate_can_be_quarantined_but_not_training_eligible(self):
        r=screen_asset_candidate(self.metadata())
        self.assertTrue(r["quarantine_eligible"]); self.assertFalse(r["training_eligible"])
        self.assertEqual(r["status"],"CONDITIONAL")
    def test_china_origin_media_is_allowed_to_enter_asset_review(self):
        m=self.metadata(); m["source_country"]="CN"
        r=screen_asset_candidate(m)
        self.assertTrue(r["quarantine_eligible"])
        self.assertEqual(r["status"],"CONDITIONAL")
        self.assertFalse(r["training_eligible"])
    def test_china_control_rejected(self):
        m=self.metadata(); m["beneficial_owner_country"]="CN"
        self.assertEqual(screen_asset_candidate(m)["status"],"REJECT")
    def test_china_processing_rejected(self):
        m=self.metadata(); m["processing_country"]="CN"
        self.assertEqual(screen_asset_candidate(m)["status"],"REJECT")
    def test_access_bypass_rejected(self):
        m=self.metadata(); m["access_control_bypass"]=True
        self.assertFalse(screen_asset_candidate(m)["quarantine_eligible"])
    def test_quarantine_hashes_and_never_marks_train_ready(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); src=root/"sample.bin"; src.write_bytes(b"pui89-test-media")
            out=quarantine_local_file(src,root/"quarantine",self.metadata())
            self.assertEqual(out["sha256"],hashlib.sha256(b"pui89-test-media").hexdigest())
            self.assertEqual(out["status"],"QUARANTINED_NOT_TRAIN_READY")
            self.assertFalse(out["training_authorized"])
    def test_symlink_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); src=root/"real.bin"; src.write_bytes(b"x")
            link=root/"link.bin"; link.symlink_to(src)
            with self.assertRaises(QuarantineBlocked):
                quarantine_local_file(link,root/"q",self.metadata())

if __name__=="__main__": unittest.main()
