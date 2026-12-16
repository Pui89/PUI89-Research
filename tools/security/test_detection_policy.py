import unittest

from detection_policy import DetectionRule, evaluate_events, load_rules


RULES = [
    {
        "rule_id": "SERVICE.DOWN",
        "event_type": "service_status",
        "expected_value": "stopped",
        "severity": "HIGH",
        "description": "A monitored service reports stopped; human review required.",
    }
]


class DetectionPolicyTests(unittest.TestCase):
    def test_exact_match_creates_review_only_finding(self):
        result = evaluate_events(
            [{"asset_id": "lab-1", "event_type": "service_status", "value": "stopped"}],
            load_rules(RULES),
            authorized_asset_id="lab-1",
        )
        self.assertEqual(result["status"], "REVIEW_REQUIRED")
        self.assertEqual(result["findings"][0]["severity"], "HIGH")
        self.assertEqual(result["findings"][0]["automated_action"], "NONE")

    def test_nonmatching_value_is_unknown_not_safe(self):
        result = evaluate_events(
            [{"asset_id": "lab-1", "event_type": "service_status", "value": "running"}],
            load_rules(RULES),
            authorized_asset_id="lab-1",
        )
        self.assertEqual(result["status"], "INCOMPLETE")
        self.assertEqual(result["findings"], [])

    def test_wrong_asset_is_not_evaluated(self):
        result = evaluate_events(
            [{"asset_id": "other", "event_type": "service_status", "value": "stopped"}],
            load_rules(RULES),
            authorized_asset_id="lab-1",
        )
        self.assertEqual(result["findings"], [])
        self.assertIn("asset mismatch", result["unknowns"][0]["reason"])

    def test_missing_asset_fails_closed(self):
        result = evaluate_events([], [], authorized_asset_id="")
        self.assertEqual(result["status"], "DENIED")

    def test_unknown_severity_rejected(self):
        bad = dict(RULES[0], severity="URGENT")
        with self.assertRaises(ValueError):
            load_rules([bad])

    def test_extra_rule_field_rejected(self):
        bad = dict(RULES[0], command="shutdown")
        with self.assertRaises(ValueError):
            load_rules([bad])

    def test_duplicate_rule_id_rejected(self):
        with self.assertRaises(ValueError):
            load_rules(RULES + RULES)

    def test_malformed_rule_id_rejected(self):
        bad = dict(RULES[0], rule_id="../execute")
        with self.assertRaises(ValueError):
            DetectionRule.from_dict(bad)

    def test_empty_rule_set_does_not_claim_safety(self):
        result = evaluate_events(
            [{"asset_id": "lab-1", "event_type": "x", "value": "y"}],
            [],
            authorized_asset_id="lab-1",
        )
        self.assertEqual(result["status"], "INCOMPLETE")


if __name__ == "__main__":
    unittest.main()
