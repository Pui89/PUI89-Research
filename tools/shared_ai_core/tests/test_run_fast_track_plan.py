"""Tests for the deterministic 72-workstream plan CLI."""
import json
import tempfile
import unittest
from pathlib import Path

from tools.shared_ai_core.run_fast_track_plan import (
    DEFAULT_PORTFOLIO,
    build_plan,
    write_json_atomic,
)


class FastTrackPlanCliTests(unittest.TestCase):
    def test_default_plan_covers_all_72_pairs_and_preserves_lanes(self):
        plan = build_plan(DEFAULT_PORTFOLIO, workers=12)
        self.assertEqual(6, plan["products"])
        self.assertEqual(12, plan["topics"])
        self.assertEqual(72, plan["workstreams"])
        self.assertEqual(12, plan["lanes"]["PRIMARY_FAST_TRACK"])
        self.assertEqual(60, plan["lanes"]["ADAPTATION_GATE"])
        self.assertEqual(72, len(plan["packets"]))
        self.assertEqual("PLAN_GENERATED_NOT_EXECUTED", plan["evidence_status"])
        self.assertFalse(plan["workstream_execution_started"])
        self.assertFalse(plan["dataset_download_started"])
        self.assertFalse(plan["model_training_started"])

    def test_full_72_worker_capacity_is_accepted(self):
        plan = build_plan(DEFAULT_PORTFOLIO, workers=72)
        self.assertEqual(72, plan["requested_workers"])
        self.assertEqual(72, plan["max_workers"])

    def test_invalid_worker_counts_are_rejected(self):
        for workers in (0, -1, 73):
            with self.subTest(workers=workers):
                with self.assertRaises(ValueError):
                    build_plan(DEFAULT_PORTFOLIO, workers=workers)

    def test_atomic_writer_emits_parseable_json(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            output = Path(temp_dir) / "nested" / "plan.json"
            write_json_atomic(output, {"status": "PLAN_ONLY", "count": 72})
            self.assertEqual(
                {"status": "PLAN_ONLY", "count": 72},
                json.loads(output.read_text(encoding="utf-8")),
            )
            self.assertEqual(["plan.json"], [p.name for p in output.parent.iterdir()])


if __name__ == "__main__":
    unittest.main()
