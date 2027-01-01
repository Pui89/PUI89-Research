"""Tests for the H02-only priority execution lane."""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from research_tools.run_h02_priority import build_h02_seed, run


class H02PriorityRunnerTests(unittest.TestCase):
    def test_h02_seed_builds_only_h02_with_verified_hashes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "seed_8901"
            result = build_h02_seed(root, 8901, 120, evaluate_baseline=False)
            manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
            rows = [json.loads(line) for line in (root / "H02.jsonl").read_text(encoding="utf-8").splitlines()]
            self.assertEqual(set(manifest["topics"]), {"H02"})
            self.assertEqual(result["record_count"], 120)
            self.assertEqual(len(rows), 120)
            self.assertEqual(result["structural_audit"]["status"], "PASS")
            self.assertEqual(result["semantic_audit"]["status"], "PASS")
            self.assertEqual(result["outcome_audit"]["records"], 120)
            self.assertEqual(result["evidence_class"], "SYNTHETIC_ONLY")

    def test_priority_runner_requires_ten_unique_seeds(self):
        with tempfile.TemporaryDirectory() as temporary:
            with self.assertRaisesRegex(ValueError, "at least ten unique"):
                run(Path(temporary) / "out", 1200, [8901], authorize=True)

    def test_priority_runner_requires_explicit_baseline_authorization(self):
        with tempfile.TemporaryDirectory() as temporary:
            seeds = [8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901]
            with self.assertRaisesRegex(ValueError, "explicit"):
                run(Path(temporary) / "out", 1200, seeds, authorize=False)


if __name__ == "__main__":
    unittest.main()
