import json
import tempfile
import unittest
import uuid
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validate_manifest import validate_manifest


def valid_manifest():
    return {
        "schema_version": "1.0",
        "identity_scheme": "PUI89-PDI-1",
        "identity_status": "prototype",
        "product_code": "SEN",
        "product_instance_id": str(uuid.uuid4()),
        "assigned_at": "2026-12-20T10:00:00Z",
        "hardware": {"revision": "UNKNOWN", "components": []},
        "software": {"firmware_version": "UNKNOWN", "ai_models": []},
        "assets": [],
        "lifecycle_events": [{
            "event_id": str(uuid.uuid4()),
            "event_type": "identity-record-created",
            "occurred_at": "2026-12-20T10:00:00Z",
            "actor_role": "research-record",
            "evidence_refs": []
        }]
    }


class PDIManifestTests(unittest.TestCase):
    def test_valid_manifest_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "manifest.json"
            errors = validate_manifest(valid_manifest(), path)
            self.assertEqual(errors, [])

    def test_rejects_non_uuidv4(self):
        data = valid_manifest()
        data["product_instance_id"] = "not-a-uuid"
        with tempfile.TemporaryDirectory() as tmp:
            errors = validate_manifest(data, Path(tmp) / "manifest.json")
        self.assertTrue(any("UUIDv4" in error for error in errors))

    def test_rejects_unknown_product_code(self):
        data = valid_manifest()
        data["product_code"] = "XYZ"
        with tempfile.TemporaryDirectory() as tmp:
            errors = validate_manifest(data, Path(tmp) / "manifest.json")
        self.assertTrue(any("product_code" in error for error in errors))

    def test_rejects_path_traversal(self):
        data = valid_manifest()
        data["assets"] = [{"path": "../secret.txt", "sha256": "0" * 64}]
        with tempfile.TemporaryDirectory() as tmp:
            errors = validate_manifest(data, Path(tmp) / "manifest.json")
        self.assertTrue(any("stay within" in error for error in errors))

    def test_verifies_asset_hash(self):
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            content = b"PUI89 PDI test evidence"
            (root / "evidence.bin").write_bytes(content)
            data = valid_manifest()
            data["assets"] = [{
                "path": "evidence.bin",
                "sha256": hashlib.sha256(content).hexdigest()
            }]
            errors = validate_manifest(data, root / "manifest.json", verify_assets=True)
            self.assertEqual(errors, [])

    def test_detects_asset_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "evidence.bin").write_bytes(b"changed")
            data = valid_manifest()
            data["assets"] = [{"path": "evidence.bin", "sha256": "0" * 64}]
            errors = validate_manifest(data, root / "manifest.json", verify_assets=True)
        self.assertTrue(any("SHA-256 mismatch" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
