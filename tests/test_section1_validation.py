import unittest

from pui89_core.section1_validation import (
    audit_ground_truth_invariance,
    run_robustness_sweep,
    run_sensor_availability_ablation,
    run_section1_validation_suite,
)


class Section1ValidationTests(unittest.TestCase):
    def test_ground_truth_is_invariant_to_noise_and_dropout(self):
        result = audit_ground_truth_invariance(
            samples=8, seed=17, stressed_noise_scale=5.0,
            stressed_dropout_rate=1.0)
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["topics_checked"], 12)
        self.assertEqual(result["failures"], [])

    def test_robustness_grid_covers_all_conditions_and_topics(self):
        result = run_robustness_sweep(
            samples=4, noise_scales=(0.0, 2.0),
            dropout_rates=(0.0, 0.5), max_workers=12)
        self.assertEqual(result["condition_count"], 4)
        self.assertTrue(all(c["audit_status"] == "PASS" for c in result["conditions"]))
        self.assertEqual(set(result["conditions"][0]["candidate_metrics"]), {
            "C01", "C02", "S01", "S02", "H01", "H02",
            "N01", "N02", "V01", "V02", "M01", "M02",
        })

    def test_availability_ablation_does_not_claim_model_performance(self):
        result = run_sensor_availability_ablation(
            samples=5, seed=22, dropout_rate=1.0)
        self.assertEqual(result["audit_status"], "PASS")
        self.assertIn("availability-only", result["interpretation"].lower())
        self.assertEqual(result["results"]["H01"]["candidate_modalities"]["WIFI_CSI"]["available_records"], 0)

    def test_complete_validation_suite_keeps_training_unauthorized(self):
        result = run_section1_validation_suite(samples=3, seed=9, max_workers=12)
        self.assertEqual(result["status"], "PASS")
        self.assertFalse(result["training_authorized"])
        self.assertFalse(result["hardware_adoption_authorized"])

    def test_invalid_sweep_parameters_rejected(self):
        with self.assertRaises(ValueError):
            run_robustness_sweep(noise_scales=(1.0, 1.0))
        with self.assertRaises(ValueError):
            run_sensor_availability_ablation(dropout_rate=1.1)


if __name__ == "__main__":
    unittest.main()
