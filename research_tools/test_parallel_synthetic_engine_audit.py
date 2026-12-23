#!/usr/bin/env python3
"""Regression tests for the generator's standalone dataset integrity audit."""
from __future__ import annotations
import contextlib
import io
import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
import parallel_synthetic_engine as engine


class GeneratorAuditTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "dataset"
        self.root.mkdir()
        args = Namespace(output_dir=str(self.root), seed=8901, scenarios=20, variants=2)
        engine.generate(args)

    def tearDown(self):
        self.temp.cleanup()

    def run_audit(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            code = engine.audit(Namespace(dataset_dir=str(self.root)))
        return code, json.loads(output.getvalue())

    def test_generated_dataset_passes_strict_audit(self):
        code, report = self.run_audit()
        self.assertEqual(code, 0)
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["topics"], 12)
        self.assertEqual(report["records_audited"], 480)

    def test_manifest_topic_omission_fails(self):
        path = self.root / "manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["topics"].pop("M02")
        path.write_text(json.dumps(manifest), encoding="utf-8")
        code, report = self.run_audit()
        self.assertEqual(code, 1)
        self.assertIn("manifest_topic_registry_mismatch", report["problems"])

    def test_row_title_corruption_fails(self):
        path = self.root / "C01.jsonl"
        lines = path.read_text(encoding="utf-8").splitlines()
        row = json.loads(lines[0])
        row["topic_title"] = "wrong topic"
        lines[0] = json.dumps(row, sort_keys=True, separators=(",", ":"))
        path.write_text("\\n".join(lines) + "\\n", encoding="utf-8")
        code, report = self.run_audit()
        self.assertEqual(code, 1)
        self.assertTrue(any("C01:sha256_mismatch" in item for item in report["problems"]))

    def test_reassigned_group_split_fails_even_with_updated_hash(self):
        path = self.root / "C02.jsonl"
        lines = path.read_text(encoding="utf-8").splitlines()
        row = json.loads(lines[0])
        row["split"] = "test" if row["split"] != "test" else "train"
        lines[0] = json.dumps(row, sort_keys=True, separators=(",", ":"))
        raw = ("\\n".join(lines) + "\\n").encode("utf-8")
        path.write_bytes(raw)
        manifest_path = self.root / "manifest.json"
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        import hashlib
        manifest["topics"]["C02"]["sha256"] = hashlib.sha256(raw).hexdigest()
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        code, report = self.run_audit()
        self.assertEqual(code, 1)
        self.assertTrue(any("C02:non_deterministic_group_split" in item
                            for item in report["problems"]))

    def test_manifest_total_count_mismatch_fails(self):
        path = self.root / "manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        manifest["total_records"] += 1
        path.write_text(json.dumps(manifest), encoding="utf-8")
        code, report = self.run_audit()
        self.assertEqual(code, 1)
        self.assertIn("manifest_total_record_count_mismatch", report["problems"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
