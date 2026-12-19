"""Adversarial-input tests for the independent N02 artifact validator."""
import json
import tempfile
import unittest
from pathlib import Path

from nomad_n02_simulator_v02 import generate_dataset
from validate_nomad_n02_dataset_v02 import validate_dataset


class N02ValidatorHardeningTests(unittest.TestCase):
    def _generated(self, root: Path) -> tuple[Path, Path]:
        generate_dataset(root)
        return root / "nomad_n02_v02.jsonl", root / "manifest.json"

    def test_invalid_utf8_returns_validation_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, manifest = self._generated(Path(tmp))
            data.write_bytes(b"\xff")
            result = validate_dataset(data, manifest)
            self.assertFalse(result["valid"])
            self.assertIn("JSONL_UTF8_DECODE_ERROR", result["errors"])

    def test_manifest_must_be_json_object(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, manifest = self._generated(Path(tmp))
            manifest.write_text("[]", encoding="utf-8")
            result = validate_dataset(data, manifest)
            self.assertFalse(result["valid"])
            self.assertIn("MANIFEST_NOT_OBJECT", result["errors"])

    def test_malformed_manifest_json_returns_validation_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, manifest = self._generated(Path(tmp))
            manifest.write_text("{", encoding="utf-8")
            result = validate_dataset(data, manifest)
            self.assertFalse(result["valid"])
            self.assertTrue(any(
                error.startswith("MANIFEST_READ_OR_PARSE_ERROR:")
                for error in result["errors"]
            ))

    def test_non_object_frame_is_rejected_without_crashing(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, manifest = self._generated(Path(tmp))
            record = json.loads(data.read_text(encoding="utf-8").splitlines()[0])
            record["frames"][0] = "not-a-frame"
            data.write_text(json.dumps(record) + "\n", encoding="utf-8")
            result = validate_dataset(data, manifest)
            self.assertFalse(result["valid"])
            self.assertIn("RECORD_0_FRAME_0_NOT_OBJECT", result["errors"])

    def test_non_object_sensor_evidence_is_rejected_without_crashing(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, manifest = self._generated(Path(tmp))
            record = json.loads(data.read_text(encoding="utf-8").splitlines()[0])
            record["frames"][0]["sensor_evidence"] = ["not-an-object"]
            data.write_text(json.dumps(record) + "\n", encoding="utf-8")
            result = validate_dataset(data, manifest)
            self.assertFalse(result["valid"])
            self.assertIn("RECORD_0_FRAME_0_SENSOR_0_NOT_OBJECT", result["errors"])

    def test_boolean_energy_values_are_not_accepted_as_numbers(self):
        with tempfile.TemporaryDirectory() as tmp:
            data, manifest = self._generated(Path(tmp))
            record = json.loads(data.read_text(encoding="utf-8").splitlines()[0])
            record["energy_model"]["budget_mj_per_frame"] = True
            data.write_text(json.dumps(record) + "\n", encoding="utf-8")
            result = validate_dataset(data, manifest)
            self.assertFalse(result["valid"])
            self.assertIn("RECORD_0_ENERGY_VALUES_MISSING_OR_INVALID", result["errors"])


if __name__ == "__main__":
    unittest.main()
