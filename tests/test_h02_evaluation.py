import unittest

from pui89_core.h02_simulator import generate_scenarios
from pui89_core.h02_evaluation import evaluate_record, evaluate_records


class TestH02Evaluation(unittest.TestCase):
    def test_shared_power_failure_abstains(self):
        record = next(r for r in generate_scenarios()
                      if r["scenario"] == "shared_power_failure")
        result = evaluate_record(record)
        self.assertEqual(result["decision"], "UNKNOWN")

    def test_stale_sensor_cluster_abstains(self):
        record = next(r for r in generate_scenarios()
                      if r["scenario"] == "stale_sensor_cluster")
        self.assertEqual(evaluate_record(record)["decision"], "UNKNOWN")

    def test_nominal_and_supported_hazard_scenarios(self):
        rows = {r["scenario"]: evaluate_record(r) for r in generate_scenarios()}
        self.assertEqual(rows["nominal_no_hazard"]["decision"], "NO_HAZARD_SUPPORTED")
        self.assertEqual(rows["fire_supported"]["decision"], "HAZARD_SUPPORTED")
        self.assertEqual(rows["smoke_sensor_failed"]["decision"], "HAZARD_SUPPORTED")

    def test_metrics_keep_unknown_and_synthetic_scope_visible(self):
        result = evaluate_records(generate_scenarios(repeats=2))
        summary = result["summary"]
        self.assertEqual(summary["record_count"], 12)
        self.assertGreater(summary["unknown_count"], 0)
        self.assertTrue(summary["synthetic_only"])
        self.assertTrue(summary["not_real_world_validation"])
        self.assertGreaterEqual(summary["decision_coverage"], 0.0)
        self.assertLessEqual(summary["decision_coverage"], 1.0)

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_records([])


if __name__ == "__main__":
    unittest.main()
