import unittest

from research_tools.robot_simulation_contract import (
    build_default_scenarios,
    derive_synthetic_rule_label,
    validate_scenario,
)


class RobotSimulationContractTests(unittest.TestCase):
    def test_default_scenarios_are_valid(self):
        for scenario in build_default_scenarios():
            self.assertEqual(validate_scenario(scenario), [])

    def test_sensor_dropout_produces_unknown(self):
        scenario = build_default_scenarios()[-1]
        self.assertEqual(derive_synthetic_rule_label(scenario), "unknown")

    def test_steep_low_grip_is_high_risk(self):
        scenario = build_default_scenarios()[2]
        self.assertEqual(derive_synthetic_rule_label(scenario), "synthetic_high_risk")

    def test_invalid_dropout_is_rejected(self):
        scenario = build_default_scenarios()[0]
        scenario["sensor_dropout_fraction"] = 1.1
        self.assertTrue(any("sensor_dropout_fraction" in error for error in validate_scenario(scenario)))

    def test_prediction_cannot_be_label_provenance(self):
        scenario = build_default_scenarios()[0]
        scenario["label_source"] = "ai_prediction"
        self.assertIn("invalid:label_source", validate_scenario(scenario))

    def test_label_requires_provenance(self):
        scenario = build_default_scenarios()[0]
        scenario["label_source"] = None
        self.assertIn("label_requires_permitted_provenance", validate_scenario(scenario))


if __name__ == "__main__":
    unittest.main()
