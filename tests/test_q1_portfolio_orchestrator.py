"""Tests for PUI89 Q1 portfolio orchestration helpers."""
from __future__ import annotations

import json
import unittest
from pathlib import Path

from research_tools.run_q1_portfolio import parse_json_stdout, run_stage


class Q1PortfolioOrchestratorTests(unittest.TestCase):
    def test_json_stdout_parser_accepts_structured_summary(self):
        stage = {"stdout": json.dumps({"status": "PASS", "workstreams": 72})}
        self.assertEqual(parse_json_stdout(stage), {"status": "PASS", "workstreams": 72})

    def test_json_stdout_parser_fails_closed_on_non_json(self):
        self.assertIsNone(parse_json_stdout({"stdout": "not json"}))

    def test_ten_seed_stage_is_recognized_by_current_portfolio_gate(self):
        from research_tools.run_q1_portfolio import find_multiseed_stage
        stage = {"stage": "TEN_SEED_12_TOPIC_SYNTHETIC_EXECUTION", "status": "PASS"}
        self.assertEqual(find_multiseed_stage([stage]), stage)

    def test_legacy_five_seed_stage_is_supported_for_old_reports(self):
        from research_tools.run_q1_portfolio import find_multiseed_stage
        stage = {"stage": "FIVE_SEED_12_TOPIC_SYNTHETIC_EXECUTION", "status": "PASS"}
        self.assertEqual(find_multiseed_stage([stage]), stage)

    def test_missing_multiseed_stage_fails_closed(self):
        from research_tools.run_q1_portfolio import find_multiseed_stage
        self.assertIsNone(find_multiseed_stage([]))

    def test_run_stage_records_success_and_command(self):
        result = run_stage(
            "UNIT_SMOKE", ["python", "-c", "print('ok')"], Path.cwd(), 10
        )
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["stdout"].strip(), "ok")
        self.assertEqual(result["command"][-1], "print('ok')")


if __name__ == "__main__":
    unittest.main()
