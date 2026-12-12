"""Unit tests for PUI89's 12-workstream annotation contracts; stdlib only."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

MODULE = Path(__file__).parents[1] / "validate_workstream_annotations.py"
spec = importlib.util.spec_from_file_location("annotation_validator", MODULE)
validator = importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)


class WorkstreamAnnotationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.registry = validator.load_registry()

    def make_record(self, workstream_id="P01", sample_id="s1", group_id="g1", split="train"):
        schema = self.registry[workstream_id]
        labels = {field: "annotated" for field in schema["label_fields"]}
        for field, allowed in schema.get("enums", {}).items():
            labels[field] = allowed[0]
        return {
            "sample_id": sample_id, "group_id": group_id,
            "workstream_id": workstream_id, "product_id": schema["product_id"],
            "split": split, "labels": labels
        }

    def test_registry_has_all_12_workstreams(self):
        self.assertEqual(set(self.registry), {f"P{i:02d}" for i in range(1, 13)})

    def test_minimal_contract_record_passes_for_each_workstream(self):
        for workstream_id in self.registry:
            with self.subTest(workstream_id=workstream_id):
                self.assertEqual(validator.validate_record(self.make_record(workstream_id), self.registry, 1), [])

    def test_missing_label_field_fails(self):
        record = self.make_record()
        del record["labels"]["bunch_stage"]
        errors = validator.validate_record(record, self.registry, 1)
        self.assertTrue(any("bunch_stage" in error for error in errors))

    def test_invalid_enum_fails(self):
        record = self.make_record()
        record["labels"]["bunch_stage"] = "ripe_purple"
        errors = validator.validate_record(record, self.registry, 1)
        self.assertTrue(any("invalid bunch_stage" in error for error in errors))

    def test_product_workstream_mismatch_fails(self):
        record = self.make_record("P01")
        record["product_id"] = "global-suv"
        errors = validator.validate_record(record, self.registry, 1)
        self.assertTrue(any("does not match" in error for error in errors))

    def test_group_leakage_fails(self):
        first = self.make_record("P01", "a", "same-sequence", "train")
        second = self.make_record("P01", "b", "same-sequence", "test")
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "annotations.jsonl"
            path.write_text(json.dumps(first) + "\\n" + json.dumps(second) + "\\n", encoding="utf-8")
            count, errors = validator.validate_file(path, self.registry)
        self.assertEqual(count, 2)
        self.assertTrue(any("group leakage" in error for error in errors))

    def test_empty_manifest_fails(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.jsonl"
            path.write_text("", encoding="utf-8")
            count, errors = validator.validate_file(path, self.registry)
        self.assertEqual(count, 0)
        self.assertTrue(any("empty" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
