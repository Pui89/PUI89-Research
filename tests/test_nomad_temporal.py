import unittest

from pui89_core.nomad_temporal import simulate_temporal_observability


class TemporalObservabilityTests(unittest.TestCase):
    def test_is_deterministic_and_keeps_decisions_unknown(self):
        a = simulate_temporal_observability()
        b = simulate_temporal_observability()
        self.assertEqual(a["scenario_sha256"], b["scenario_sha256"])
        self.assertTrue(all(o["detection_decision"] == "UNKNOWN"
                            and o["risk_assessment"] == "UNKNOWN"
                            for f in a["frames"] for o in f["objects"]))

    def test_timestamp_age_and_latency_gate_are_explicit(self):
        result = simulate_temporal_observability(
            duration_s=1.0, time_step_s=0.5,
            sensor_latency_s={"CAM_FRONT": 0.5},
            max_latency_s=0.25,
            moving_occluders=(),
        )
        first = result["frames"][0]["objects"][0]["per_sensor_temporal_observability"]["CAM_FRONT"]
        later = result["frames"][-1]["objects"][0]["per_sensor_temporal_observability"]["CAM_FRONT"]
        self.assertEqual(first["timestamp_age_s"], 0.0)
        self.assertEqual(later["timestamp_age_s"], 0.5)
        self.assertEqual(later["timestamp_state"], "STALE")
        self.assertFalse(later["usable_geometric_opportunity"])

    def test_moving_occluder_changes_geometric_reason_over_time(self):
        result = simulate_temporal_observability(
            duration_s=2.0, time_step_s=0.5,
            objects=({"object_id": "TARGET", "x_m": 3.0, "y_m": 0.0,
                      "vx_mps": 0.0, "vy_mps": 0.0},),
            moving_occluders=({"occluder_id": "SLIDING_BLOCK", "x_m": 1.5,
                               "y_m": -1.0, "vx_mps": 0.0, "vy_mps": 0.5,
                               "radius_m": 0.3},),
        )
        states = [f["objects"][0]["per_sensor_temporal_observability"]["CAM_FRONT"]["geometry_at_capture"]
                  for f in result["frames"]]
        self.assertIn("OCCLUDED", states)
        self.assertIn("GEOMETRICALLY_COVERS_POINT", states)

    def test_camera_shutter_removes_camera_opportunity(self):
        result = simulate_temporal_observability(
            scenario="camera_shutter_closed", moving_occluders=())
        for frame in result["frames"]:
            row = frame["objects"][0]
            self.assertNotIn("CAM_FRONT", row["contributing_sensor_ids_within_latency_budget"])
            self.assertNotIn("CAM_REAR", row["contributing_sensor_ids_within_latency_budget"])

    def test_invalid_latency_is_rejected(self):
        with self.assertRaises(ValueError):
            simulate_temporal_observability(sensor_latency_s={"CAM_FRONT": -0.1})
        with self.assertRaises(ValueError):
            simulate_temporal_observability(max_latency_s=-1)


if __name__ == "__main__":
    unittest.main()
