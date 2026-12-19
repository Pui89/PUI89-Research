import hashlib
import json
import math
import tempfile
import unittest
from pathlib import Path

from nomad_n02_simulator_v02 import (
    DEFAULT_SCENARIOS,
    generate_dataset,
    simulate_scenario,
    _inside_sensor_fov,
    _interval_samples,
)


class N02SimulatorV02Tests(unittest.TestCase):
    def test_all_declared_scenarios_are_deterministic_and_synthetic(self):
        for name in DEFAULT_SCENARIOS:
            first = simulate_scenario(name)
            second = simulate_scenario(name)
            self.assertEqual(first, second)
            self.assertEqual(first["data_class"], "SYNTHETIC")
            self.assertFalse(first["ground_truth_policy"]["training_authorized"])
            self.assertTrue(all(
                frame["hazard_detection"] == "UNKNOWN"
                for frame in first["frames"]
            ))

    def test_front_camera_uses_actual_120_degree_fov(self):
        self.assertTrue(_inside_sensor_fov("CAM_FRONT", 0.0))
        self.assertTrue(_inside_sensor_fov("CAM_FRONT", 60.0))
        self.assertFalse(_inside_sensor_fov("CAM_FRONT", 60.1))
        self.assertFalse(_inside_sensor_fov("CAM_FRONT", -60.1))
        self.assertFalse(_inside_sensor_fov("CAM_FRONT", 90.0))
        self.assertTrue(_inside_sensor_fov("PROX_RING", 179.9))

    def test_interval_sampling_covers_bounds_with_maximum_step(self):
        samples = _interval_samples(0.0, 0.181, 0.01)
        self.assertEqual(samples[0], 0.0)
        self.assertAlmostEqual(samples[-1], 0.181)
        self.assertLessEqual(max(b - a for a, b in zip(samples, samples[1:])), 0.01)

    def test_zero_energy_budget_produces_unknown_attribution(self):
        result = simulate_scenario("moving_luggage", energy_budget_mj_per_frame=0.0)
        self.assertEqual(result["energy_model"]["selected_sensors"], [])
        self.assertEqual(result["energy_model"]["modeled_cost_mj_per_frame"], 0.0)
        self.assertTrue(all(
            frame["attribution"]["state"] == "UNKNOWN"
            and frame["sensor_evidence"] == []
            for frame in result["frames"]
        ))

    def test_energy_budget_is_never_exceeded(self):
        for budget in (0.0, 1.0, 2.0, 4.0):
            result = simulate_scenario(
                "moving_luggage", energy_budget_mj_per_frame=budget
            )
            self.assertLessEqual(
                result["energy_model"]["modeled_cost_mj_per_frame"],
                budget + 1e-9,
            )

    def test_all_sensors_unavailable_yields_unknown(self):
        result = simulate_scenario(
            "moving_luggage", unavailable_sensors=("CAM_FRONT", "PROX_RING")
        )
        self.assertTrue(all(
            frame["attribution"]["state"] == "UNKNOWN"
            and all(item["state"] == "UNKNOWN" for item in frame["sensor_evidence"])
            for frame in result["frames"]
        ))

    def test_one_unavailable_sensor_is_explicit_unknown_evidence(self):
        result = simulate_scenario(
            "moving_luggage", unavailable_sensors=("CAM_FRONT",)
        )
        evidence = [
            item for frame in result["frames"] for item in frame["sensor_evidence"]
            if item["sensor_id"] == "CAM_FRONT"
        ]
        self.assertTrue(evidence)
        self.assertTrue(all(
            item["state"] == "UNKNOWN"
            and item["reason"] == "SYNTHETIC_SENSOR_UNAVAILABLE"
            for item in evidence
        ))

    def test_camera_dropout_is_explicit_unknown_evidence(self):
        result = simulate_scenario("camera_dropout")
        dropped = [
            item for frame in result["frames"]
            if 1.5 <= frame["capture_time_s"] < 3.0
            for item in frame["sensor_evidence"]
            if item["sensor_id"] == "CAM_FRONT"
        ]
        self.assertTrue(dropped)
        self.assertTrue(all(
            item["state"] == "UNKNOWN"
            and item["reason"] == "SYNTHETIC_DROPOUT"
            for item in dropped
        ))

    def test_uncertainty_does_not_narrow_possible_sector_set(self):
        exact = simulate_scenario(
            "moving_luggage", timestamp_uncertainty_s=0.0
        )
        uncertain = simulate_scenario(
            "moving_luggage", timestamp_uncertainty_s=0.35
        )
        exact_by_frame = {
            frame["frame_index"]: frame for frame in exact["frames"]
        }
        uncertain_by_frame = {
            frame["frame_index"]: frame for frame in uncertain["frames"]
        }
        for index, exact_frame in exact_by_frame.items():
            uncertain_frame = uncertain_by_frame[index]
            for exact_item in exact_frame["sensor_evidence"]:
                matching = next(
                    item for item in uncertain_frame["sensor_evidence"]
                    if item["sensor_id"] == exact_item["sensor_id"]
                )
                if "possible_sectors" in exact_item and "possible_sectors" in matching:
                    self.assertTrue(
                        set(exact_item["possible_sectors"]).issubset(
                            set(matching["possible_sectors"])
                        )
                    )

    def test_dataset_jsonl_manifest_and_hash_are_consistent(self):
        with tempfile.TemporaryDirectory() as tmp:
            result = generate_dataset(tmp)
            root = Path(tmp)
            data_path = root / "nomad_n02_v02.jsonl"
            manifest_path = root / "manifest.json"
            raw = data_path.read_bytes()
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            records = [
                json.loads(line)
                for line in raw.decode("utf-8").splitlines()
            ]
            self.assertEqual(len(records), len(DEFAULT_SCENARIOS))
            self.assertEqual(manifest["record_count"], len(records))
            self.assertEqual(manifest["scenario_ids"], list(DEFAULT_SCENARIOS))
            self.assertEqual(manifest["data_sha256"], hashlib.sha256(raw).hexdigest())
            self.assertEqual(manifest["data_bytes"], len(raw))
            self.assertEqual(result["manifest_sha256"], hashlib.sha256(
                manifest_path.read_bytes()
            ).hexdigest())
            self.assertFalse(manifest["training_authorized"])
            self.assertFalse(manifest["physical_validation"])
            for record in records:
                self.assertEqual(record["data_class"], "SYNTHETIC")
                self.assertFalse(record["ground_truth_policy"]["training_authorized"])
                self.assertEqual(
                    record["summary"]["frame_count"], len(record["frames"])
                )
                for frame in record["frames"]:
                    self.assertIn(
                        frame["attribution"]["state"],
                        ("OBSERVED", "DEGRADED", "UNKNOWN"),
                    )
                    self.assertEqual(frame["hazard_detection"], "UNKNOWN")

    def test_empty_or_duplicate_scenario_lists_are_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                generate_dataset(tmp, ())
            with self.assertRaises(ValueError):
                generate_dataset(tmp, ("moving_luggage", "moving_luggage"))

    def test_invalid_sensor_identifier_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_scenario("moving_luggage", unavailable_sensors=("THERMAL",))

    def test_invalid_and_non_finite_parameters_are_rejected(self):
        invalid_calls = (
            {"dt_s": 0},
            {"duration_s": -1},
            {"energy_budget_mj_per_frame": -1},
            {"timestamp_uncertainty_s": -0.1},
            {"speed_mps": float("nan")},
            {"clock_offset_s": float("inf")},
        )
        for kwargs in invalid_calls:
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    simulate_scenario("moving_luggage", **kwargs)

    def test_independent_artifact_validator_accepts_generated_dataset(self):
        from validate_nomad_n02_dataset_v02 import validate_dataset

        with tempfile.TemporaryDirectory() as tmp:
            generate_dataset(tmp)
            root = Path(tmp)
            result = validate_dataset(
                root / "nomad_n02_v02.jsonl", root / "manifest.json"
            )
            self.assertTrue(result["valid"], result["errors"])
            self.assertEqual(result["record_count"], len(DEFAULT_SCENARIOS))
            self.assertFalse(result["training_authorized"])

    def test_independent_artifact_validator_detects_tampered_data(self):
        from validate_nomad_n02_dataset_v02 import validate_dataset

        with tempfile.TemporaryDirectory() as tmp:
            generate_dataset(tmp)
            root = Path(tmp)
            data_path = root / "nomad_n02_v02.jsonl"
            data_path.write_bytes(data_path.read_bytes() + b"{}\\n")
            result = validate_dataset(data_path, root / "manifest.json")
            self.assertFalse(result["valid"])
            self.assertIn("DATA_SHA256_MISMATCH", result["errors"])
            self.assertIn("DATA_BYTE_COUNT_MISMATCH", result["errors"])


if __name__ == "__main__":
    unittest.main()
