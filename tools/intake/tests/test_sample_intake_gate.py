import csv
import tempfile
import unittest
from pathlib import Path

from validate_sample_intake_plan import REQUIRED, row_errors, validate


def base_row():
    return {
        "source_id": "TEST-001", "dataset": "test", "official_url": "https://example.org/data",
        "license_name": "CC BY 4.0", "license_url": "https://creativecommons.org/licenses/by/4.0/",
        "commercial_ai_training": "YES", "copy_retention_allowed": "YES",
        "media_origin_country": "Australia", "rights_holder_country": "Australia",
        "asset_level_provenance": "VERIFIED", "china_origin_screen": "PASS",
        "decision": "PASS", "download_authorized": "YES", "sample_scope": "10 files",
        "human_approval_ref": "FOUNDER-APPROVAL-001", "notes": "test"
    }


class SampleIntakeGateTests(unittest.TestCase):
    def test_complete_approved_sample_row_passes(self):
        self.assertEqual(row_errors(base_row()), [])

    def test_hold_cannot_download(self):
        row = base_row()
        row["decision"] = "HOLD"
        self.assertTrue(any("requires decision PASS" in e for e in row_errors(row)))

    def test_unknown_origin_blocks_download(self):
        row = base_row()
        row["media_origin_country"] = "UNVERIFIED"
        self.assertTrue(any("verified media_origin_country" in e for e in row_errors(row)))

    def test_unverified_country_blocks_download(self):
        row = base_row()
        row["media_origin_country"] = "UNVERIFIED"
        self.assertTrue(any("verified media_origin_country" in e for e in row_errors(row)))

    def test_china_origin_blocks_download(self):
        row = base_row()
        row["media_origin_country"] = "China"
        self.assertTrue(any("China-linked" in e for e in row_errors(row)))

    def test_no_china_screen_required(self):
        row = base_row()
        row["china_origin_screen"] = "UNVERIFIED"
        self.assertTrue(any("china_origin_screen=PASS" in e for e in row_errors(row)))

    def test_asset_provenance_required(self):
        row = base_row()
        row["asset_level_provenance"] = "PARTIAL"
        self.assertTrue(any("asset_level_provenance=VERIFIED" in e for e in row_errors(row)))

    def test_human_approval_required(self):
        row = base_row()
        row["human_approval_ref"] = ""
        self.assertTrue(any("human_approval_ref" in e for e in row_errors(row)))

    def test_rights_must_allow_copy_retention(self):
        row = base_row()
        row["copy_retention_allowed"] = "UNCLEAR"
        self.assertTrue(any("copy_retention_allowed" in e for e in row_errors(row)))

    def test_candidate_register_is_fail_closed(self):
        content = (
            "source_id,dataset,official_url,license_name,license_url,commercial_ai_training,"
            "copy_retention_allowed,media_origin_country,rights_holder_country,asset_level_provenance,"
            "china_origin_screen,decision,download_authorized,sample_scope,human_approval_ref,notes\n"
            "A,Dataset,https://example.org/data,CC BY 4.0,https://creativecommons.org/licenses/by/4.0/,"
            "YES,UNCLEAR,UNVERIFIED,US,PARTIAL,UNVERIFIED,HOLD,NO,10 files,,Hold\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "candidates.csv"
            path.write_text(content, encoding="utf-8")
            code, messages = validate(path)
            self.assertEqual(code, 0)
            self.assertIn("Sample-acquisition authorized: 0", messages)
            self.assertTrue(any("STRUCTURE PASS" in m for m in messages))

    def test_duplicate_source_id_fails(self):
        row = base_row()
        fields = list(REQUIRED) + ["notes"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "dup.csv"
            with path.open("w", newline="", encoding="utf-8") as f:
                writer = csv.DictWriter(f, fieldnames=fields)
                writer.writeheader()
                writer.writerow(row)
                writer.writerow(row)
            code, messages = validate(path)
            self.assertNotEqual(code, 0)
            self.assertTrue(any("duplicated" in m for m in messages))


if __name__ == "__main__":
    unittest.main()
