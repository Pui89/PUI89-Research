import unittest

from pui89_core.nomad_common_cause import (
    assess_common_cause_faults,
    build_common_cause_fault_scenarios,
)

DOMAINS = {
    "POWER_ASSUMED": ["CAM_FRONT", "CAM_REAR", "PROX_RING"],
    "COMPUTE_ASSUMED": ["CAM_FRONT", "CAM_REAR"],
}


class N02CommonCauseTests(unittest.TestCase):
    def test_declared_shared_power_event_with_multiple_failures(self):
        result = assess_common_cause_faults(
            [{"time_s": 1.0, "sensor_states": {
                "CAM_FRONT": "FAILED", "CAM_REAR": "FAILED", "PROX_RING": "FAILED"}}],
            DOMAINS,
            [{"event_id": "PWR1", "domain": "POWER_ASSUMED", "start_s": 0.5,
              "end_s": 1.5, "cause_label": "SYNTHETIC_POWER_LOSS"}],
        )
        row = result["frames"][0]["dependency_domains"]["POWER_ASSUMED"]
        self.assertEqual(row["state"], "DECLARED_COMMON_CAUSE_EVENT_ACTIVE")
        self.assertEqual(row["cause_status"], "DECLARED_EVENT_ASSOCIATED_NOT_PHYSICALLY_VERIFIED")
        self.assertEqual(result["frames"][0]["root_cause"], "UNKNOWN")

    def test_correlated_pattern_without_event_does_not_claim_root_cause(self):
        result = assess_common_cause_faults(
            [{"time_s": 1.0, "sensor_states": {
                "CAM_FRONT": "DEGRADED", "CAM_REAR": "FAILED", "PROX_RING": "HEALTHY"}}],
            DOMAINS,
        )
        row = result["frames"][0]["dependency_domains"]["COMPUTE_ASSUMED"]
        self.assertEqual(row["state"], "CORRELATED_FAILURE_PATTERN_CAUSE_UNCONFIRMED")
        self.assertEqual(row["cause_status"], "CORRELATION_ONLY_ROOT_CAUSE_UNKNOWN")

    def test_independent_faults_do_not_form_shared_domain_pattern(self):
        result = assess_common_cause_faults(
            [{"time_s": 1.0, "sensor_states": {
                "CAM_FRONT": "FAILED", "CAM_REAR": "HEALTHY",
                "PROX_RING": "FAILED", "AUX_SENSOR": "HEALTHY"}}],
            {"CAMERA_COMPUTE_ASSUMED": ["CAM_FRONT", "CAM_REAR"],
             "PROX_AUX_ASSUMED": ["PROX_RING", "AUX_SENSOR"]},
        )
        self.assertEqual(result["frames"][0]["dependency_domains"]["CAMERA_COMPUTE_ASSUMED"]["state"],
                         "SINGLE_SENSOR_FAULT_IN_SHARED_DOMAIN")
        self.assertEqual(result["frames"][0]["dependency_domains"]["PROX_AUX_ASSUMED"]["state"],
                         "SINGLE_SENSOR_FAULT_IN_SHARED_DOMAIN")

    def test_unknown_telemetry_prevents_conclusion(self):
        result = assess_common_cause_faults(
            [{"time_s": 1.0, "sensor_states": {"CAM_FRONT": "UNKNOWN", "CAM_REAR": "HEALTHY"}}],
            {"COMPUTE_ASSUMED": ["CAM_FRONT", "CAM_REAR"]},
        )
        self.assertEqual(result["frames"][0]["dependency_domains"]["COMPUTE_ASSUMED"]["state"],
                         "INSUFFICIENT_TELEMETRY")

    def test_event_without_observed_failure_is_not_effective_failure(self):
        result = assess_common_cause_faults(
            [{"time_s": 1.0, "sensor_states": {
                "CAM_FRONT": "HEALTHY", "CAM_REAR": "HEALTHY", "PROX_RING": "HEALTHY"}}],
            DOMAINS,
            [{"event_id": "PWR1", "domain": "POWER_ASSUMED", "start_s": 0.5, "end_s": 1.5}],
        )
        self.assertEqual(result["frames"][0]["dependency_domains"]["POWER_ASSUMED"]["state"],
                         "DECLARED_COMMON_CAUSE_EVENT_WITHOUT_MULTI_SENSOR_FAILURE")

    def test_missing_sensor_state_defaults_to_unknown(self):
        result = assess_common_cause_faults(
            [{"time_s": 1.0, "sensor_states": {"CAM_FRONT": "FAILED"}}],
            {"COMPUTE_ASSUMED": ["CAM_FRONT", "CAM_REAR"]},
        )
        row = result["frames"][0]["dependency_domains"]["COMPUTE_ASSUMED"]
        self.assertEqual(row["unknown_sensor_ids"], ["CAM_REAR"])
        self.assertEqual(row["state"], "SINGLE_SENSOR_FAULT_IN_SHARED_DOMAIN")

    def test_rejects_invalid_domains_states_and_events(self):
        with self.assertRaises(ValueError):
            assess_common_cause_faults([{"time_s": 0, "sensor_states": {"A": "HEALTHY"}}],
                                       {"D": ["A"]})
        with self.assertRaises(ValueError):
            assess_common_cause_faults([{"time_s": 0, "sensor_states": {"A": "BROKEN", "B": "HEALTHY"}}],
                                       {"D": ["A", "B"]})
        with self.assertRaises(ValueError):
            assess_common_cause_faults([{"time_s": 0, "sensor_states": {"A": "HEALTHY", "B": "HEALTHY"}}],
                                       {"D": ["A", "B"]},
                                       [{"event_id": "E", "domain": "D", "start_s": 2, "end_s": 1}])

    def test_deterministic_hash(self):
        args = (
            [{"time_s": 1.0, "sensor_states": {"CAM_FRONT": "FAILED", "CAM_REAR": "FAILED"}}],
            {"COMPUTE_ASSUMED": ["CAM_FRONT", "CAM_REAR"]},
        )
        self.assertEqual(assess_common_cause_faults(*args)["scenario_sha256"],
                         assess_common_cause_faults(*args)["scenario_sha256"])

    def test_scenario_suite_covers_expected_fault_families(self):
        result = build_common_cause_fault_scenarios()
        self.assertEqual(set(result["scenarios"]), {
            "shared_power_loss", "thermal_cluster", "independent_faults", "unknown_telemetry"})
        self.assertFalse(result["training_authorized"])
        self.assertFalse(result["physical_validation"])
        independent = result["scenarios"]["independent_faults"]["frames"][0]
        self.assertEqual(independent["dependency_domains"]["CAMERA_COMPUTE_ASSUMED"]["state"],
                         "SINGLE_SENSOR_FAULT_IN_SHARED_DOMAIN")
        self.assertEqual(independent["dependency_domains"]["PROXIMITY_SUBSYSTEM_ASSUMED"]["state"],
                         "SINGLE_SENSOR_FAULT_IN_SHARED_DOMAIN")
        shared = result["scenarios"]["shared_power_loss"]["frames"][1]
        self.assertEqual(shared["dependency_domains"]["SHARED_POWER_DOMAIN_ASSUMED"]["state"],
                         "DECLARED_COMMON_CAUSE_EVENT_ACTIVE")


if __name__ == "__main__":
    unittest.main()
