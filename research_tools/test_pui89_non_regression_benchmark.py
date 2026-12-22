#!/usr/bin/env python3
"""Unit tests for the PUI89 12-topic non-regression comparator."""
from __future__ import annotations

import copy
import unittest

from pui89_non_regression_benchmark import (
    TOPIC_IDS, BenchmarkInputError, compare,
)


def report(energy: float = 10.0, accuracy: float = 0.90) -> dict:
    topics = {}
    for topic in TOPIC_IDS:
        topics[topic] = {
            "safety_gate": "PASS",
            "quality_metrics": {
                "task_quality": {
                    "value": accuracy, "direction": "higher", "unit": "score"
                },
                "critical_error": {
                    "value": 0.10, "direction": "lower", "unit": "rate"
                },
            },
            "resource_metrics": {
                "energy_per_task": {
                    "value": energy, "direction": "lower", "unit": "J/task"
                },
                "peak_ram": {
                    "value": 256.0, "direction": "lower", "unit": "MB"
                },
            },
        }
    return {
        "schema_version": "1.0",
        "evidence_class": "SYNTHETIC_ONLY",
        "evaluation_manifest_sha256": "a" * 64,
        "split_manifest_sha256": "b" * 64,
        "hardware_profile_id": "same-cpu-profile-v1",
        "topics": topics,
    }


class NonRegressionTests(unittest.TestCase):
    def test_equal_quality_and_lower_energy_pass(self):
        result = compare(report(energy=10.0), report(energy=9.0))
        self.assertEqual(result["status"], "PASS_POINT_ESTIMATE_NON_REGRESSION")
        self.assertEqual(result["topic_count"], 12)
        self.assertEqual(len(result["resource_improvements"]), 12)
        self.assertEqual(result["regressions"], [])

    def test_any_quality_regression_rejects(self):
        baseline = report()
        candidate = report(energy=8.0)
        candidate["topics"]["S01"]["quality_metrics"]["task_quality"]["value"] = 0.899
        result = compare(baseline, candidate)
        self.assertEqual(result["status"], "REJECT_QUALITY_OR_SAFETY_REGRESSION")
        self.assertTrue(any(item.startswith("S01/task_quality") for item in result["regressions"]))

    def test_safety_gate_failure_rejects(self):
        candidate = report(energy=8.0)
        candidate["topics"]["H02"]["safety_gate"] = "FAIL"
        result = compare(report(), candidate)
        self.assertEqual(result["status"], "REJECT_QUALITY_OR_SAFETY_REGRESSION")
        self.assertIn("H02/safety_gate=FAIL", result["regressions"])

    def test_missing_topic_is_hold_input_error(self):
        candidate = report(energy=8.0)
        del candidate["topics"]["N02"]
        with self.assertRaises(BenchmarkInputError):
            compare(report(), candidate)

    def test_different_test_manifest_is_rejected_as_unpaired(self):
        candidate = report(energy=8.0)
        candidate["evaluation_manifest_sha256"] = "c" * 64
        with self.assertRaises(BenchmarkInputError):
            compare(report(), candidate)

    def test_no_resource_improvement_is_hold(self):
        result = compare(report(energy=10.0), report(energy=10.0))
        self.assertEqual(result["status"], "HOLD_NO_RESOURCE_BENEFIT_DEMONSTRATED")

    def test_metric_set_change_is_not_comparable(self):
        candidate = report(energy=8.0)
        del candidate["topics"]["C01"]["quality_metrics"]["critical_error"]
        with self.assertRaises(BenchmarkInputError):
            compare(report(), candidate)

    def test_invalid_baseline_safety_gate_cannot_be_used(self):
        baseline = report()
        candidate = report(energy=8.0)
        baseline["topics"]["S02"]["safety_gate"] = "FAIL"
        with self.assertRaises(BenchmarkInputError):
            compare(baseline, candidate)

    def test_not_applicable_safety_gate_is_allowed_if_unchanged(self):
        baseline = report()
        candidate = report(energy=8.0)
        baseline["topics"]["C01"]["safety_gate"] = "NOT_APPLICABLE"
        candidate["topics"]["C01"]["safety_gate"] = "NOT_APPLICABLE"
        result = compare(baseline, candidate)
        self.assertEqual(result["status"], "PASS_POINT_ESTIMATE_NON_REGRESSION")

    def test_fixture_is_not_a_product_benchmark(self):
        result = compare(report(), report(energy=9.0))
        self.assertEqual(result["evidence_class"], "SYNTHETIC_ONLY")
        self.assertEqual(result["statistical_non_inferiority"], "NOT_ESTABLISHED_POINT_ESTIMATES_ONLY")
        self.assertEqual(result["physical_validation"], "NOT_ESTABLISHED_BY_THIS_COMPARATOR")


if __name__ == "__main__":
    unittest.main()
