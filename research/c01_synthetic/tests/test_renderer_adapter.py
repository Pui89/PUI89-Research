import json
import tempfile
import unittest
from pathlib import Path

from c01_contract import ConfigError
from renderer_adapter import render_configured_samples, sha256_file


def approved_config():
    # Test-only operational ranges; not proposed as PUI89 visual definitions.
    return {
        "schema_version": "c01-scene-config/1.0",
        "founder_approval": {"status": "APPROVED", "approval_ref": "TEST_FIXTURE_ONLY"},
        "profiles": {
            "G0": {"features": {"f1": {"min": 0, "max": 1}, "f2": {"min": 0, "max": 1}}},
            "G1": {"features": {"f1": {"min": 2, "max": 3}, "f2": {"min": 0, "max": 1}}},
            "G2": {"features": {"f1": {"min": 0, "max": 1}, "f2": {"min": 2, "max": 3}}},
            "G3": {"features": {"f1": {"min": 2, "max": 3}, "f2": {"min": 2, "max": 3}}},
        },
        "nuisance_ranges": {"light": {"min": 0, "max": 1}},
    }


def scene(sample_id="test-0001", group_id="G0"):
    return {
        "sample_id": sample_id,
        "group_id": group_id,
        "seed": 17,
        "class_parameters": {"f1": 0.5 if group_id in ("G0", "G2") else 2.5,
                             "f2": 0.5 if group_id in ("G0", "G1") else 2.5},
        "nuisance_parameters": {"light": 0.5},
    }


class FakeRenderer:
    """Test double only: writes bytes, not a valid image and not a real renderer."""
    def render(self, scene_spec, destination: Path):
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(("test-fixture:" + scene_spec["sample_id"]).encode())


class EmptyRenderer:
    def render(self, scene_spec, destination: Path):
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(b"")


class RendererAdapterTests(unittest.TestCase):
    def setUp(self):
        self.info = {"name": "TEST_DOUBLE", "version": "0", "output_extension": ".png"}

    def test_binds_pre_render_label_to_rendered_file_hash(self):
        with tempfile.TemporaryDirectory() as tmp:
            records = render_configured_samples(
                approved_config(), [scene()], FakeRenderer(), tmp, self.info)
            self.assertEqual(records[0]["label_source"], "PRE_RENDER_SCENE_CONFIGURATION")
            self.assertEqual(records[0]["evidence_class"], "SYNTHETIC")
            self.assertEqual(records[0]["renderer"]["status"], "RENDERED")
            image = Path(tmp) / records[0]["image_path"]
            self.assertEqual(records[0]["image_sha256"], sha256_file(image))
            manifest = Path(tmp) / "c01.synthetic.manifest.jsonl"
            self.assertTrue(manifest.is_file())
            self.assertEqual(json.loads(manifest.read_text())["sample_id"], "test-0001")

    def test_unapproved_profiles_fail_before_renderer_call(self):
        config = approved_config()
        config["founder_approval"] = {"status": "NOT_APPROVED", "approval_ref": None}
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ConfigError):
                render_configured_samples(config, [scene()], FakeRenderer(), tmp, self.info)
            self.assertFalse((Path(tmp) / "c01.synthetic.manifest.jsonl").exists())

    def test_empty_renderer_output_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(RuntimeError):
                render_configured_samples(
                    approved_config(), [scene()], EmptyRenderer(), tmp, self.info)
            self.assertFalse((Path(tmp) / "c01.synthetic.manifest.jsonl").exists())

    def test_duplicate_ids_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                render_configured_samples(
                    approved_config(), [scene(), scene()], FakeRenderer(), tmp, self.info)

    def test_path_traversal_sample_id_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                render_configured_samples(
                    approved_config(), [scene("../escape")], FakeRenderer(), tmp, self.info)


if __name__ == "__main__":
    unittest.main()
