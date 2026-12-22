import hashlib
import tempfile
import unittest
from pathlib import Path
from pui89_intake_gate import validate_file

class IntakeGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.file = Path(self.tmp.name) / "sample.bin"
        self.file.write_bytes(b"PUI89 test bytes")
        self.base = {
            "file_id":"F001","local_path":str(self.file),
            "sha256":hashlib.sha256(self.file.read_bytes()).hexdigest(),
            "source_url":"https://example.org/file","publisher_or_rightsholder":"Example",
            "exact_file_or_subset":"file-001","license_name":"CC BY 4.0",
            "license_url":"https://creativecommons.org/licenses/by/4.0/",
            "privacy_legal_basis":"documented consent","provenance_record":"capture record",
            "capture_country":"China","hardware_origin":"Germany",
            "cloud_compute_origin":"United States","storage_origin":"Thailand",
            "ai_model_origin":"United States","commercial_test_use_allowed":True,"commercial_ai_training_allowed":True,
            "exact_file_scope_confirmed":True,"privacy_review_passed":True,
            "provenance_verified":True,"malware_scan_passed":True,
            "archive_integrity_passed":True,"human_annotated_ground_truth":False,
            "pseudo_labels_as_ground_truth":False,"reference_evidence":"independent_sensor_measurement",
            "claims_supervised_ground_truth":True,"test_use_approval_ref":"APPROVE-TEST",
            "train_use_approval_ref":"APPROVE-TRAIN"}

    def test_china_capture_is_allowed(self):
        self.assertEqual(validate_file(self.base,"train"),[])
    def test_china_ai_origin_is_rejected(self):
        x=dict(self.base,ai_model_origin="China")
        self.assertTrue(any("prohibited China" in e for e in validate_file(x,"train")))
    def test_unknown_origin_holds(self):
        x=dict(self.base,storage_origin="unknown")
        self.assertTrue(any("unresolved" in e for e in validate_file(x,"test")))
    def test_no_commercial_training_rights_holds(self):
        x=dict(self.base,commercial_ai_training_allowed=False)
        self.assertTrue(any("commercial_ai_training_allowed" in e for e in validate_file(x,"train")))
    def test_test_use_can_pass_without_training_rights(self):
        x=dict(self.base,commercial_ai_training_allowed=False)
        self.assertEqual(validate_file(x,"test"),[])
        self.assertTrue(any("commercial_ai_training_allowed" in e for e in validate_file(x,"train")))
    def test_pseudo_labels_are_not_ground_truth(self):
        x=dict(self.base,pseudo_labels_as_ground_truth=True)
        self.assertTrue(any("pseudo-labels" in e for e in validate_file(x,"train")))
    def test_test_and_train_approvals_are_separate(self):
        x=dict(self.base,train_use_approval_ref="")
        self.assertEqual(validate_file(x,"test"),[])
        self.assertTrue(any("train_use_approval_ref" in e for e in validate_file(x,"train")))
    def test_hash_mismatch_holds(self):
        x=dict(self.base,sha256="0"*64)
        self.assertTrue(any("SHA-256 mismatch" in e for e in validate_file(x,"test")))

if __name__ == "__main__":
    unittest.main()
