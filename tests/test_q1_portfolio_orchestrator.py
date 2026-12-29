"""Tests for PUI89 Q1 portfolio orchestration helpers."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from research_tools.run_q1_portfolio import build_parser, find_stage, parse_json_stdout, run_stage


class Q1PortfolioOrchestratorTests(unittest.TestCase):
    def test_synthetic_baseline_requires_explicit_opt_in(self):
        self.assertFalse(build_parser().parse_args([]).authorize_synthetic_baseline)
        self.assertTrue(build_parser().parse_args(["--authorize-synthetic-baseline"]).authorize_synthetic_baseline)
        self.assertFalse(build_parser().parse_args(["--skip-synthetic-baseline"]).authorize_synthetic_baseline)

    def test_ten_seed_stage_is_selected_exactly_once(self):
        stages = [
            {"stage": "72_WORKSTREAM_PLAN", "status": "PASS"},
            {"stage": "TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION", "status": "PASS"},
        ]
        self.assertEqual(
            find_stage(stages, "TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION"),
            stages[1],
        )

    def test_duplicate_stage_names_fail_closed(self):
        stages = [
            {"stage": "TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION"},
            {"stage": "TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION"},
        ]
        self.assertIsNone(find_stage(stages, "TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION"))

    def test_json_stdout_parser_accepts_structured_summary(self):
        stage = {"stdout": json.dumps({"status": "PASS", "workstreams": 72})}
        self.assertEqual(parse_json_stdout(stage), {"status": "PASS", "workstreams": 72})

    def test_json_stdout_parser_fails_closed_on_non_json(self):
        self.assertIsNone(parse_json_stdout({"stdout": "not json"}))

    def test_run_stage_records_success_and_command(self):
        result = run_stage(
            "UNIT_SMOKE", ["python", "-c", "print('ok')"], Path.cwd(), 10
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["stdout"].strip(), "ok")
        self.assertEqual(result["command"][-1], "print('ok')")


if __name__ == "__main__":
    unittest.main()
