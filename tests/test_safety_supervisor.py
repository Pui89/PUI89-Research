import unittest

from pui89_core.safety_supervisor import (
    assess_sensor, assess_sensor_set, authorize_action, decide_hazard,
)


class TestSafetySupervisor(unittest.TestCase):
    def test_fresh_in_range_sensor_is_healthy(self):
        result = assess_sensor({"value": 22, "timestamp": 98}, now=100,
                               max_age_seconds=5, minimum=0, maximum=50)
        self.assertEqual(result["status"], "HEALTHY")

    def test_missing_and_stale_inputs_do_not_become_healthy(self):
        self.assertEqual(assess_sensor(None, now=10, max_age_seconds=3)["status"],
                         "UNAVAILABLE")
        self.assertEqual(assess_sensor({"value": 1, "timestamp": 1}, now=10,
                                       max_age_seconds=3)["status"], "DEGRADED")

    def test_out_of_range_and_invalid_time_are_flagged(self):
        self.assertEqual(assess_sensor({"value": 99, "timestamp": 10}, now=10,
                                       max_age_seconds=3, maximum=50)["status"],
                         "DEGRADED")
        self.assertEqual(assess_sensor({"value": 1, "timestamp": 11}, now=10,
                                       max_age_seconds=3)["status"], "UNKNOWN")

    def test_hazard_decision_is_unknown_without_healthy_evidence_source(self):
        result = decide_hazard(hazard_supported=False, source_sensor_ids=["cam"],
                               sensor_health={"cam": {"status": "DEGRADED"}})
        self.assertEqual(result["decision"], "UNKNOWN")
        self.assertFalse(result["is_safety_guarantee"])

    def test_three_way_decision(self):
        health = {"cam": {"status": "HEALTHY"}, "mic": {"status": "HEALTHY"}}
        self.assertEqual(decide_hazard(hazard_supported=True, source_sensor_ids=["cam"],
                                       sensor_health=health)["decision"], "HAZARD_SUPPORTED")
        self.assertEqual(decide_hazard(hazard_supported=False, source_sensor_ids=["cam", "mic"],
                                       sensor_health=health, minimum_healthy_sources=2)["decision"],
                         "NO_HAZARD_SUPPORTED")
        self.assertEqual(decide_hazard(hazard_supported=None, source_sensor_ids=["cam"],
                                       sensor_health=health)["decision"], "UNKNOWN")

    def test_unknown_blocks_actuation_but_allows_notification(self):
        self.assertEqual(authorize_action(proposed_action="unlock_door", decision="UNKNOWN")["status"],
                         "BLOCKED")
        self.assertEqual(authorize_action(proposed_action="notify", decision="UNKNOWN")["status"],
                         "ALLOWED")

    def test_actuation_never_emits_hardware_command(self):
        result = authorize_action(proposed_action="close_valve", decision="HAZARD_SUPPORTED",
                                  actuator_enable=True, manual_confirmation=True)
        self.assertEqual(result["status"], "REQUIRES_EXTERNAL_VERIFIED_INTERLOCK")
        self.assertFalse(result["actuator_command"])


if __name__ == "__main__":
    unittest.main()
