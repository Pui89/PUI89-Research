"""Contract tests for the N02 deterministic thermal simulator."""
import unittest

from tools.shared_ai_core.n02_thermal.simulator import simulate_episode


class N02ThermalSimulatorTests(unittest.TestCase):
    def test_reproducible_nominal_episode_and_ground_truth(self):
        a = simulate_episode(steps=30)
        b = simulate_episode(steps=30)
        self.assertEqual(a, b)
        self.assertTrue(a["synthetic"])
        self.assertEqual("NONE", a["records"][0]["cooling_fault_gt"])
        self.assertEqual("KNOWN", a["records"][-1]["thermal_state_gt"])

    def test_cooling_fault_label_starts_at_declared_step(self):
        result = simulate_episode(steps=40, fault="FAN_DEGRADATION", fault_start_step=12)
        self.assertEqual("NONE", result["records"][11]["cooling_fault_gt"])
        self.assertEqual("FAN_DEGRADATION", result["records"][12]["cooling_fault_gt"])

    def test_sensor_fault_does_not_change_simulator_ground_truth(self):
        nominal = simulate_episode(steps=40)
        faulty = simulate_episode(steps=40, sensor_fault="DROPOUT", sensor_fault_start_step=10)
        self.assertEqual(
            [r["compute_temperature_gt_c"] for r in nominal["records"]],
            [r["compute_temperature_gt_c"] for r in faulty["records"]],
        )
        self.assertIsNone(faulty["records"][10]["observed_compute_c"])

    def test_stuck_sensor_holds_initial_observation_even_when_fault_starts_at_zero(self):
        result = simulate_episode(steps=20, sensor_fault="STUCK", sensor_fault_start_step=0)
        observed = [row["observed_compute_c"] for row in result["records"]]
        self.assertTrue(all(value == observed[0] for value in observed))

    def test_invalid_fault_configuration_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_episode(steps=20, fault="FAN_DEGRADATION")
        with self.assertRaises(ValueError):
            simulate_episode(steps=20, sensor_fault="UNKNOWN", sensor_fault_start_step=4)


if __name__ == "__main__":
    unittest.main()
