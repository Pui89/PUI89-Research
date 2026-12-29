import json
import tempfile
import unittest
from pathlib import Path

from tools.data_intake.validate_annotations import ACTIVE_TOPICS, load_schema, validate_jsonl


class AnnotationValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.schema_path = self.root / "schema.json"
        self.schema_path.write_text(json.dumps({
            "status": "ACTIVE_SYNTHETIC_GROUND_TRUTH_SCHEMA_DESIGN_ONLY",
            "policy": {
                "human_annotation": False,
                "ai_pseudo_labels": False,
                "allowed_ground_truth_sources": [
                    "deterministic_synthetic_scene_geometry"
                ],
            },
            "topics": [{"topic_id": topic} for topic in ACTIVE_TOPICS],
        }), encoding="utf-8")
        self.schema = load_schema(self.schema_path)

    def tearDown(self):
        self.temp.cleanup()

    def valid_record(self):
        return {
            "sample_id": "sample-001",
            "topic_id": "C01",
            "product_id": "Coconut Harvest AI",
            "source_asset_sha256": "a" * 64,
            "generator_or_simulator_version": "test-generator-v1",
            "seed": 89,
            "capture_or_simulation_timestamp": "2026-12-30T00:00:00Z",
            "coordinate_frame": "synthetic_scene",
            "units": {"appearance_score": "dimensionless"},
            "ground_truth_source": "deterministic_synthetic_scene_geometry",
            "ground_truth_rule_version": "appearance-v1",
            "split": "train",
            "label": "appearance_group_1",
        }

    def run_records(self, records):
        path = self.root / "labels.jsonl"
        path.write_text("\n".join(records) + "\n", encoding="utf-8")
        return validate_jsonl(path, self.schema)

    def test_valid_detection(self):
        report = self.run_records([json.dumps(self.valid_record())])
        self.assertTrue(report["valid"])
        self.assertEqual(report["records"], 1)
        self.assertEqual(report["errors"], [])

    def test_rejects_unknown_task_and_label(self):
        row = self.valid_record()
        row["topic_id"] = "X99"
        row["ground_truth_source"] = "model_prediction"
        report = self.run_records([json.dumps(row)])
        codes = {error["code"] for error in report["errors"]}
        self.assertIn("UNKNOWN_CANONICAL_TOPIC", codes)
        self.assertIn("GROUND_TRUTH_SOURCE_NOT_ALLOWED", codes)

    def test_rejects_invalid_bbox(self):
        row = self.valid_record()
        row["bbox"] = [0.8, 0.2, 0.1, 1.2]
        row["sample_id"] = ""
        report = self.run_records([json.dumps(row)])
        self.assertIn("MISSING_REQUIRED_FIELD", {e["code"] for e in report["errors"]})

    def test_rejects_duplicate_asset_task(self):
        row = self.valid_record()
        report = self.run_records([json.dumps(row), json.dumps(row)])
        self.assertIn("DUPLICATE_SAMPLE_ID", {e["code"] for e in report["errors"]})

    def test_invalid_json_is_reported(self):
        report = self.run_records(["{bad json"])
        self.assertIn("INVALID_JSON", {e["code"] for e in report["errors"]})

    def test_never_approves_training_or_quality(self):
        report = self.run_records([json.dumps(self.valid_record())])
        self.assertNotIn("training_approved", report)
        self.assertNotIn("annotation_quality_approved", report)
        self.assertTrue(report["valid"])


if __name__ == "__main__":
    unittest.main()
