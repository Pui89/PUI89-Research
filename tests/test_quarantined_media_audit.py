"""Offline tests for quarantined media audit safety and status boundaries."""
import tempfile
import unittest
from pathlib import Path

from tools.data_intake.audit_quarantined_media import audit


class QuarantinedMediaAuditTests(unittest.TestCase):
    def test_non_media_entries_are_skipped(self):
        report = audit({"files": [{"path": "labels.csv"}]}, Path("."))
        self.assertEqual(report["media_items_audited"], 0)
        self.assertIs(report["training_approved"], False)

    def test_path_traversal_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            report = audit({"files": [{"path": "../escape.jpg"}]}, root)
        self.assertEqual(report["results"][0]["status"], "BLOCKED_PATH_OR_FILE")

    def test_missing_media_file_is_blocked(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = audit({"files": [{"path": "missing.mp4"}]}, Path(tmp))
        self.assertEqual(report["results"][0]["status"], "BLOCKED_PATH_OR_FILE")

    def test_image_file_is_reported_without_training_approval(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "broken.jpg").write_bytes(b"not-an-image")
            report = audit({"files": [{"path": "broken.jpg", "sha256": "bad"}]}, root)
        item = report["results"][0]
        self.assertEqual(item["manifest_hash_status"], "MISMATCH_OR_UNDECLARED")
        self.assertIn(item["status"], ("NOT_INSPECTED", "CORRUPT_OR_UNSUPPORTED"))
        self.assertIs(report["training_approved"], False)


if __name__ == "__main__":
    unittest.main()
