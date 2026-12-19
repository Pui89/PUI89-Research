import tempfile
import unittest
from pathlib import Path

from nomad_n02_simulator_v02 import (
    DEFAULT_SCENARIOS, generate_dataset, simulate_scenario, _inside_sensor_fov,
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

    def test_front_camera_uses_actual_120_degree_fov(self):
        self.assertTrue(_inside_sensor_fov("CAM_FRONT", 0.0))
        self.assertTrue(_inside_sensor_fov("CAM_FRONT", 60.0))
        self.assertFalse(_inside_sensor_fov("CAM_FRONT", 60.1))
        self.assertFalse(_inside_sensor_fov("CAM_FRONT", 90.0))
        self.assertFalse(_inside_sensor_fov("CAM_FRONT", -90.0))

    def test_zero_energy_budget_produces_unknown_attribution(self):
        result = simulate_scenario(
            "moving_luggage", energy_budget_mj_per_frame=0.0
        )
        self.assertEqual(result["energy_model"]["selected_sensors"], [])
        self.assertEqual(result["energy_model"]["modeled_cost_mj_per_frame"], 0.0)
        self.assertTrue(all(
            frame["attribution"]["state"] == "UNKNOWN"
            and frame["sensor_evidence"] == []
            for frame in result["frames"]
        ))

    def test_all_sensors_unavailable_yields_unknown(self):
        result = simulate_scenario(
            "moving_luggage", unavailable_sensors=("CAM_FRONT", "PROX_RING")
        )
        self.assertTrue(all(
            frame["attribution"]["state"] == "UNKNOWN"
            and all(e["state"] == "UNKNOWN" for e in frame["sensor_evidence"])
            for frame in result["frames"]
        ))

    def test_unknown_sensor_identifier_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_scenario("moving_luggage", unavailable_sensors=("THERMAL",))

    def test_timestamp_interval_records_full_interval_sampling(self):
        result = simulate_scenario(
            "clock_uncertainty", timestamp_uncertainty_s=0.18
        )
        entries = [
            evidence
            for frame in result["frames"]
            for evidence in frame["sensor_evidence"]
            if "interval_sample_count" in evidence
        ]
        self.assertTrue(entries)
        self.assertTrue(all(e["interval_sample_count"] > 1 for e in entries))
        self.assertTrue(all(e["interval_max_step_s"] == 0.01 for e in entries))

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
