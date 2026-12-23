#!/usr/bin/env python3
"""Determinism and evidence-boundary tests for C02/N02 physics benchmarks."""
from __future__ import annotations
import unittest
from run_topic_specific_physics_benchmarks import simulate_c02, simulate_n02


class TopicSpecificPhysicsTests(unittest.TestCase):
    def test_c02_stereo_reconstruction_is_deterministic_and_metric(self):
        a = simulate_c02(200, 8901)
        b = simulate_c02(200, 8901)
        self.assertEqual(a, b)
        self.assertEqual(a["status"], "SIMULATED_STEREO_METRICS")
        self.assertGreater(a["valid_two_view_samples"], 0)
        self.assertIsNotNone(a["mean_3d_center_error_m"])
        self.assertIsNotNone(a["mean_range_absolute_error_m"])
        self.assertIsNotNone(a["mean_reprojection_error_px"])

    def test_n02_uses_independent_validation_and_test_episodes(self):
        a = simulate_n02(100, 9001)
        b = simulate_n02(100, 9001)
        self.assertEqual(a, b)
        self.assertEqual(a["status"], "SIMULATED_DYNAMIC_THERMAL_DIAGNOSIS_AND_CONTROL")
        self.assertGreater(a["validation_episodes"], 0)
        self.assertGreater(a["independent_test_episodes"], 0)
        self.assertIn("test_f1", a["diagnostic"])
        self.assertIn("feedback_fan_energy_mean_wh", a["controller_comparison"])

    def test_n02_does_not_claim_hardware_validation(self):
        report = simulate_n02(100, 9001)
        self.assertTrue(any("not measured hardware" in item
                            for item in report["limitations"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
