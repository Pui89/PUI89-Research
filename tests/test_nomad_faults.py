import unittest

from pui89_core.nomad_faults import simulate_fault_aware_temporal_observability


class FaultAwareTemporalTests(unittest.TestCase):
    def test_dropout_removes_sensor_from_contributors(self):
        result = simulate_fault_aware_temporal_observability(
            duration_s=1.0, time_step_s=0.5,
            dropout_intervals={"CAM_FRONT": ({"start_s": 0.0, "end_s": 2.0},)},
            moving_occluders=() if False else None,
        )
        row = result["frames"][1]["objects"][0]["per_sensor_temporal_observability"]["CAM_FRONT"]
        self.assertEqual(row["sensor_availability"], "DROPPED_OUT")
        self.assertFalse(row["usable_geometric_opportunity"])
        self.assertNotIn("CAM_FRONT", result["frames"][1]["objects"][0]["contributing_sensor_ids_within_latency_budget"])

    def test_clock_offset_can_make_timestamp_invalid(self):
        result = simulate_fault_aware_temporal_observability(
            duration_s=1.0, time_step_s=0.5,
            clock_models={"CAM_FRONT": {"offset_s": 0.5, "drift_ppm": 0.0}},
            future_timestamp_tolerance_s=0.02,
        )
        row = result["frames"][0]["objects"][0]["per_sensor_temporal_observability"]["CAM_FRONT"]
        self.assertEqual(row["timestamp_integrity"], "CLOCK_AHEAD_INVALID")
        self.assertFalse(row["usable_geometric_opportunity"])

    def test_clock_drift_is_applied_to_reported_timestamp(self):
        result = simulate_fault_aware_temporal_observability(
            duration_s=2.0, time_step_s=1.0,
            clock_models={"CAM_FRONT": {"offset_s": 0.0, "drift_ppm": 100000.0}},
        )
        row = result["frames"][-1]["objects"][0]["per_sensor_temporal_observability"]["CAM_FRONT"]
        self.assertAlmostEqual(row["sensor_reported_timestamp_s"], 1.8)
        self.assertAlmostEqual(row["apparent_timestamp_age_s"], 0.2)

    def test_missing_sensor_fault_evidence_keeps_decisions_unknown(self):
        result = simulate_fault_aware_temporal_observability(
            dropout_intervals={"CAM_FRONT": ({"start_s": 0.0, "end_s": 4.0},),
                               "CAM_REAR": ({"start_s": 0.0, "end_s": 4.0},),
                               "PROX_RING": ({"start_s": 0.0, "end_s": 4.0},)}
        )
        for frame in result["frames"]:
            self.assertEqual(frame["scene_risk_assessment"], "UNKNOWN")
            for obj in frame["objects"]:
                self.assertEqual(obj["detection_decision"], "UNKNOWN")
                self.assertEqual(obj["risk_assessment"], "UNKNOWN")
                self.assertEqual(obj["contributing_sensor_ids_within_latency_budget"], [])

    def test_invalid_dropout_and_clock_values_are_rejected(self):
        with self.assertRaises(ValueError):
            simulate_fault_aware_temporal_observability(
                dropout_intervals={"CAM_FRONT": ({"start_s": 2.0, "end_s": 1.0},)}
            )
        with self.assertRaises(ValueError):
            simulate_fault_aware_temporal_observability(
                clock_models={"CAM_FRONT": {"drift_ppm": float("nan")}}
            )
        with self.assertRaises(ValueError):
            simulate_fault_aware_temporal_observability(future_timestamp_tolerance_s=-0.1)

    def test_output_is_deterministic_and_hash_changes_with_faults(self):
        a = simulate_fault_aware_temporal_observability()
        b = simulate_fault_aware_temporal_observability()
        c = simulate_fault_aware_temporal_observability(
            dropout_intervals={"CAM_FRONT": ({"start_s": 0.0, "end_s": 1.0},)}
        )
        self.assertEqual(a["scenario_sha256"], b["scenario_sha256"])
        self.assertNotEqual(a["scenario_sha256"], c["scenario_sha256"])


if __name__ == "__main__":
    unittest.main()
