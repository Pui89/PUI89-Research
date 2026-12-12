import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from training_preflight import check, _d7_check

WORKSTREAM = "PR01-P01"
APPROVAL = {
    "schema_version": "1.0",
    "approval_id": "D7-FOUNDER-2026-12-13-ALL-72",
    "approver_role": "PUI89 Founder",
    "approved_at_utc": "2026-12-13",
    "scope": {"products": 6, "topics": 12},
    "workstreams": [{
        "workstream_id": WORKSTREAM,
        "approval": "D7_APPROVED_CONDITIONAL_ON_D2_D6_AND_MODEL_READINESS"
    }]
}
REGISTRY = {"workstreams": [{
    "workstream_id": WORKSTREAM,
    "trainer_status": "REGISTERED",
    "model_adapter_status": "REGISTERED",
    "weights_status": "APPROVED",
    "model_candidate_status": "APPROVED"
}]}

class GateTests(unittest.TestCase):
    def make_asset(self, root):
        file_path = root / "sample.jpg"
        file_path.write_bytes(b"real-test-image-bytes")
        digest = hashlib.sha256(file_path.read_bytes()).hexdigest()
        return {
            "asset_id": "A1", "sha256": digest,
            "local_quarantine_path": str(file_path), "media_kind": "image",
            "source_url": "https://example.org/sample.jpg", "source_title": "Test source",
            "origin_country": "Germany", "controller": "Example institution",
            "license_id": "CC-BY-4.0", "rights_evidence_ref": "rights.pdf",
            "privacy_evidence_ref": "privacy.pdf", "provenance_evidence_ref": "source-record.json",
            "annotation_version": "v1", "annotator_qa_ref": "qa.json",
            "split": "TRAIN", "reviewer": "human-reviewer", "decision": "PASS",
            "workstreams": [WORKSTREAM],
            "technology_dependency_inventory_ref": "dependencies.json",
            "technology_controller_country": "Germany",
            "technology_dependency_origin_countries": [],
            "technology_dependency_control_countries": [],
            "technology_dependency_review": True,
            "d2_commercial_training_rights": True, "d3_privacy_consent": True,
            "d4_integrity_provenance": True, "d5_annotation_ground_truth_qa": True,
            "d6_leakage_resistant_split": True
        }

    def test_empty_manifest_blocked(self):
        self.assertTrue(check({"assets": []}, WORKSTREAM, REGISTRY, "/tmp", APPROVAL))

    def test_missing_d7_blocked(self):
        self.assertFalse(_d7_check({}, WORKSTREAM)[0])

    def test_manifest_only_cannot_pass_without_quarantine(self):
        with tempfile.TemporaryDirectory() as directory:
            asset = self.make_asset(Path(directory))
            errors = check({"assets": [asset]}, WORKSTREAM, REGISTRY, None, APPROVAL)
            self.assertTrue(any("quarantine_root is required" in e for e in errors))

    def test_actual_file_and_exact_d7_can_pass_preflight(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            asset = self.make_asset(root)
            self.assertEqual(check({"assets": [asset]}, WORKSTREAM, REGISTRY, root, APPROVAL), [])

    def test_modified_file_is_blocked_by_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            asset = self.make_asset(root)
            Path(asset["local_quarantine_path"]).write_bytes(b"changed-after-manifest")
            errors = check({"assets": [asset]}, WORKSTREAM, REGISTRY, root, APPROVAL)
            self.assertTrue(any("sha256_mismatch" in e for e in errors))

    def test_china_controlled_technology_dependency_is_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            asset = self.make_asset(root)
            asset["technology_dependency_control_countries"] = ["China"]
            errors = check({"assets": [asset]}, WORKSTREAM, REGISTRY, root, APPROVAL)
            self.assertTrue(any("prohibited_china_origin_or_controlled_technology_dependency" in e for e in errors))

    def test_unapproved_weights_are_blocked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            asset = self.make_asset(root)
            registry = json.loads(json.dumps(REGISTRY))
            registry["workstreams"][0]["weights_status"] = "CONDITIONAL"
            errors = check({"assets": [asset]}, WORKSTREAM, registry, root, APPROVAL)
            self.assertTrue(any("weights_status must be APPROVED" in e for e in errors))

if __name__ == "__main__":
    unittest.main()
