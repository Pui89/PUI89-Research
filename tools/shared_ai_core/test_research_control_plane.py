import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.shared_ai_core.research_control_plane import (
    TOPIC_PROFILES, append_evidence_event, portfolio_audit,
    read_evidence_ledger, validate_dataset_manifest,
)

class ResearchControlPlaneTests(unittest.TestCase):
    def test_all_12_topics_have_individual_profiles(self):
        report = portfolio_audit()
        self.assertEqual(report["product_count"], 6)
        self.assertEqual(report["topic_count"], 12)
        self.assertEqual(report["workstream_count"], 72)
        self.assertTrue(report["topic_profiles_complete"])
        self.assertEqual(len(TOPIC_PROFILES), 12)

    def test_china_origin_dataset_can_pass_when_all_rights_and_reviews_pass(self):
        manifest = {
            "schema_version": 1, "dataset_id": "example-cn-001",
            "source_name": "Example source", "source_url": "https://example.org/data",
            "data_origin": "China", "asset_type": "dataset",
            "rights": {"commercial_use": True, "ai_training": True, "license_identifier": "CC-BY-4.0"},
            "privacy_review": "APPROVED", "provenance_review": "APPROVED",
            "origin_control_review": "APPROVED",
            "files": [{"path": "sample.bin", "sha256": "a" * 64, "size_bytes": 1}],
        }
        result = validate_dataset_manifest(manifest)
        self.assertEqual(result["status"], "PASS_METADATA_ONLY")
        self.assertFalse(result["training_authorized"])

    def test_missing_ai_training_rights_blocks_manifest(self):
        manifest = {
            "schema_version": 1, "dataset_id": "x", "source_name": "x",
            "source_url": "https://example.org/x", "data_origin": "unknown",
            "asset_type": "dataset",
            "rights": {"commercial_use": True, "ai_training": False, "license_identifier": "unknown"},
            "privacy_review": "APPROVED", "provenance_review": "APPROVED",
            "origin_control_review": "APPROVED",
            "files": [{"path": "x", "sha256": "b" * 64, "size_bytes": 1}],
        }
        result = validate_dataset_manifest(manifest)
        self.assertEqual(result["status"], "BLOCKED")
        self.assertIn("file_level_rights_not_approved:ai_training", result["errors"])

    def test_local_file_hash_is_verified(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            data = b"PUI89 test data"
            (root / "sample.bin").write_bytes(data)
            manifest = {
                "schema_version": 1, "dataset_id": "x", "source_name": "x",
                "source_url": "https://example.org/x", "data_origin": "Thailand",
                "asset_type": "dataset",
                "rights": {"commercial_use": True, "ai_training": True, "license_identifier": "test-license"},
                "privacy_review": "APPROVED", "provenance_review": "APPROVED",
                "origin_control_review": "APPROVED",
                "files": [{"path": "sample.bin", "sha256": hashlib.sha256(data).hexdigest(), "size_bytes": len(data)}],
            }
            result = validate_dataset_manifest(manifest, root)
            self.assertEqual(result["status"], "PASS_METADATA_ONLY")
            self.assertEqual(result["local_hashes_verified"], 1)

    def test_evidence_ledger_requires_sequential_evidence_and_detects_tampering(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence.jsonl"
            append_evidence_event(ledger, topic_id="C01", status="PROPOSED", evidence={})
            with self.assertRaisesRegex(ValueError, "missing_evidence"):
                append_evidence_event(ledger, topic_id="C01", status="DISCOVERED", evidence={})
            append_evidence_event(ledger, topic_id="C01", status="DISCOVERED",
                                  evidence={"source_reference": "paper-or-dataset-url"})
            self.assertEqual(read_evidence_ledger(ledger)["status"], "PASS")
            lines = ledger.read_text(encoding="utf-8").splitlines()
            event = json.loads(lines[0])
            event["note"] = "tampered"
            ledger.write_text(json.dumps(event) + "\n" + lines[1] + "\n", encoding="utf-8")
            self.assertEqual(read_evidence_ledger(ledger)["status"], "FAIL")

    def test_evidence_cannot_skip_status(self):
        with tempfile.TemporaryDirectory() as tmp:
            ledger = Path(tmp) / "evidence.jsonl"
            with self.assertRaisesRegex(ValueError, "advance_one_step"):
                append_evidence_event(ledger, topic_id="S01", status="IMPLEMENTED",
                                      evidence={"commit_or_artifact_sha": "abc"})

if __name__ == "__main__":
    unittest.main()
