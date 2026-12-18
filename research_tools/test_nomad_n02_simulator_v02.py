import tempfile
import unittest
from pathlib import Path

from nomad_n02_simulator_v02 import (
    DEFAULT_SCENARIOS, generate_dataset, simulate_scenario,
)


class N02SimulatorV02Tests(unittest.TestCase):
    def test_all_declared_scenarios_are_deterministic(self):
        for name in DEFAULT_SCENARIOS:
            a = simulate_scenario(name)
            b = simulate_scenario(name)
            self.assertEqual(a["frames"], b["frames"])
            self.assertEqual(a["data_class"], "SYNTHETIC")
            self.assertFalse(a["ground_truth_policy"]["training_authorized"])
            self.assertTrue(all(f["hazard_detection"] == "UNKNOWN" for f in a["frames"]))

    def test_uncertainty_can_only_expand_possible_sector_set(self):
        exact = simulate_scenario("moving_luggage", timestamp_uncertainty_s=0.0)
        uncertain = simulate_scenario("moving_luggage", timestamp_uncertainty_s=0.35)
        exact_counts = exact["summary"]["degraded_count"]
        uncertain_counts = uncertain["summary"]["degraded_count"]
        self.assertGreaterEqual(uncertain_counts, exact_counts)

    def test_energy_budget_is_never_exceeded(self):
        for budget in (0.0, 1.0, 2.0, 4.0):
            result = simulate_scenario("moving_luggage",
                                       energy_budget_mj_per_frame=budget)
            self.assertLessEqual(
                result["energy_model"]["modeled_cost_mj_per_frame"], budget + 1e-9
            )

    def test_camera_dropout_is_explicit_unknown_evidence(self):
        result = simulate_scenario("camera_dropout")
        dropped = [
            e for f in result["frames"] if 1.5 <= f["capture_time_s"] < 3.0
            for e in f["sensor_evidence"] if e["sensor_id"] == "CAM_FRONT"
        ]
        self.assertTrue(dropped)
        self.assertTrue(all(e["state"] == "UNKNOWN" for e in dropped))

    def test_dataset_manifest_and_hash_are_written(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = generate_dataset(tmp)
            self.assertEqual(result["record_count"], len(DEFAULT_SCENARIOS))
            self.assertEqual(len(result["data_sha256"]), 64)
            self.assertTrue((Path(tmp) / "nomad_n02_v02.jsonl").exists())
            self.assertFalse(result["training_authorized"])
            self.assertFalse(result["physical_validation"])

    def test_invalid_parameters_rejected(self):
        with self.assertRaises(ValueError):
            simulate_scenario("moving_luggage", dt_s=0)
        with self.assertRaises(ValueError):
            simulate_scenario("moving_luggage", energy_budget_mj_per_frame=-1)
        with self.assertRaises(ValueError):
            simulate_scenario("not_a_scenario")


if __name__ == "__main__":
    unittest.main()
