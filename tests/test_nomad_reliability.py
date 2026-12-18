import unittest

from pui89_core.nomad_reliability import assess_n02_evidence_reliability

TEST_OBJECT = ({
    "object_id": "TEST_TARGET",
    "x_m": 1.0,
    "y_m": 0.0,
    "vx_mps": 0.0,
    "vy_mps": 0.0,
},)


class N02EvidenceReliabilityTests(unittest.TestCase):
    def test_health_defaults_to_unknown_and_no_measurements_means_not_assessed(self):
        result = assess_n02_evidence_reliability()
        item = result["frames"][0]["objects"][0]["sensor_evidence_reliability"]
        self.assertEqual(item["state"], "INSUFFICIENT_EVIDENCE")
        self.assertEqual(item["cross_sensor_consistency"]["state"],
                         "NOT_ASSESSED_INSUFFICIENT_INDEPENDENT_MEASUREMENTS")
        self.assertTrue(all(v["input_checks"]["health"] == "UNKNOWN"
                            for v in item["per_sensor"].values()))

    def test_disagreement_is_reported_but_never_converted_to_hazard(self):
        result = assess_n02_evidence_reliability(
            sensor_health_states={"CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY",
                                  "PROX_RING": "HEALTHY"},
            cross_sensor_positions_m={"CAM_FRONT": [2.0, 0.0],
                                      "CAM_REAR": [4.0, 0.0],
                                      "PROX_RING": [3.0, 0.0]},
            disagreement_threshold_m=0.5,
            objects=TEST_OBJECT,
        )
        for frame in result["frames"]:
            obj = frame["objects"][0]
            self.assertEqual(obj["sensor_evidence_reliability"]["state"],
                             "SENSOR_EVIDENCE_CONFLICT")
            self.assertEqual(obj["detection_decision"], "UNKNOWN")
            self.assertEqual(obj["risk_assessment"], "UNKNOWN")

    def test_two_eligible_sensors_with_conflicting_positions_raise_conflict(self):
        result = assess_n02_evidence_reliability(
            sensor_health_states={"CAM_FRONT": "HEALTHY", "PROX_RING": "HEALTHY"},
            cross_sensor_positions_m={"CAM_FRONT": [2.0, 0.0], "PROX_RING": [3.0, 0.0]},
            disagreement_threshold_m=0.25,
            objects=TEST_OBJECT,
        )
        obj = result["frames"][0]["objects"][0]
        self.assertEqual(obj["sensor_evidence_reliability"]["state"], "SENSOR_EVIDENCE_CONFLICT")
        self.assertEqual(obj["sensor_evidence_reliability"]["cross_sensor_consistency"]["state"],
                         "DISAGREEMENT_DETECTED")
        self.assertEqual(obj["risk_assessment"], "UNKNOWN")

    def test_agreement_is_only_within_threshold_not_ground_truth(self):
        result = assess_n02_evidence_reliability(
            sensor_health_states={"CAM_FRONT": "HEALTHY", "PROX_RING": "HEALTHY"},
            cross_sensor_positions_m={"CAM_FRONT": [2.0, 0.0], "PROX_RING": [2.1, 0.0]},
            disagreement_threshold_m=0.25,
            objects=TEST_OBJECT,
        )
        obj = result["frames"][0]["objects"][0]
        self.assertEqual(obj["sensor_evidence_reliability"]["state"],
                         "MULTI_SENSOR_EVIDENCE_WITHIN_CONFIGURED_TOLERANCE")
        self.assertEqual(obj["detection_decision"], "UNKNOWN")
        self.assertIn("NOT_GROUND_TRUTH",
                      obj["sensor_evidence_reliability"]["cross_sensor_consistency"]["interpretation"])

    def test_dropout_or_bad_clock_excludes_sensor(self):
        result = assess_n02_evidence_reliability(
            duration_s=1.0, time_step_s=0.5,
            dropout_intervals={"CAM_FRONT": ({"start_s": 0.0, "end_s": 2.0},)},
            clock_models={"PROX_RING": {"offset_s": 1.0, "drift_ppm": 0.0}},
            sensor_health_states={"CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY",
                                  "PROX_RING": "HEALTHY"},
            cross_sensor_positions_m={"CAM_FRONT": [2.0, 0.0],
                                      "CAM_REAR": [2.0, 0.0],
                                      "PROX_RING": [2.0, 0.0]},
            objects=TEST_OBJECT,
        )
        obj = result["frames"][1]["objects"][0]
        self.assertFalse(obj["sensor_evidence_reliability"]["per_sensor"]["CAM_FRONT"]
                         ["eligible_for_supplied_measurement_comparison"])
        self.assertFalse(obj["sensor_evidence_reliability"]["per_sensor"]["PROX_RING"]
                         ["eligible_for_supplied_measurement_comparison"])

    def test_invalid_health_and_measurement_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            assess_n02_evidence_reliability(sensor_health_states={"CAM_FRONT": "MAYBE"})
        with self.assertRaises(ValueError):
            assess_n02_evidence_reliability(cross_sensor_positions_m={"CAM_FRONT": [float("nan"), 0.0]})
        with self.assertRaises(ValueError):
            assess_n02_evidence_reliability(disagreement_threshold_m=-0.1)

    def test_output_hash_is_deterministic(self):
        args = {
            "sensor_health_states": {"CAM_FRONT": "HEALTHY", "PROX_RING": "HEALTHY"},
            "cross_sensor_positions_m": {"CAM_FRONT": [2.0, 0.0], "PROX_RING": [2.1, 0.0]},
            "objects": TEST_OBJECT,
        }
        a = assess_n02_evidence_reliability(**args)
        b = assess_n02_evidence_reliability(**args)
        self.assertEqual(a["scenario_sha256"], b["scenario_sha256"])


    def test_common_cause_assessment_is_integrated_without_changing_unknown_risk(self):
        result = assess_n02_evidence_reliability(
            dependency_domains={"POWER_ASSUMED": ["CAM_FRONT", "CAM_REAR", "PROX_RING"]},
            sensor_fault_samples=[{"time_s": 1.0, "sensor_states": {
                "CAM_FRONT": "FAILED", "CAM_REAR": "FAILED", "PROX_RING": "HEALTHY"}}],
            common_cause_events=[{"event_id": "PWR1", "domain": "POWER_ASSUMED",
                                  "start_s": 0.5, "end_s": 1.5}],
        )
        self.assertEqual(
            result["common_cause_fault_assessment"]["frames"][0]["dependency_domains"]["POWER_ASSUMED"]["state"],
            "DECLARED_COMMON_CAUSE_EVENT_ACTIVE",
        )
        self.assertTrue(all(obj["risk_assessment"] == "UNKNOWN"
                            for frame in result["frames"] for obj in frame["objects"]))


if __name__ == "__main__":
    unittest.main()
