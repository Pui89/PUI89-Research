import tempfile
import unittest
import zipfile
from pathlib import Path
from pui89_archive_preflight import inspect_zip, validate_member

class ArchivePreflightTests(unittest.TestCase):
    def test_safe_archive_passes_without_extraction(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "safe.zip"
            with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                zf.writestr("images/frame001.jpg", b"small-test-image")
                zf.writestr("labels/instances.csv", "id,label\n1,coconut\n")
            result = inspect_zip(path, 1024 * 1024, 100, 200.0, None)
            self.assertEqual(result["status"], "PASS")
            self.assertFalse(result["extracted"])
            self.assertFalse(result["downloaded"])
            self.assertEqual(result["member_count"], 2)

    def test_path_traversal_is_held(self):
        info = zipfile.ZipInfo("../escape.txt")
        self.assertIn("path_traversal", validate_member(info, 200.0))

    def test_absolute_path_is_held(self):
        info = zipfile.ZipInfo("/tmp/escape.txt")
        self.assertIn("absolute_path", validate_member(info, 200.0))

    def test_expected_hash_mismatch_is_held(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "safe.zip"
            with zipfile.ZipFile(path, "w") as zf:
                zf.writestr("a.txt", "a")
            result = inspect_zip(path, 1024, 10, 200.0, "0" * 64)
            self.assertEqual(result["status"], "HOLD")
            self.assertIn("archive_sha256_mismatch", result["issues"])

if __name__ == "__main__":
    unittest.main()
