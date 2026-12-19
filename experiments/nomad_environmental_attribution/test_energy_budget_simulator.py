import copy
import unittest

from energy_budget_simulator import DEFAULT_CONFIG, run_simulation, simulate_policy, validate_config


class EnergyBudgetTests(unittest.TestCase):
    def test_default_profile_has_24_hours(self):
        result = run_simulation(copy.deepcopy(DEFAULT_CONFIG))
        self.assertEqual(result["baseline"]["profile_hours_per_day"], 24.0)

    def test_adaptive_policy_uses_less_energy_than_always_on(self):
        result = run_simulation(copy.deepcopy(DEFAULT_CONFIG))
        self.assertLess(result["adaptive"]["total_energy_wh_per_day"],
                        result["baseline"]["total_energy_wh_per_day"])
        self.assertGreater(result["estimated_energy_reduction_percent"], 0)

    def test_more_fan_minutes_increase_energy(self):
        config = copy.deepcopy(DEFAULT_CONFIG)
        before = simulate_policy(config, "adaptive_event_driven")["total_energy_wh_per_day"]
        config["daily_schedule"][-1]["fan_minutes"] += 20
        after = simulate_policy(config, "adaptive_event_driven")["total_energy_wh_per_day"]
        self.assertGreater(after, before)

    def test_event_time_cannot_exceed_segment(self):
        config = copy.deepcopy(DEFAULT_CONFIG)
        config["daily_schedule"][0]["events"] = 100
        config["daily_schedule"][0]["event_duration_min"] = 10
        with self.assertRaises(ValueError):
            validate_config(config)

    def test_outputs_are_explicitly_simulated(self):
        result = run_simulation(copy.deepcopy(DEFAULT_CONFIG))
        self.assertTrue(result["adaptive"]["not_a_measured_runtime_or_battery_selection"])
        self.assertIn("SIMULATED ONLY", result["notice"])


if __name__ == "__main__":
    unittest.main()
