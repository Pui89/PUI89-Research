import json
import tempfile
import unittest
from pathlib import Path

from tools.data_intake.validate_annotations import load_schema, validate_jsonl


class AnnotationValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.schema_path = self.root / "schema.json"
        self.schema_path.write_text(json.dumps({"tasks": {
            "detect": {"labels": ["coconut_bunch"], "bbox_required": True},
            "classify": {"labels": ["yellow", "brown"], "bbox_required": False}
        }}), encoding="utf-8")
        self.schema = load_schema(self.schema_path)

    def tearDown(self):
        self.temp.cleanup()

    def run_records(self, records):
        path = self.root / "labels.jsonl"
        path.write_text("\n".join(records) + "\n", encoding="utf-8")
        return validate_jsonl(path, self.schema)

    def test_valid_detection(self):
        report = self.run_records([json.dumps({
            "asset_id": "img-1", "task": "detect", "label": "coconut_bunch",
            "bbox": [0.1, 0.2, 0.8, 0.9]
        })])
        self.assertEqual(report["error_count"], 0)

    def test_rejects_unknown_task_and_label(self):
        report = self.run_records([
            json.dumps({"asset_id": "a", "task": "nope", "label": "x"}),
            json.dumps({"asset_id": "b", "task": "classify", "label": "green"})
        ])
        codes = {e["code"] for e in report["errors"]}
        self.assertIn("UNKNOWN_TASK", codes)
        self.assertIn("LABEL_NOT_IN_SCHEMA", codes)

    def test_rejects_invalid_bbox(self):
        report = self.run_records([json.dumps({
            "asset_id": "img-1", "task": "detect", "label": "coconut_bunch",
            "bbox": [0.8, 0.2, 0.1, 1.2]
        })])
        self.assertIn("BBOX_OUT_OF_RANGE_OR_EMPTY",
                      {e["code"] for e in report["errors"]})

    def test_rejects_duplicate_asset_task(self):
        row = json.dumps({"asset_id": "img-1", "task": "classify", "label": "yellow"})
        report = self.run_records([row, row])
        self.assertIn("DUPLICATE_ASSET_TASK",
                      {e["code"] for e in report["errors"]})

    def test_invalid_json_is_reported(self):
        report = self.run_records(["{bad json"])
        self.assertIn("INVALID_JSON", {e["code"] for e in report["errors"]})

    def test_never_approves_training_or_quality(self):
        report = self.run_records([json.dumps({
            "asset_id": "img-1", "task": "classify", "label": "yellow"
        })])
        self.assertFalse(report["training_approved"])
        self.assertFalse(report["annotation_quality_approved"])


if __name__ == "__main__":
    unittest.main()
