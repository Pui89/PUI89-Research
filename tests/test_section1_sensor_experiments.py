import unittest
from pui89_core.section1_sensor_experiments import (
    TOPIC_CANDIDATES, analyze_experiment_portfolio, audit_experiment_portfolio,
    generate_topic_experiment, run_portfolio_experiments,
)

class Section1SensorExperimentTests(unittest.TestCase):
    def test_all_six_products_and_twelve_topics_are_covered(self):
        result = run_portfolio_experiments(samples=5, seed=42)
        self.assertEqual(result["product_count"], 6)
        self.assertEqual(result["topic_count"], 12)
        self.assertEqual(result["workstream_count"], 72)
        self.assertEqual(audit_experiment_portfolio(result)["status"], "PASS")

    def test_deterministic_reproducibility(self):
        a = generate_topic_experiment("H01", samples=8, seed=123)
        b = generate_topic_experiment("H01", samples=8, seed=123)
        self.assertEqual(a["sha256"], b["sha256"])
        self.assertEqual(a["records"], b["records"])

    def test_candidate_coverage_matches_review_matrix(self):
        self.assertIn("WIFI_CSI", TOPIC_CANDIDATES["H01"])
        self.assertIn("CAPACITIVE", TOPIC_CANDIDATES["H02"])
        self.assertIn("FMCW_MMWAVE_RADAR", TOPIC_CANDIDATES["V01"])
        self.assertIn("RFID_NFC", TOPIC_CANDIDATES["N01"])
        self.assertEqual(TOPIC_CANDIDATES["C01"], ())
        self.assertEqual(TOPIC_CANDIDATES["N02"], ())

    def test_sensor_dropout_is_explicit_and_does_not_erase_ground_truth(self):
        result = generate_topic_experiment("H01", samples=20, seed=9, dropout_rate=1.0)
        for row in result["records"]:
            self.assertTrue(all(not x["valid"] for x in row["signals"].values()))
            self.assertEqual(row["ground_truth"]["status"], "KNOWN")

    def test_zero_human_labeling_and_no_pseudo_labels(self):
        result = run_portfolio_experiments(samples=2)
        for exp in result["topics"].values():
            self.assertFalse(exp["human_annotation"])
            self.assertFalse(exp["manual_label_correction"])
            self.assertFalse(exp["ai_pseudo_labels"])
            self.assertFalse(exp["training_authorized"])

    def test_analysis_reports_proxy_metrics_without_claiming_validation(self):
        result = run_portfolio_experiments(samples=30, seed=77)
        analysis = analyze_experiment_portfolio(result)
        self.assertEqual(analysis["topic_count"], 12)
        self.assertEqual(analysis["decision"], "NO_SENSOR_ADOPTION_AUTHORIZED")
        self.assertEqual(analysis["analysis"]["H01"]["candidate_modalities"]["WIFI_CSI"]["status"],
                         "PROXY_RULE_EVALUATED")
        self.assertIn("not calibrated", " ".join(analysis["limitations"]).lower())
        self.assertEqual(analysis["analysis"]["V02"]["candidate_modalities"]["FMCW_MMWAVE_RADAR"]["status"],
                         "PROXY_RULE_EVALUATED")
        self.assertIn("mae", analysis["analysis"]["N01"]["candidate_modalities"]["UWB"])
        self.assertIn("mae", analysis["analysis"]["M01"]["candidate_modalities"]["FMCW_MMWAVE_RADAR"])

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            generate_topic_experiment("BAD")
        with self.assertRaises(ValueError):
            generate_topic_experiment("H01", dropout_rate=1.5)
        with self.assertRaises(ValueError):
            generate_topic_experiment("H01", noise_scale=float("nan"))

if __name__ == "__main__":
    unittest.main()
