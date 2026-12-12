import importlib.util
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("asset_use_gate", ROOT / "tools/data_intake/validate_asset_use_rights.py")
gate = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gate)

def record(**overrides):
    value = {
        "asset_id": "a1", "subset_id": "s1", "use_type": "train", "status": "TRAIN-READY",
        "source_url": "https://x.example/a", "rights_holder": "owner", "license_name": "CC BY 4.0",
        "rights_evidence_url": "https://x.example/licence", "access_lawful": True,
        "file_level_scope": "file and subset", "media_origin_country": "Germany",
        "beneficial_owner_country": "Germany", "technology_dependency_origin": "Germany", "processing_country": "Thailand",
        "provenance_review": "PASS", "privacy_review": "PASS", "commercial_use": True,
        "ai_training_permission": True, "evaluation_permission": True, "derivative_permission": True,
        "download_permission": True, "file_sha256": "a" * 64, "reviewer": "reviewer",
        "reviewed_at_utc": "2026-12-12T10:00:00Z", "rights_review": "PASS",
        "technology_exclusion_review": "PASS"
    }
    value.update(overrides)
    return value

class GateTests(unittest.TestCase):
    def test_non_china_media_origin_allowed(self):
        self.assertEqual(gate.validate_record(record(), 1), [])

    def test_china_media_origin_blocked(self):
        self.assertTrue(any("China-origin media prohibited" in x for x in gate.validate_record(record(media_origin_country="China"), 1)))

    def test_china_beneficial_owner_blocked(self):
        self.assertTrue(any("China-linked beneficial_owner_country prohibited" in x for x in gate.validate_record(record(beneficial_owner_country="China"), 1)))

    def test_unknown_media_origin_blocks_reuse(self):
        self.assertTrue(any("media_origin_country must identify" in x for x in gate.validate_record(record(media_origin_country="Unknown"), 1)))

    def test_china_tech_dependency_blocked(self):
        self.assertTrue(any("technology dependency" in x for x in gate.validate_record(record(technology_dependency_origin="China"), 1)))

    def test_china_processing_blocked(self):
        self.assertTrue(any("processing prohibited" in x for x in gate.validate_record(record(processing_country="China"), 1)))

    def test_sharealike_needs_exact_review(self):
        self.assertTrue(any("CC BY-SA" in x for x in gate.validate_record(record(license_name="CC BY-SA 4.0"), 1)))

    def test_license_families_are_distinct(self):
        self.assertEqual(gate.classify_license("CC BY 4.0"), "CC-BY")
        self.assertEqual(gate.classify_license("CC BY-SA 4.0"), "CC-BY-SA")
        self.assertEqual(gate.classify_license("CC BY-NC 4.0"), "CC-BY-NC")
        self.assertEqual(gate.classify_license("CC BY-ND 4.0"), "CC-BY-ND")
        self.assertEqual(gate.classify_license("CC BY-NC-SA 4.0"), "CC-BY-NC-SA")
        self.assertEqual(gate.classify_license("Custom licence"), "CUSTOM")

    def test_nd_requires_separate_derivative_review(self):
        errors=gate.validate_record(record(license_name="CC BY-ND 4.0"),1)
        self.assertTrue(any("CC BY-ND" in x for x in errors))

    def test_nd_can_clear_only_after_exact_use_review(self):
        value=record(license_name="CC BY-ND 4.0",license_review="PASS")
        self.assertEqual(gate.validate_record(value,1), [])

    def test_sharealike_requires_distinct_review_message(self):
        errors=gate.validate_record(record(license_name="CC BY-SA 4.0"),1)
        self.assertTrue(any("CC BY-SA" in x for x in errors))

    def test_outside_china_processing_description_is_not_blocked(self):
        value=record(processing_country="NOT_PROCESSED; future processing must be outside China")
        self.assertEqual(gate.validate_record(value,1), [])

    def test_china_processing_location_is_blocked(self):
        value=record(processing_country="Beijing, China")
        self.assertTrue(any("China-based processing prohibited" in x for x in gate.validate_record(value,1)))

    def test_noncommercial_rejected_for_training(self):
        self.assertTrue(any("CC BY-NC" in x for x in gate.validate_record(record(license_name="CC BY-NC 4.0"), 1)))

    def test_test_only_not_training(self):
        self.assertEqual(gate.validate_record(record(use_type="test", status="TEST-ONLY", ai_training_permission=False), 1), [])

    def test_noncommercial_cannot_be_used_for_commercial_test(self):
        self.assertTrue(any("CC BY-NC" in x for x in gate.validate_record(record(use_type="test", status="TEST-ONLY", ai_training_permission=False, license_name="CC BY-NC 4.0"), 1)))

    def test_free_access_not_reuse(self):
        self.assertTrue(any("access-only" in x for x in gate.validate_record(record(status="FREE-ACCESS-ONLY"), 1)))

    def test_free_access_needs_no_hash_or_privacy_clearance(self):
        value = record(use_type="access", status="FREE-ACCESS-ONLY")
        value.pop("file_sha256")
        value.pop("privacy_review")
        value.pop("provenance_review")
        value.pop("beneficial_owner_country")
        self.assertEqual(gate.validate_record(value, 1), [])

    def test_download_ready_is_separate_from_quarantine(self):
        self.assertEqual(gate.validate_record(record(use_type="download", status="DOWNLOAD-READY"), 1), [])

    def test_quarantine_needs_download_permission(self):
        self.assertTrue(any("lawful acquisition" in x for x in gate.validate_record(record(use_type="quarantine", status="QUARANTINE", download_permission=False), 1)))

    def test_annotation_needs_derivative_permission(self):
        self.assertTrue(any("derivative/annotation" in x for x in gate.validate_record(record(use_type="annotate", status="ANNOTATE-READY", derivative_permission=False), 1)))

    def test_train_needs_privacy_pass(self):
        self.assertTrue(any("privacy_review" in x for x in gate.validate_record(record(privacy_review="HOLD"), 1)))

if __name__ == "__main__":
    unittest.main()
