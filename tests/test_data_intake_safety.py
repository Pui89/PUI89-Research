"""Regression tests for PUI89's fail-closed data intake tools.

Run from repository root:
    python -m unittest discover -s tests -p 'test_data_intake_safety.py' -v
"""
from __future__ import annotations

import importlib.util
import json
import pathlib
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_module(name: str, relative_path: str):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative_path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {relative_path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class HuggingFaceInventoryTests(unittest.TestCase):
    def test_media_classification(self):
        module = load_module(
            "inventory_hf", "tools/data_intake/inventory_huggingface_dataset.py"
        )
        cases = {
            "images/tree.JPG": "image",
            "clips/field.mp4": "video",
            "audio/sample.wav": "audio",
            "labels/train.jsonl": "tabular",
            "depth/frame.npy": "depth_or_array",
            "archive/data.zip": "archive",
            "README.md": "other",
        }
        for path, expected in cases.items():
            with self.subTest(path=path):
                self.assertEqual(module.classify(path), expected)


class TrainingGateTests(unittest.TestCase):
    def run_gate(self, manifest):
        with tempfile.TemporaryDirectory() as tmp:
            path = pathlib.Path(tmp) / "manifest.json"
            path.write_text(json.dumps(manifest), encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(ROOT / "tools/training/training_gate.py"),
                 "--manifest", str(path)],
                capture_output=True, text=True, check=False,
            )

    def test_empty_manifest_is_blocked(self):
        result = self.run_gate({
            "rights_reviewed": True,
            "commercial_ml_cleared": True,
            "asset_provenance_reviewed": True,
            "privacy_reviewed": True,
            "training_approved": True,
            "files": [],
        })
        self.assertEqual(result.returncode, 3)
        self.assertIn("nonempty_file_inventory", result.stderr)

    def test_unreviewed_manifest_is_blocked(self):
        result = self.run_gate({
            "rights_reviewed": False,
            "commercial_ml_cleared": False,
            "asset_provenance_reviewed": False,
            "privacy_reviewed": False,
            "training_approved": False,
            "files": [{"path": "image.jpg", "sha256": "a" * 64}],
        })
        self.assertEqual(result.returncode, 3)
        self.assertIn("rights_reviewed", result.stderr)


class ZipIntakeSafetyTests(unittest.TestCase):
    def test_zip_slip_path_is_rejected(self):
        module = load_module("intake_zip", "tools/data_intake/intake_rgbd_zip.py")
        self.assertFalse(module.safe_member_name("../escape.jpg"))
        self.assertFalse(module.safe_member_name("/absolute/file.jpg"))
        self.assertFalse(module.safe_member_name("C:/escape.jpg"))
        self.assertTrue(module.safe_member_name("images/tree.jpg"))

    def test_valid_zip_creates_quarantined_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            archive = root / "sample.zip"
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("images/tree.jpg", b"not-a-real-image")
                zf.writestr("clips/field.mp4", b"not-a-real-video")
            out = root / "extracted"
            manifest = root / "manifest.json"
            result = subprocess.run(
                [sys.executable, str(ROOT / "tools/data_intake/intake_rgbd_zip.py"),
                 "--archive", str(archive), "--out", str(out),
                 "--manifest", str(manifest)],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            data = json.loads(manifest.read_text(encoding="utf-8"))
            self.assertEqual(data["summary"]["image_candidates"], 1)
            self.assertEqual(data["summary"]["video_candidates"], 1)
            self.assertFalse(data["rights_reviewed"])
            self.assertFalse(data["training_approved"])
            self.assertEqual(len(data["files"]), 2)

    def test_zip_slip_archive_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp)
            archive = root / "unsafe.zip"
            with zipfile.ZipFile(archive, "w") as zf:
                zf.writestr("../escape.jpg", b"blocked")
            result = subprocess.run(
                [sys.executable, str(ROOT / "tools/data_intake/intake_rgbd_zip.py"),
                 "--archive", str(archive), "--out", str(root / "out"),
                 "--manifest", str(root / "manifest.json")],
                capture_output=True, text=True, check=False,
            )
            self.assertEqual(result.returncode, 3)
            self.assertIn("unsafe archive path", result.stdout + result.stderr)
            self.assertFalse((root / "escape.jpg").exists())


if __name__ == "__main__":
    unittest.main()
