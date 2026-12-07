"""Offline unit tests for the fail-closed dataset manifest gate; stdlib only."""
import importlib.util
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).parents[1] / "validate_dataset_manifest.py"
spec = importlib.util.spec_from_file_location("manifest_validator", MODULE_PATH)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

def valid_record():
    return {
        "sample_id":"sample-001","source_url":"https://example.org/data",
        "source_owner":"Example Owner","licence_name":"Written Commercial ML Licence",
        "commercial_training":True,"commercial_deployment":True,
        "rights_evidence_url":"https://example.org/licence",
        "rights_review":"approved","origin_country":"Thailand",
        "beneficial_owner_country":"Thailand","processing_country":"Thailand",
        "china_control_review":"pass","provenance_review":"verified",
        "group_id":"site-01-session-01","split":"train",
        "label_status":"approved","privacy_review":"pass"
    }

class ManifestGateTests(unittest.TestCase):
    def test_complete_record_passes_metadata_gate(self):
        self.assertEqual(validator.validate_record(valid_record(), 1), [])

    def test_missing_rights_field_fails(self):
        record = valid_record()
        del record["rights_evidence_url"]
        self.assertTrue(any("rights_evidence_url" in e for e in validator.validate_record(record, 1)))

    def test_noncommercial_data_fails(self):
        record = valid_record()
        record["commercial_training"] = False
        self.assertTrue(any("commercial_training" in e for e in validator.validate_record(record, 1)))

    def test_unknown_origin_fails(self):
        record = valid_record()
        record["origin_country"] = "unknown"
        self.assertTrue(any("origin_country" in e for e in validator.validate_record(record, 1)))

    def test_china_origin_fails(self):
        record = valid_record()
        record["origin_country"] = "China"
        self.assertTrue(any("China-origin" in e for e in validator.validate_record(record, 1)))

    def test_unreviewed_privacy_fails(self):
        record = valid_record()
        record["privacy_review"] = "pending"
        self.assertTrue(any("privacy" in e for e in validator.validate_record(record, 1)))

    def test_invalid_split_fails(self):
        record = valid_record()
        record["split"] = "train_test"
        self.assertTrue(any("split" in e for e in validator.validate_record(record, 1)))

    def test_non_object_fails(self):
        self.assertTrue(validator.validate_record([], 1))

if __name__ == "__main__":
    unittest.main()
