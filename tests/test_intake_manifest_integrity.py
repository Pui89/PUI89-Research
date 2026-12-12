"""Unit tests for strict intake-manifest integrity validation."""
import hashlib
import tempfile
import unittest
from pathlib import Path

from tools.data_intake.validate_intake_manifest import validate


class ManifestValidationTests(unittest.TestCase):
    def setUp(self):
        self.payload = b"sample-quarantine-bytes"
        self.digest = hashlib.sha256(self.payload).hexdigest()
        self.manifest = {
            "rights_reviewed": True,
            "commercial_ml_cleared": True,
            "asset_provenance_reviewed": True,
            "privacy_reviewed": True,
            "training_approved": True,
            "files": [{
                "path": "sample.jpg",
                "bytes": len(self.payload),
                "sha256": self.digest,
                "kind": "image_candidate",
            }],
            "summary": {
                "files": 1,
                "image_candidates": 1,
                "video_candidates": 0,
                "by_kind": {"image_candidate": 1},
                "uncompressed_bytes": len(self.payload),
            },
        }

    def test_valid_manifest_and_file_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sample.jpg").write_bytes(self.payload)
            self.assertEqual(validate(self.manifest, root), [])

    def test_clearance_defaults_fail_closed(self):
        self.manifest["training_approved"] = False
        self.assertTrue(any("training_approved" in e for e in validate(self.manifest)))

    def test_path_traversal_rejected(self):
        self.manifest["files"][0]["path"] = "../outside.jpg"
        self.assertTrue(any("safe relative path" in e for e in validate(self.manifest)))

    def test_duplicate_paths_rejected(self):
        self.manifest["files"].append(dict(self.manifest["files"][0]))
        self.assertTrue(any("duplicate file path" in e for e in validate(self.manifest)))

    def test_summary_mismatch_rejected(self):
        self.manifest["summary"]["image_candidates"] = 99
        self.assertTrue(any("summary.image_candidates mismatch" in e for e in validate(self.manifest)))

    def test_file_hash_mismatch_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sample.jpg").write_bytes(b"tampered")
            errors = validate(self.manifest, root)
            self.assertTrue(any("SHA-256 mismatch" in e for e in errors))

    def test_symlinked_parent_directory_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            real_dir = root / "real"
            real_dir.mkdir()
            (real_dir / "sample.jpg").write_bytes(self.payload)
            alias = root / "alias"
            try:
                alias.symlink_to(real_dir, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("directory symlinks are unavailable on this platform")
            self.manifest["files"][0]["path"] = "alias/sample.jpg"
            errors = validate(self.manifest, root)
            self.assertTrue(any("symlinked path component" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
