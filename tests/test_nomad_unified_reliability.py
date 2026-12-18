import unittest
from pui89_core.nomad_unified_reliability import assess_n02_unified_reliability

HEALTHY = {"CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}
DOMAINS = {"SHARED_POWER_ASSUMED": ["CAM_FRONT", "CAM_REAR", "PROX_RING"]}

class N02UnifiedReliabilityTests(unittest.TestCase):
    def test_unknown_without_health_reports(self):
        result = assess_n02_unified_reliability(
            sensor_health_samples=[{"time_s": 0.0, "sensor_states": {}}],
            duration_s=0.5, time_step_s=0.5)
        self.assertEqual(result["frames"][0]["unified_reliability"]["state"], "INSUFFICIENT_HEALTH_EVIDENCE")
        self.assertEqual(result["frames"][0]["scene_risk_assessment"], "UNKNOWN")

    def test_recovery_requires_consecutive_healthy_samples_and_manual_confirmation(self):
        samples = [
            {"time_s": 0.0, "sensor_states": {"CAM_FRONT": "FAILED", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}},
            {"time_s": 0.5, "sensor_states": HEALTHY},
            {"time_s": 1.0, "sensor_states": HEALTHY},
            {"time_s": 1.5, "sensor_states": HEALTHY},
        ]
        result = assess_n02_unified_reliability(sensor_health_samples=samples,
            recovery_min_healthy_samples=3, duration_s=1.5, time_step_s=0.5)
        front = result["frames"][-1]["unified_reliability"]["per_sensor"]["CAM_FRONT"]
        self.assertEqual(front["recovery_state"], "RECOVERY_CRITERIA_MET_MANUAL_CONFIRMATION_REQUIRED")
        self.assertTrue(result["unified_reliability_policy"]["recovery_is_not_automatic_reactivation"])

    def test_common_cause_pattern_is_integrated(self):
        samples = [
            {"time_s": 0.0, "sensor_states": HEALTHY},
            {"time_s": 0.5, "sensor_states": {"CAM_FRONT": "FAILED", "CAM_REAR": "FAILED", "PROX_RING": "HEALTHY"}},
        ]
        result = assess_n02_unified_reliability(sensor_health_samples=samples,
            dependency_domains=DOMAINS, duration_s=0.5, time_step_s=0.5)
        self.assertEqual(result["frames"][-1]["unified_reliability"]["state"],
                         "COMMON_CAUSE_OR_CORRELATED_FAULT_PATTERN")
        self.assertEqual(result["frames"][-1]["unified_reliability"]["risk_assessment"], "UNKNOWN")

    def test_disagreement_never_becomes_hazard(self):
        result = assess_n02_unified_reliability(
            sensor_health_samples=[{"time_s": 0.0, "sensor_states": HEALTHY}],
            cross_sensor_positions_m={"CAM_FRONT": [2.0, 0.0], "CAM_REAR": [4.0, 0.0], "PROX_RING": [3.0, 0.0]},
            disagreement_threshold_m=0.1, duration_s=0.5, time_step_s=0.5,
            objects=({"object_id": "NEAR_TARGET", "x_m": 1.0, "y_m": 0.0,
                      "vx_mps": 0.0, "vy_mps": 0.0},))
        self.assertEqual(result["frames"][0]["unified_reliability"]["state"], "CROSS_SENSOR_EVIDENCE_CONFLICT")
        self.assertEqual(result["frames"][0]["unified_reliability"]["detection_decision"], "UNKNOWN")

    def test_recovery_blocked_by_invalid_clock(self):
        samples = [
            {"time_s": 0.0, "sensor_states": {"CAM_FRONT": "FAILED", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}},
            {"time_s": 0.5, "sensor_states": HEALTHY},
            {"time_s": 1.0, "sensor_states": HEALTHY},
            {"time_s": 1.5, "sensor_states": HEALTHY},
        ]
        result = assess_n02_unified_reliability(sensor_health_samples=samples,
            recovery_min_healthy_samples=3,
            clock_models={"CAM_FRONT": {"offset_s": 10.0, "drift_ppm": 0.0}},
            duration_s=1.5, time_step_s=0.5)
        self.assertEqual(result["frames"][-1]["unified_reliability"]["per_sensor"]["CAM_FRONT"]["recovery_state"],
                         "RECOVERY_BLOCKED_BY_AVAILABILITY_OR_CLOCK")

    def test_invalid_health_and_common_cause_arguments_rejected(self):
        with self.assertRaises(ValueError):
            assess_n02_unified_reliability(sensor_health_samples=[{"time_s": 0, "sensor_states": {"CAM_FRONT": "BROKEN"}}])
        with self.assertRaises(ValueError):
            assess_n02_unified_reliability(sensor_health_samples=[{"time_s": 0, "sensor_states": HEALTHY}],
                common_cause_events=[{"event_id": "E", "domain": "X", "start_s": 0, "end_s": 1}])

    def test_deterministic_hash(self):
        args = {"sensor_health_samples": [{"time_s": 0.0, "sensor_states": HEALTHY}],
                "duration_s": 0.5, "time_step_s": 0.5}
        self.assertEqual(assess_n02_unified_reliability(**args)["scenario_sha256"],
                         assess_n02_unified_reliability(**args)["scenario_sha256"])


    def test_stale_health_telemetry_becomes_unknown(self):
        result = assess_n02_unified_reliability(
            sensor_health_samples=[{"time_s": 0.0, "sensor_states": HEALTHY}],
            max_health_sample_age_s=0.1, duration_s=1.0, time_step_s=0.5)
        frame = result["frames"][-1]
        self.assertEqual(frame["unified_reliability"]["state"], "INSUFFICIENT_HEALTH_EVIDENCE")
        self.assertTrue(all(item["reported_health"] == "UNKNOWN"
                            for item in frame["unified_reliability"]["per_sensor"].values()))

    def test_failed_sensor_is_excluded_from_time_varying_position_comparison(self):
        result = assess_n02_unified_reliability(
            sensor_health_samples=[{"time_s": 0.0, "sensor_states": {
                "CAM_FRONT": "FAILED", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}}],
            cross_sensor_positions_m={"CAM_FRONT": [1.0, 0.0],
                                      "CAM_REAR": [3.0, 0.0],
                                      "PROX_RING": [3.1, 0.0]},
            duration_s=0.5, time_step_s=0.5)
        obj = result["frames"][0]["objects"][0]
        self.assertNotIn("CAM_FRONT",
                         obj["sensor_evidence_reliability"]["cross_sensor_consistency"]["measurement_sensor_ids"])
        self.assertEqual(obj["risk_assessment"], "UNKNOWN")


    def test_dropout_and_clock_faults_surface_in_unified_state(self):
        dropout = assess_n02_unified_reliability(
            sensor_health_samples=[{"time_s": 0.0, "sensor_states": HEALTHY},
                                   {"time_s": 0.5, "sensor_states": HEALTHY}],
            dropout_intervals={"CAM_FRONT": ({"start_s": 0.5, "end_s": 1.0},)},
            duration_s=0.5, time_step_s=0.5)
        self.assertEqual(dropout["frames"][-1]["unified_reliability"]["state"],
                         "TEMPORAL_AVAILABILITY_OR_CLOCK_DEGRADED")
        clock = assess_n02_unified_reliability(
            sensor_health_samples=[{"time_s": 0.0, "sensor_states": HEALTHY}],
            clock_models={"CAM_FRONT": {"offset_s": 1.0, "drift_ppm": 0.0}},
            duration_s=0.5, time_step_s=0.5)
        self.assertEqual(clock["frames"][-1]["unified_reliability"]["state"],
                         "TEMPORAL_AVAILABILITY_OR_CLOCK_DEGRADED")

    def test_camera_privacy_loss_does_not_claim_geometric_observability(self):
        result = assess_n02_unified_reliability(
            scenario="camera_shutter_closed",
            sensor_health_samples=[{"time_s": 0.0, "sensor_states": HEALTHY}],
            duration_s=0.5, time_step_s=0.5)
        self.assertEqual(result["frames"][-1]["unified_reliability"]["state"],
                         "GEOMETRIC_OBSERVABILITY_NOT_ESTABLISHED")
        self.assertEqual(result["frames"][-1]["scene_risk_assessment"], "UNKNOWN")

if __name__ == "__main__":
    unittest.main()
