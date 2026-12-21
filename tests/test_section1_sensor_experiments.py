import unittest

from pui89_core.multimodal_synthetic import SENSOR_CHANNELS, TOPIC_PRODUCTS
from pui89_core.section1_sensor_experiments import (
    TOPIC_CANDIDATES,
    analyze_experiment_portfolio,
    audit_experiment_portfolio,
    generate_topic_experiment,
    run_portfolio_experiments,
)


class Section1SensorExperimentTests(unittest.TestCase):
    def test_complete_six_product_twelve_topic_matrix(self):
        result = run_portfolio_experiments(samples=5, seed=42, max_workers=12)
        audit = audit_experiment_portfolio(result)
        self.assertEqual(result["product_count"], 6)
        self.assertEqual(result["topic_count"], 12)
        self.assertEqual(result["workstream_count"], 12)
        self.assertEqual(result["matrix_cell_count"], 72)
        self.assertEqual(set(result["topics"]), set(TOPIC_PRODUCTS))
        self.assertEqual(set(result["products"]), set(TOPIC_PRODUCTS.values()))
        self.assertEqual(audit["status"], "PASS", audit["errors"])
        self.assertEqual(audit["products_checked"], 6)
        self.assertEqual(audit["topics_checked"], 12)
        self.assertEqual(audit["matrix_cells_checked"], 72)

    def test_all_topics_have_baseline_channels_and_known_topic_ground_truth(self):
        result = run_portfolio_experiments(samples=4, seed=88)
        for topic, exp in result["topics"].items():
            self.assertEqual(len(exp["records"]), 4)
            for row in exp["records"]:
                self.assertEqual(set(row["baseline_signals"]), set(SENSOR_CHANNELS[topic]))
                self.assertEqual(row["ground_truth"]["status"], "KNOWN")
        self.assertIn("appearance_group", result["topics"]["C01"]["records"][0]["ground_truth"]["value"])
        self.assertIn("cooling_fault_injected", result["topics"]["N02"]["records"][0]["ground_truth"]["value"])

    def test_parallel_and_sequential_runs_are_reproducible(self):
        a = run_portfolio_experiments(samples=8, seed=123, max_workers=1)
        b = run_portfolio_experiments(samples=8, seed=123, max_workers=12)
        self.assertEqual(
            {k: v["sha256"] for k, v in a["topics"].items()},
            {k: v["sha256"] for k, v in b["topics"].items()},
        )

    def test_candidate_coverage_matches_topic_scope(self):
        self.assertIn("WIFI_CSI", TOPIC_CANDIDATES["H01"])
        self.assertIn("CAPACITIVE", TOPIC_CANDIDATES["H02"])
        self.assertIn("FMCW_MMWAVE_RADAR", TOPIC_CANDIDATES["V01"])
        self.assertIn("UWB", TOPIC_CANDIDATES["N01"])
        self.assertNotIn("RFID_NFC", TOPIC_CANDIDATES["N01"])
        self.assertEqual(TOPIC_CANDIDATES["C01"], ())
        self.assertEqual(TOPIC_CANDIDATES["N02"], ())
        self.assertEqual(TOPIC_CANDIDATES["M02"], ())

    def test_sensor_dropout_does_not_erase_independent_ground_truth(self):
        result = generate_topic_experiment("H01", samples=20, seed=9, dropout_rate=1.0)
        for row in result["records"]:
            self.assertTrue(all(not x["valid"] for x in row["signals"].values()))
            self.assertFalse(row["baseline_valid"])
            self.assertEqual(row["ground_truth"]["status"], "KNOWN")

    def test_no_human_annotation_or_pseudo_labels_and_no_training_authorization(self):
        result = run_portfolio_experiments(samples=2)
        for exp in result["topics"].values():
            self.assertFalse(exp["human_annotation"])
            self.assertFalse(exp["manual_label_correction"])
            self.assertFalse(exp["ai_pseudo_labels"])
            self.assertFalse(exp["training_authorized"])

    def test_proxy_analysis_and_scope_boundaries(self):
        result = run_portfolio_experiments(samples=30, seed=77)
        analysis = analyze_experiment_portfolio(result)
        self.assertEqual(analysis["topic_count"], 12)
        self.assertEqual(analysis["decision"], "NO_SENSOR_ADOPTION_AUTHORIZED")
        self.assertEqual(
            analysis["analysis"]["H01"]["candidate_modalities"]["WIFI_CSI"]["status"],
            "PROXY_RULE_EVALUATED",
        )
        self.assertEqual(
            analysis["analysis"]["V02"]["candidate_modalities"]["FMCW_MMWAVE_RADAR"]["status"],
            "PROXY_RULE_EVALUATED",
        )
        self.assertIn("mae", analysis["analysis"]["N01"]["candidate_modalities"]["UWB"])
        self.assertIn("mae", analysis["analysis"]["M01"]["candidate_modalities"]["FMCW_MMWAVE_RADAR"])
        self.assertEqual(analysis["analysis"]["C01"]["candidate_modalities"], {})
        self.assertEqual(analysis["analysis"]["N02"]["candidate_modalities"], {})
        self.assertEqual(analysis["analysis"]["C01"]["baseline_signal_coverage"]["total_records"], 30)
        self.assertIn("not calibrated", " ".join(analysis["limitations"]).lower())

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            generate_topic_experiment("BAD")
        with self.assertRaises(ValueError):
            generate_topic_experiment("H01", dropout_rate=1.5)
        with self.assertRaises(ValueError):
            generate_topic_experiment("H01", noise_scale=float("nan"))
        with self.assertRaises(ValueError):
            run_portfolio_experiments(samples=2, max_workers=0)


if __name__ == "__main__":
    unittest.main()
