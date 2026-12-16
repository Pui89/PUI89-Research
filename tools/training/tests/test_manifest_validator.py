"""Offline unit and CLI integration tests for the PUI89 manifest gate; stdlib only."""
import contextlib
import importlib.util
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).parents[1] / "validate_dataset_manifest.py"
spec = importlib.util.spec_from_file_location("manifest_validator", MODULE_PATH)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

def valid_record(sample_id="sample-001", split="train"):
    return {
        "sample_id":sample_id, "source_url":"https://example.org/data",
        "source_owner":"Example Owner", "licence_name":"Written Commercial ML Licence",
        "commercial_training":True, "commercial_deployment":True,
        "rights_evidence_url":"https://example.org/licence", "rights_review":"approved",
        "origin_country":"Thailand", "beneficial_owner_country":"Thailand",
        "processing_country":"Thailand", "china_control_review":"pass",
        "provenance_review":"verified", "group_id":"site-01-session-01",
        "split":split, "label_status":"approved", "privacy_review":"pass",
        "product_id":"coconut-harvest-ai", "topic_id":"C01", "workstream_id":"C01",
        "asset_sha256":"a"*64
    }

class ManifestGateTests(unittest.TestCase):
    def test_complete_record_passes_metadata_gate(self):
        self.assertEqual(validator.validate_record(valid_record(), 1), [])

    def test_missing_rights_field_fails(self):
        record = valid_record(); del record["rights_evidence_url"]
        self.assertTrue(any("rights_evidence_url" in e for e in validator.validate_record(record, 1)))

    def test_noncommercial_data_fails(self):
        record = valid_record(); record["commercial_training"] = False
        self.assertTrue(any("commercial_training" in e for e in validator.validate_record(record, 1)))

    def test_unknown_origin_fails(self):
        record = valid_record(); record["origin_country"] = "unknown"
        self.assertTrue(any("origin_country" in e for e in validator.validate_record(record, 1)))

    def test_china_origin_media_is_allowed(self):
        record = valid_record(); record["origin_country"] = "China (PRC)"
        self.assertEqual(validator.validate_record(record, 1), [])

    def test_china_beneficial_owner_for_media_is_not_technology_origin(self):
        record = valid_record(); record["beneficial_owner_country"] = "China"
        self.assertEqual(validator.validate_record(record, 1), [])

    def test_china_processing_is_blocked(self):
        record = valid_record(); record["processing_country"] = "China"
        self.assertTrue(any("China-based processing is prohibited" in e for e in validator.validate_record(record, 1)))

    def test_unreviewed_privacy_fails(self):
        record = valid_record(); record["privacy_review"] = "pending"
        self.assertTrue(any("privacy" in e for e in validator.validate_record(record, 1)))

    def test_invalid_split_fails(self):
        record = valid_record(); record["split"] = "train_test"
        self.assertTrue(any("split" in e for e in validator.validate_record(record, 1)))

    def test_invalid_product_or_topic_fails(self):
        record = valid_record(); record["product_id"] = "inactive-product"
        self.assertTrue(any("product_id" in e for e in validator.validate_record(record, 1)))
        record = valid_record(); record["topic_id"] = "P01"; record["workstream_id"] = "P01"
        self.assertTrue(any("topic_id must be one of the canonical topic IDs" in e for e in validator.validate_record(record, 1)))

    def test_legacy_workstream_alias_must_match_topic_id(self):
        record = valid_record(); record["workstream_id"] = "C02"
        self.assertTrue(any("legacy workstream_id must match canonical topic_id" in e for e in validator.validate_record(record, 1)))

    def test_topic_product_ownership_mismatch_fails(self):
        record = valid_record(); record["product_id"] = "global-suv"
        self.assertTrue(any("topic/product ownership mismatch" in e for e in validator.validate_record(record, 1)))

    def test_bad_asset_hash_fails(self):
        record = valid_record(); record["asset_sha256"] = "not-a-hash"
        self.assertTrue(any("asset_sha256" in e for e in validator.validate_record(record, 1)))

    def run_manifest(self, records):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "manifest.jsonl"
            path.write_text("".join(json.dumps(r)+"\n" for r in records), encoding="utf-8")
            output = io.StringIO()
            with patch.object(sys, "argv", ["validator", str(path)]), contextlib.redirect_stdout(output):
                code = validator.main()
            return code, output.getvalue()

    def test_group_leakage_holds(self):
        first, second = valid_record("sample-a", "train"), valid_record("sample-b", "test")
        code, output = self.run_manifest([first, second])
        self.assertEqual(code, 1); self.assertIn("group leakage", output)

    def test_duplicate_sample_id_holds(self):
        first, second = valid_record("duplicate", "train"), valid_record("duplicate", "train")
        code, output = self.run_manifest([first, second])
        self.assertEqual(code, 1); self.assertIn("duplicate sample_id", output)

    def test_non_object_fails(self):
        self.assertTrue(validator.validate_record([], 1))

if __name__ == "__main__":
    unittest.main()
