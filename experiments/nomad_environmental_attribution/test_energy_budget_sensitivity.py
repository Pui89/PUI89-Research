import copy
import unittest

from energy_budget_simulator import DEFAULT_CONFIG
from energy_budget_sensitivity import run_sensitivity


class SensitivityTests(unittest.TestCase):
    def test_five_parameters_three_multipliers(self):
        result = run_sensitivity(copy.deepcopy(DEFAULT_CONFIG))
        self.assertEqual(len(result["rows"]), 15)
        self.assertEqual(len({row["parameter"] for row in result["rows"]}), 5)
        self.assertEqual(result["multipliers"], [0.5, 1.0, 2.0])

    def test_baseline_case_matches_simulator(self):
        result = run_sensitivity(copy.deepcopy(DEFAULT_CONFIG))
        for row in result["rows"]:
            if row["multiplier"] == 1.0:
                self.assertEqual(row["daily_energy_wh"], 1.957667)

    def test_higher_fan_power_increases_energy(self):
        result = run_sensitivity(copy.deepcopy(DEFAULT_CONFIG))
        rows = [r for r in result["rows"] if r["parameter"] == "fan_power_w"]
        self.assertGreater(rows[2]["daily_energy_wh"], rows[1]["daily_energy_wh"])

    def test_all_rows_are_labeled_as_assumptions(self):
        result = run_sensitivity(copy.deepcopy(DEFAULT_CONFIG))
        self.assertIn("SIMULATED ONLY", result["notice"])
        self.assertTrue(all("NOT_MEASUREMENT" in r["evidence_status"] for r in result["rows"]))


if __name__ == "__main__":
    unittest.main()
