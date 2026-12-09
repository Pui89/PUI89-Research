import json
import tempfile
import unittest
from pathlib import Path

from tools.data_intake.profile_annotation_coverage import profile


class AnnotationProfileTests(unittest.TestCase):
    def setUp(self):
        self.schema = {"tasks": {"fruit_stage": {"labels": ["green", "yellow", "brown"]}}}

    def test_reports_counts_and_unique_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.jsonl"
            path.write_text(
                json.dumps({"asset_id": "a1", "task": "fruit_stage", "label": "green"}) + "\n" +
                json.dumps({"asset_id": "a2", "task": "fruit_stage", "label": "green"}) + "\n",
                encoding="utf-8",
            )
            report = profile(path, self.schema)
            task = report["tasks"]["fruit_stage"]
            self.assertEqual(task["class_counts"]["green"], 2)
            self.assertEqual(task["unique_asset_count"], 2)

    def test_flags_missing_classes(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.jsonl"
            path.write_text(json.dumps(
                {"asset_id": "a1", "task": "fruit_stage", "label": "green"}
            ) + "\n", encoding="utf-8")
            report = profile(path, self.schema)
            self.assertEqual(report["tasks"]["fruit_stage"]["missing_classes"],
                             ["yellow", "brown"])

    def test_flags_low_support_class(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.jsonl"
            path.write_text(json.dumps(
                {"asset_id": "a1", "task": "fruit_stage", "label": "green"}
            ) + "\n", encoding="utf-8")
            report = profile(path, self.schema, min_class_count=2)
            self.assertEqual(report["tasks"]["fruit_stage"]["low_support_classes"], ["green"])

    def test_rejects_unknown_task_and_bad_label(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.jsonl"
            rows = [
                {"asset_id": "a1", "task": "unknown", "label": "green"},
                {"asset_id": "a2", "task": "fruit_stage", "label": "purple"},
            ]
            path.write_text("\n".join(json.dumps(x) for x in rows) + "\n", encoding="utf-8")
            report = profile(path, self.schema)
            self.assertEqual(report["error_count"], 2)

    def test_malformed_json_is_reported(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.jsonl"
            path.write_text("{bad json}\n", encoding="utf-8")
            report = profile(path, self.schema)
            self.assertEqual(report["errors"][0]["code"], "INVALID_JSON")

    def test_never_approves_training(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "labels.jsonl"
            path.write_text(json.dumps(
                {"asset_id": "a1", "task": "fruit_stage", "label": "green"}
            ) + "\n", encoding="utf-8")
            report = profile(path, self.schema)
            self.assertFalse(report["annotation_coverage_approved"])
            self.assertFalse(report["training_approved"])


if __name__ == "__main__":
    unittest.main()
