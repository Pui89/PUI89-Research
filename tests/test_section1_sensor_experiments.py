import hashlib
import json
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
        self.assertEqual(result["coverage"]["canonical_topic_assignments"], 12)
        self.assertEqual(result["coverage"]["baseline_only_topics"], ["C01", "N02", "M02"])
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

    def test_topic_specific_ground_truth_has_valid_class_coverage(self):
        c01 = generate_topic_experiment("C01", samples=40, seed=11)
        self.assertEqual(
            {r["ground_truth"]["value"]["appearance_group"] for r in c01["records"]},
            {0, 1, 2, 3},
        )
        h02 = generate_topic_experiment("H02", samples=40, seed=11)
        water_states = {r["ground_truth"]["value"]["water_present"] for r in h02["records"]}
        self.assertEqual(water_states, {True, False})
        n01 = generate_topic_experiment("N01", samples=20, seed=11)
        self.assertEqual(
            {r["ground_truth"]["value"]["handling_event"] for r in n01["records"]},
            {"lift", "tilt", "roll", "set_down", "impact"},
        )
        n02 = generate_topic_experiment("N02", samples=20, seed=11)
        self.assertEqual(
            {r["ground_truth"]["value"]["cooling_fault_injected"] for r in n02["records"]},
            {True, False},
        )
        m02 = generate_topic_experiment("M02", samples=20, seed=11)
        self.assertEqual(
            {r["ground_truth"]["value"]["stability_anomaly"] for r in m02["records"]},
            {True, False},
        )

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
            self.assertFalse(exp["ai_predictions_are_ground_truth"])
            self.assertEqual(exp["unsupported_ground_truth"], "UNKNOWN")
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
        occupancy_metrics = analysis["analysis"]["H01"]["candidate_modalities"]["WIFI_CSI"]
        self.assertIn("balanced_accuracy", occupancy_metrics)
        self.assertIn("specificity", occupancy_metrics)
        self.assertIn("f1_score", occupancy_metrics)
        self.assertEqual(
            sum(occupancy_metrics["confusion_matrix"].values()),
            occupancy_metrics["evaluated_count"],
        )
        self.assertGreaterEqual(occupancy_metrics["positive_support"], 1)
        self.assertGreaterEqual(occupancy_metrics["negative_support"], 1)
        self.assertIn("mae", analysis["analysis"]["N01"]["candidate_modalities"]["UWB"])
        self.assertIn("mae", analysis["analysis"]["M01"]["candidate_modalities"]["FMCW_MMWAVE_RADAR"])
        self.assertEqual(analysis["analysis"]["C01"]["candidate_modalities"], {})
        self.assertEqual(analysis["analysis"]["N02"]["candidate_modalities"], {})
        self.assertEqual(analysis["analysis"]["C01"]["baseline_signal_coverage"]["total_records"], 30)
        self.assertIn("not calibrated", " ".join(analysis["limitations"]).lower())

    def test_audit_detects_record_hash_tampering(self):
        result = run_portfolio_experiments(samples=3, seed=19)
        result["topics"]["C01"]["records"][0]["baseline_signals"]["rgb_mean"] = 999
        audit = audit_experiment_portfolio(result)
        self.assertEqual(audit["status"], "FAIL")
        self.assertIn("C01:sha256_integrity_mismatch", audit["errors"])

    def test_audit_rejects_rehashed_ground_truth_and_sensor_value_tampering(self):
        def rehash(experiment):
            payload = json.dumps(
                experiment["records"], sort_keys=True, separators=(",", ":"), allow_nan=False
            )
            experiment["sha256"] = hashlib.sha256(payload.encode("utf-8")).hexdigest()

        ground_truth_case = run_portfolio_experiments(samples=3, seed=31)
        row = ground_truth_case["topics"]["H01"]["records"][0]
        row["scenario_state"]["occupancy_present"] = not row["scenario_state"]["occupancy_present"]
        rehash(ground_truth_case["topics"]["H01"])
        gt_audit = audit_experiment_portfolio(ground_truth_case)
        self.assertEqual(gt_audit["status"], "FAIL")
        self.assertIn(
            "H01:ground_truth_scenario_state_mismatch:occupancy_present",
            gt_audit["errors"],
        )

        signal_case = run_portfolio_experiments(samples=3, seed=32)
        signal_case["topics"]["C02"]["records"][0]["signals"]["FMCW_MMWAVE_RADAR"]["range_m"] = "invalid"
        rehash(signal_case["topics"]["C02"])
        signal_audit = audit_experiment_portfolio(signal_case)
        self.assertEqual(signal_audit["status"], "FAIL")
        self.assertIn(
            "C02:FMCW_MMWAVE_RADAR:range_m:expected_finite_numeric",
            signal_audit["errors"],
        )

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
