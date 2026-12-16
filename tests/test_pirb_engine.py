import unittest

from pui89_core.pirb import evaluate_pirb


class TestPIRBEngine(unittest.TestCase):
    def test_all_seven_dimensions_compute_without_pass_claim(self):
        payload = {
            "run_id": "unit-test-001", "topic": "C01",
            "records": [
                {"record_id": "a", "ground_truth": "ripe", "prediction": "ripe",
                 "confidence": 0.9, "probabilities": {"ripe": 0.9, "green": 0.1}},
                {"record_id": "b", "ground_truth": "green", "prediction": "ripe",
                 "confidence": 0.8, "probabilities": {"ripe": 0.8, "green": 0.2},
                 "fault_injected": True, "fault_detected": True},
                {"record_id": "c", "ground_truth": None, "prediction": None,
                 "abstain": True, "is_ood": True, "ood_score": 0.95},
                {"record_id": "d", "ground_truth": "green", "prediction": "green",
                 "confidence": 0.85, "probabilities": {"ripe": 0.1, "green": 0.9},
                 "is_ood": False, "ood_score": 0.1, "recovery_eligible": True,
                 "recovery_success": True}
            ],
            "physical_checks": [
                {"valid": True, "violated": False, "violation_magnitude": 0},
                {"valid": True, "violated": True, "violation_magnitude": 0.2}
            ],
            "counterfactual_pairs": [
                {"base_output": 0.2, "counterfactual_output": 0.5,
                 "expected_delta": 0.3, "intervention_delta": 1.0,
                 "expected_monotonic_direction": "increasing"}
            ]
        }
        result = evaluate_pirb(payload)
        self.assertEqual(result["status"], "METRICS_COMPUTED_NOT_VALIDATED")
        self.assertFalse(result["pass_declared"])
        self.assertEqual(set(result["dimensions"]), {f"P{i}" for i in range(1, 8)})
        self.assertAlmostEqual(result["dimensions"]["P1"]["accuracy"], 2 / 3)
        self.assertAlmostEqual(result["dimensions"]["P2"]["violation_rate"], 0.5)
        self.assertAlmostEqual(result["dimensions"]["P3"]["mean_counterfactual_error"], 0.0)
        self.assertEqual(result["dimensions"]["P5"]["fault_detection_rate"], 1.0)
        self.assertEqual(result["dimensions"]["P6"]["ood_auroc"], 1.0)
        self.assertEqual(result["dimensions"]["P7"]["recovery_success_rate"], 1.0)

    def test_duplicate_record_ids_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_pirb({"records": [{"record_id": "x"}, {"record_id": "x"}]})

    def test_empty_evidence_does_not_pass(self):
        result = evaluate_pirb({"records": []})
        self.assertEqual(result["status"], "METRICS_COMPUTED_NOT_VALIDATED")
        self.assertIsNone(result["dimensions"]["P1"]["accuracy"])
        self.assertFalse(result["pass_declared"])

    def test_invalid_confidence_rejected(self):
        with self.assertRaises(ValueError):
            evaluate_pirb({"records": [{"record_id": "x", "ground_truth": "a",
                                        "prediction": "a", "confidence": 1.2}]})


    def test_iou_fault_degradation_and_domain_metrics(self):
        payload = {
            "records": [
                {"record_id": "r1", "ground_truth": "x", "prediction": "x", "domain": "indoor"},
                {"record_id": "r2", "ground_truth": "y", "prediction": "x", "domain": "outdoor"}
            ],
            "segmentation_pairs": [
                {"ground_truth_mask": [1, 1, 0, 0], "prediction_mask": [1, 0, 1, 0]}
            ],
            "fault_performance": {"nominal_metric": 0.9, "faulty_metric": 0.6, "direction": "higher"}
        }
        result = evaluate_pirb(payload)
        self.assertAlmostEqual(result["dimensions"]["P1"]["segmentation"]["iou"], 1 / 3)
        self.assertAlmostEqual(result["dimensions"]["P5"]["performance_degradation"], 1 / 3)
        self.assertEqual(result["dimensions"]["P6"]["cross_domain_accuracy"],
                         {"indoor": 1.0, "outdoor": 0.0})

    def test_ood_auc_needs_both_classes(self):
        result = evaluate_pirb({"records": [{"record_id": "x", "is_ood": True, "ood_score": 0.8}]})
        self.assertIsNone(result["dimensions"]["P6"]["ood_auroc"])


if __name__ == "__main__":
    unittest.main()
