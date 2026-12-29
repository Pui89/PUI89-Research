import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


acq = load("zenodo_acquirer", "tools/data_intake/zenodo_public_file_acquirer.py")
trainer = load("real_image_trainer", "tools/training/train_approved_real_image_baseline.py")


class RealMediaWorkflowTests(unittest.TestCase):
    def test_probe_rejects_non_numeric_record_id(self):
        with self.assertRaises(ValueError):
            acq.probe_record("../../etc/passwd")

    def test_acquisition_fails_closed_without_download_ready(self):
        with tempfile.TemporaryDirectory() as directory:
            approval = Path(directory) / "approval.json"
            approval.write_text(json.dumps({"status": "HOLD"}), encoding="utf-8")
            with self.assertRaises(ValueError):
                acq.acquire(approval, Path(directory) / "quarantine")

    def test_acquisition_rejects_non_zenodo_host(self):
        with tempfile.TemporaryDirectory() as directory:
            approval = Path(directory) / "approval.json"
            approval.write_text(json.dumps({
                "asset_id": "A",
                "file_name": "x.mp4",
                "download_url": "https://evil.example/api/records/1234/files/x.mp4/content",
                "source_url": "https://zenodo.org/records/1234",
                "rights_evidence_url": "https://zenodo.org/records/1234",
                "license_name": "CC BY 4.0",
                "expected_md5": "0" * 32,
                "status": "DOWNLOAD-READY",
                "access_lawful": True,
                "download_permission": True,
                "commercial_use": True,
                "license_review": "PASS",
                "rights_review": "PASS",
                "technology_exclusion_review": "PASS",
                "processing_country": "Thailand",
                "approved_by": "Founder",
                "approved_at_utc": "2026-12-12T18:00:00Z",
            }), encoding="utf-8")
            with self.assertRaises(PermissionError):
                acq.acquire(approval, Path(directory) / "quarantine")

    def test_real_image_training_is_blocked_by_synthetic_only_policy(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            with self.assertRaisesRegex(PermissionError, "prohibits human annotation"):
                trainer.run(root / "annotations.csv", root / "rights.jsonl",
                            root / "approval.json", root / "model.joblib",
                            root / "metrics.json")
            self.assertFalse((root / "model.joblib").exists())
            self.assertFalse((root / "metrics.json").exists())

    def test_training_is_blocked_even_when_legacy_rights_are_present(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            approval = root / "approval.json"
            approval.write_text(json.dumps({
                "approval_status": "APPROVED",
                "approved_asset_subsets": [{"asset_id": "A", "subset_id": "S", "use_type": "train"}],
            }), encoding="utf-8")
            with self.assertRaises(PermissionError):
                trainer.run(root / "annotations.csv", root / "rights.jsonl",
                            approval, root / "model.joblib", root / "metrics.json")


if __name__ == "__main__":
    unittest.main()
