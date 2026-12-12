import hashlib
import tempfile
import unittest
from pathlib import Path
from tools.shared_ai_core.asset_intake import sha256_file, inspect_asset, validate_d2_d6, verify_file_matches_manifest

class AssetIntakeTests(unittest.TestCase):
    def test_hashes_real_bytes(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); f=root/"sample.jpg"; f.write_bytes(b"real-sample-bytes")
            digest,size=sha256_file(f)
            self.assertEqual(digest,hashlib.sha256(b"real-sample-bytes").hexdigest())
            self.assertEqual(size,len(b"real-sample-bytes"))
            meta=inspect_asset(f,root)
            self.assertEqual(meta["sha256"],digest)
            self.assertEqual(meta["media_kind"],"image")
    def test_d2_d6_missing_evidence_blocks(self):
        report=validate_d2_d6({"sha256":"a"*64,"media_kind":"video"})
        self.assertEqual(report["status"],"BLOCKED")
        self.assertFalse(report["training_eligible"])
    def test_china_media_origin_not_automatically_rejected(self):
        asset={"sha256":"a"*64,"media_kind":"image","source_url":"https://example.org/x",
          "source_title":"sample","origin_country":"China","controller":"Example Research Lab",
          "license_id":"CC0","rights_evidence_ref":"doc1","privacy_evidence_ref":"doc2",
          "provenance_evidence_ref":"doc3","annotation_version":"v1","annotator_qa_ref":"qa1",
          "split":"TRAIN","reviewer":"reviewer1","d2_commercial_training_rights":True,
          "d3_privacy_consent":True,"d4_integrity_provenance":True,
          "d5_annotation_ground_truth_qa":True,"d6_leakage_resistant_split":True,
          "technology_dependency_review":True,"technology_dependency_origin_countries":[],
          "technology_controller_country":"France"}
        self.assertEqual(validate_d2_d6(asset)["status"],"PASS")
    def test_hash_mismatch_blocks(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); f=root/"clip.mp4"; f.write_bytes(b"actual")
            result=verify_file_matches_manifest({"local_quarantine_path":str(f),"sha256":"0"*64},root)
            self.assertEqual(result["status"],"BLOCKED")

if __name__=="__main__": unittest.main()
