import unittest

from pui89_core.h02_simulator import SCENARIOS, generate_scenarios


class TestH02Simulator(unittest.TestCase):
    def test_reproducible_and_complete_scenario_set(self):
        a = generate_scenarios(seed=89, repeats=2)
        b = generate_scenarios(seed=89, repeats=2)
        self.assertEqual(a, b)
        self.assertEqual(len(a), len(SCENARIOS) * 2)

    def test_ground_truth_is_explicit_simulator_state(self):
        for record in generate_scenarios():
            self.assertEqual(record["ground_truth"]["source"], "simulator_scenario_state")
            self.assertTrue(record["ground_truth"]["is_synthetic"])
            self.assertFalse(record["provenance"]["human_annotation"])
            self.assertFalse(record["provenance"]["pseudo_label"])

    def test_common_cause_faults_are_explicit(self):
        records = {r["scenario"]: r for r in generate_scenarios()}
        self.assertEqual(records["shared_power_failure"]["common_cause_fault"], "power")
        self.assertEqual(records["stale_sensor_cluster"]["common_cause_fault"], "clock")
        self.assertIsNone(records["shared_power_failure"]["sensors"]["smoke"])

    def test_invalid_repeat_count_rejected(self):
        with self.assertRaises(ValueError):
            generate_scenarios(repeats=0)

    def test_hash_present(self):
        for record in generate_scenarios():
            self.assertEqual(len(record["record_sha256"]), 64)


if __name__ == "__main__":
    unittest.main()
