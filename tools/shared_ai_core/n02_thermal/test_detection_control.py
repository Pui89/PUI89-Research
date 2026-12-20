"""Contract tests for N02 residual screening and control baseline."""
import unittest

from tools.shared_ai_core.n02_thermal.controller import energy_aware_control
from tools.shared_ai_core.n02_thermal.detector import (
    compute_thermal_residuals,
    screen_cooling_degradation,
)
from tools.shared_ai_core.n02_thermal.simulator import simulate_episode


def observations_from_episode(episode):
    # Test-only synthetic sensor fixture. GT is deliberately copied into
    # observed channels to test deterministic pipeline plumbing, not accuracy.
    return [{
        "observed_compute_c": r["compute_temperature_gt_c"],
        "observed_sink_c": r["sink_temperature_gt_c"],
        "observed_enclosure_c": r["enclosure_temperature_gt_c"],
        "workload_power_w": r["workload_power_w"],
    } for r in episode["records"]]


class N02DetectionControlTests(unittest.TestCase):
    def test_nominal_residuals_are_reproducible_and_screen_clean(self):
        episode = simulate_episode(steps=80)
        obs = observations_from_episode(episode)
        a = compute_thermal_residuals(obs, dt_seconds=1.0, ambient_c=25.0)
        b = compute_thermal_residuals(obs, dt_seconds=1.0, ambient_c=25.0)
        self.assertEqual(a, b)
        result = screen_cooling_degradation(a, threshold_c=0.03, window=8)
        self.assertEqual("NO_ALARM", result["status"])

    def test_invalid_observation_breaks_residual_continuity(self):
        obs = observations_from_episode(simulate_episode(steps=8))
        obs[3]["observed_sink_c"] = None
        residuals = compute_thermal_residuals(obs, dt_seconds=1.0, ambient_c=25.0)
        self.assertIsNone(residuals[3]["sink_residual_c"])
        self.assertIsNone(residuals[4]["sink_residual_c"])

    def test_detector_rejects_invalid_configuration(self):
        with self.assertRaises(ValueError):
            screen_cooling_degradation([], threshold_c=0)
        with self.assertRaises(ValueError):
            compute_thermal_residuals([], dt_seconds=0, ambient_c=25)

    def test_controller_respects_normalized_bounds_and_critical_override(self):
        decision = energy_aware_control(predicted_compute_c=85.0)
        self.assertEqual(1.0, decision.fan_command)
        self.assertEqual(0.25, decision.workload_limit)
        self.assertTrue(0 <= decision.fan_command <= 1)
        self.assertTrue(0 <= decision.workload_limit <= 1)

    def test_controller_rejects_invalid_limits(self):
        with self.assertRaises(ValueError):
            energy_aware_control(predicted_compute_c=50, critical_compute_c=60,
                                 target_compute_c=65)


if __name__ == "__main__":
    unittest.main()
