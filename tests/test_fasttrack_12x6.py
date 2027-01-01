"""Fail-closed smoke tests for the 12-topic synthetic fast-track pipeline.

Run from the repository root:
    python -m unittest discover -s tests -p "test_fasttrack_12x6.py" -v

These tests validate deterministic synthetic artifacts only. They do not validate
physical fidelity, novelty, real-world performance, or authorize model training.
"""
from __future__ import annotations

import hashlib
import json
import unittest
from collections import Counter

from pui89_core.topic_generators import (
    TOPIC_PRODUCTS,
    canonical_jsonl,
    generate_topic_records,
    validate_topic_records,
)
from pui89_core.synthetic_semantics import validate_semantic_records
from research_tools.generate_audit_12topic_dataset import build_topic_artifacts
from research_tools.run_q1_fasttrack_parallel import build_72_cell_matrix
from research_tools.integrated_synthetic_baseline import (
    _label, _score_topic, _score_s02_source_separation, _select_c02_validation_scale, _negative_control_gate,
)


class FastTrackPortfolioTests(unittest.TestCase):
    def test_registry_is_exactly_six_products_and_twelve_topics(self):
        self.assertEqual(len(TOPIC_PRODUCTS), 12)
        products = set(TOPIC_PRODUCTS.values())
        self.assertEqual(len(products), 6)
        self.assertEqual(Counter(TOPIC_PRODUCTS.values()), {p: 2 for p in products})

    def test_each_topic_is_deterministic_and_policy_compliant(self):
        for topic in TOPIC_PRODUCTS:
            with self.subTest(topic=topic):
                first = generate_topic_records(topic, count=120, seed=8901)
                second = generate_topic_records(topic, count=120, seed=8901)
                self.assertEqual(canonical_jsonl(first), canonical_jsonl(second))
                self.assertEqual(validate_topic_records(first)["status"], "PASS")
                self.assertEqual(validate_semantic_records(first)["status"], "PASS")
                for row in first:
                    gt = row["ground_truth"]
                    self.assertEqual(row["data_class"], "SYNTHETIC")
                    self.assertIs(gt["human_annotation"], False)
                    self.assertIs(gt["manual_label_correction"], False)
                    self.assertIs(gt["pseudo_label"], False)
                    self.assertIs(gt["ai_prediction_used_as_ground_truth"], False)
                    if gt["status"] == "UNKNOWN":
                        self.assertIsNone(gt["value"])
                    else:
                        self.assertTrue(gt.get("source"))

    def test_negative_control_uses_mean_confidence_bound_not_high_p95_tail(self):
        # A high-variance null can have a large sample p95 while its mean and
        # one-sided upper confidence bound remain within the allowed margin.
        values = [0.0] * 10 + [0.9] * 10
        result = _negative_control_gate(values, majority_accuracy=0.60)
        self.assertGreater(result["p95_accuracy"], result["p95_maximum_allowed_accuracy"])
        self.assertLessEqual(
            result["mean_accuracy_upper_95_ci"],
            result["mean_upper_95_maximum_allowed_accuracy"],
        )
        self.assertEqual(result["status"], "PASS")
        self.assertTrue(result["p95_is_diagnostic_only"])

    def test_negative_control_holds_when_permutation_mean_exceeds_limit(self):
        result = _negative_control_gate([0.8] * 20, majority_accuracy=0.50)
        self.assertGreater(result["mean_accuracy"], result["mean_maximum_allowed_accuracy"])
        self.assertEqual(result["status"], "HOLD")

    def test_negative_control_requires_at_least_twenty_permutations(self):
        result = _negative_control_gate([0.1] * 19, majority_accuracy=0.50)
        self.assertEqual(result["status"], "HOLD")
        self.assertEqual(result["gate_method"], "HOLD_requires_at_least_20_permutation_replicates")

    def test_c02_uses_multiview_3d_triangulation_not_trivial_validity_classification(self):
        payload, _ = build_topic_artifacts("C02", count=1200, seed=8901)
        rows = [json.loads(line) for line in payload.decode("utf-8").splitlines()]
        result = _score_topic(rows, "C02")
        self.assertEqual(result["status"], "COMPLETED_SYNTHETIC_GEOMETRIC_LOCALIZATION_BASELINE_ONLY")
        self.assertGreater(result["test_valid_triangulations"], 0)
        self.assertGreater(result["classical_baseline_comparison"]["single_view_median_range_mean_position_error_m"],
                           result["position_error_m"]["mean"])
        self.assertEqual(result["calibration"]["status"], "VALIDATION_FITTED_MONTE_CARLO_3D_UNCERTAINTY")
        self.assertEqual(result["negative_control"]["status"], "PASS")
        self.assertGreater(result["ablation"]["results"]["n_leave_one_view_evaluations"], 0)
        self.assertGreaterEqual(len(result["robustness_and_shift"]["results"]), 4)

    def test_c02_validation_scale_meets_or_fails_closed_on_nominal_coverage(self):
        # Nearest-to-95% selection incorrectly chose 1.0 at 94%; conservative
        # validation calibration must choose the smallest scale at or above 95%.
        coverage = {"0.5": 0.68, "0.75": 0.84, "1.0": 0.94, "1.25": 0.98, "1.5": 1.0}
        self.assertEqual(_select_c02_validation_scale(coverage, target=0.95), 1.25)
        self.assertEqual(
            _select_c02_validation_scale({"1.0": 0.95, "1.25": 0.99}, target=0.95),
            1.0,
        )
        self.assertIsNone(
            _select_c02_validation_scale({"0.5": 0.60, "1.0": 0.91, "1.25": 0.94}, target=0.95)
        )

    def test_m02_observed_yaw_residual_is_not_the_latent_ground_truth(self):
        rows = generate_topic_records("M02", count=160, seed=8901)
        known = [row for row in rows if row["ground_truth"]["status"] == "KNOWN"]
        self.assertTrue(known)
        differences = []
        for row in known:
            inputs = row["inputs"]
            value = row["ground_truth"]["value"]
            self.assertIn("yaw_residual_estimate_rad_s", inputs)
            self.assertIn("evaluation_reference", row["ground_truth"])
            differences.append(abs(inputs["yaw_residual_estimate_rad_s"] - value["yaw_residual_rad_s"]))
        self.assertGreater(max(differences), 0.005)

    def test_n02_observed_thermal_residual_is_not_the_latent_ground_truth(self):
        rows = generate_topic_records("N02", count=160, seed=8901)
        known = [row for row in rows if row["ground_truth"]["status"] == "KNOWN"]
        self.assertTrue(known)
        differences = []
        for row in known:
            inputs = row["inputs"]
            value = row["ground_truth"]["value"]
            self.assertIn("evaluation_reference", row["ground_truth"])
            measured_residual = inputs["temperature_telemetry_c"] - inputs["healthy_reference_temperature_c"]
            differences.append(abs(measured_residual - value["thermal_model_residual_c"]))
        self.assertGreater(max(differences), 0.005)

    def test_s01_separates_noisy_geometry_from_latent_traversability_reference(self):
        rows = generate_topic_records("S01", count=200, seed=8901)
        for row in rows:
            self.assertNotIn("evaluation_reference", row["inputs"])
            self.assertIn("evaluation_reference", row["ground_truth"])
            self.assertIn("slope_deg", row["ground_truth"]["evaluation_reference"])

    def test_s02_physics_guided_source_separation_recovers_all_components(self):
        rows = generate_topic_records("S02", count=120, seed=8901)
        self.assertTrue(all("episode_family_id" in row["ground_truth"]["scenario_context"] for row in rows))
        self.assertTrue(all(row["inputs"]["sample_rate_hz"] == 100 for row in rows))
        self.assertEqual(len({row["scenario_group_id"] for row in rows}), len(rows))
        for row in rows:
            row["split"] = "test"
        result = _score_s02_source_separation(rows)
        expected_test_known = sum(row["split"] == "test" and row["ground_truth"]["status"] == "KNOWN" for row in rows)
        self.assertEqual(result["known_episodes"], expected_test_known)
        self.assertEqual(result["status"], "COMPLETED_SYNTHETIC_PHYSICS_GUIDED_SOURCE_SEPARATION")
        self.assertEqual(set(result["component_metrics"]), {"gait", "terrain", "robot"})
        self.assertEqual(result["negative_control"]["status"], "PASS")
        self.assertGreaterEqual(len(result["robustness_and_shift"]["results"]), 2)
        self.assertIn("additional_sensor_noise_sigma_0.035", result["robustness_and_shift"]["results"])
        self.assertIn("gait", result["robustness_and_shift"]["results"]["additional_sensor_noise_sigma_0.035"])

    def test_s02_robot_anomaly_target_is_derived_from_deterministic_source_classes(self):
        rows = generate_topic_records("S02", count=300, seed=8901)
        known = [row for row in rows if row["ground_truth"]["status"] == "KNOWN"]
        labels = {_label(row, "S02") for row in known}
        self.assertIn("robot_anomaly_present", labels)
        self.assertIn("no_robot_anomaly", labels)
        self.assertTrue(all(_label(row, "S02") is not None for row in known))

    def test_v02_has_sufficient_synthetic_sensor_availability_coverage(self):
        rows = generate_topic_records("V02", count=1200, seed=8901)
        known = sum(row["ground_truth"]["status"] == "KNOWN" for row in rows)
        self.assertGreater(known, 100)
        self.assertLess(known, len(rows))

    def test_h01_keeps_nuisance_scenario_context_out_of_model_inputs(self):
        rows = generate_topic_records("H01", count=200, seed=8901)
        nuisance = {"background_motion_index", "thermal_reflection_index",
                    "pet_motion_index", "curtain_motion_index", "sensitive_action_visible"}
        for row in rows:
            self.assertTrue(nuisance.isdisjoint(row["inputs"]))
            self.assertTrue(nuisance.issubset(row["ground_truth"]["scenario_context"]))

    def test_n01_event_labels_are_not_exposed_as_input_features(self):
        rows = generate_topic_records("N01", count=1200, seed=8901)
        self.assertTrue(any(row["ground_truth"]["status"] == "UNKNOWN" for row in rows))
        for row in rows:
            self.assertNotIn("event_type", row["inputs"])
            if row["ground_truth"]["status"] == "UNKNOWN":
                self.assertIsNone(row["ground_truth"]["value"])
            self.assertIn("imu_valid", row["inputs"])
            self.assertIn("contact_sensor_valid", row["inputs"])

    def test_n02_hides_simulator_oracle_state_and_abstains_on_sensor_faults(self):
        rows = generate_topic_records("N02", count=1000, seed=8901)
        forbidden_inputs = {
            "simulator_thermal_resistance_k_per_w",
            "cooling_degradation_injected",
            "degradation_severity",
            "fan_efficiency_factor",
            "airflow_factor",
            "simulator_true_temperature_c",
            "thermal_model_residual_c",
        }
        unknown_count = 0
        observed_latent_residual_differences = []
        for row in rows:
            inputs = row["inputs"]
            gt = row["ground_truth"]
            self.assertTrue(forbidden_inputs.isdisjoint(inputs))
            self.assertIn("healthy_reference_temperature_c", inputs)
            if gt["status"] == "UNKNOWN":
                unknown_count += 1
                self.assertIsNone(gt["value"])
                self.assertTrue(inputs["temperature_sensor_fault"] or inputs["temperature_sensor_stale"])
            else:
                value = gt["value"]
                reference = gt["evaluation_reference"]
                expected_latent_residual = round(
                    reference["true_temperature_c"] - reference["healthy_reference_temperature_c"], 4
                )
                observed_residual = round(
                    inputs["temperature_telemetry_c"] - inputs["healthy_reference_temperature_c"], 4
                )
                self.assertLessEqual(abs(value["thermal_model_residual_c"] - expected_latent_residual), 0.0002)
                self.assertLessEqual(abs(observed_residual - value["thermal_model_residual_c"]), 0.181)
                observed_latent_residual_differences.append(abs(observed_residual - expected_latent_residual))
                self.assertEqual(value["fan_energy_wh"], inputs["fan_energy_wh"])
                self.assertEqual(
                    value["degradation_detectable_from_telemetry"],
                    observed_residual > 1.0,
                )
        for row in rows:
            self.assertIn("fan_current_a", row["inputs"])
            self.assertIn("airflow_estimate_lps", row["inputs"])
            self.assertIn("fan_pressure_drop_pa", row["inputs"])
        self.assertGreater(unknown_count, 0)
        self.assertGreater(max(observed_latent_residual_differences), 0.005)
        self.assertTrue(any(r["inputs"]["temperature_sensor_fault"] for r in rows))
        self.assertTrue(any(r["inputs"]["temperature_sensor_stale"] for r in rows))
        leaked = dict(rows[0])
        leaked["inputs"] = dict(rows[0]["inputs"])
        leaked["inputs"]["simulator_true_temperature_c"] = 99.0
        self.assertEqual(validate_topic_records([leaked])["status"], "FAIL")

    def test_6x12_matrix_has_12_primary_and_60_review_only_cells(self):
        manifest_topics = {}
        for topic in TOPIC_PRODUCTS:
            _, metadata = build_topic_artifacts(topic, count=120, seed=8901)
            manifest_topics[topic] = metadata

        matrix = build_72_cell_matrix({"topics": manifest_topics})
        cells = matrix["workstreams"]
        primary = [cell for cell in cells if cell["lane_type"] == "PRIMARY"]
        transfer = [cell for cell in cells if cell["lane_type"] == "CROSS_PRODUCT_TRANSFER_SCREEN"]

        self.assertEqual(len(cells), 72)
        self.assertEqual(len(primary), 12)
        self.assertEqual(len(transfer), 60)
        self.assertEqual(matrix["product_count"], 6)
        self.assertEqual(matrix["topic_count"], 12)
        self.assertEqual(matrix["workstream_count"], 72)
        for product in set(TOPIC_PRODUCTS.values()):
            self.assertEqual(sum(cell["product"] == product for cell in primary), 2)
        for cell in transfer:
            self.assertEqual(cell["dataset_assignment"], "NOT_ASSIGNED")
            self.assertFalse(cell["ground_truth_inheritance_allowed"])
            self.assertFalse(cell["training_authorized"])
            self.assertEqual(cell["physical_validation"], "NOT_PERFORMED")
        self.assertFalse(matrix["guardrails"]["human_annotation"])
        self.assertFalse(matrix["guardrails"]["ai_pseudo_labels"])
        self.assertFalse(matrix["guardrails"]["training_authorized"])

    def test_topic_artifact_hash_and_group_splits_are_consistent(self):
        for topic in TOPIC_PRODUCTS:
            with self.subTest(topic=topic):
                payload, metadata = build_topic_artifacts(topic, count=120, seed=8901)
                self.assertEqual(hashlib.sha256(payload).hexdigest(), metadata["sha256_jsonl"])
                self.assertEqual(metadata["record_count"], 120)
                self.assertEqual(metadata["split_policy"], "scenario_group_id_hash_60_15_25_v4")
                self.assertGreaterEqual(metadata["scenario_group_count"], 3)
                test_group_ratio = metadata["split_group_counts"]["test"] / metadata["scenario_group_count"]
                self.assertGreaterEqual(test_group_ratio, 0.18)
                self.assertLessEqual(test_group_ratio, 0.32)
                rows = [json.loads(line) for line in payload.decode("utf-8").splitlines()]
                group_splits = {}
                for row in rows:
                    self.assertTrue(row["scenario_group_id"].startswith(f"{topic}-scenario-"))
                    group_splits.setdefault(row["scenario_group_id"], set()).add(row["split"])
                self.assertTrue(all(len(splits) == 1 for splits in group_splits.values()))
                self.assertEqual(len(group_splits), metadata["scenario_group_count"])
                self.assertEqual(metadata["structural_audit"]["status"], "PASS")
                self.assertEqual(metadata["semantic_audit"]["status"], "PASS")
                self.assertEqual(set(metadata["split_record_counts"]), {"train", "validation", "test"})
                self.assertFalse(metadata["training_authorized"])
                self.assertEqual(metadata["physical_validation"], "NOT_PERFORMED")


if __name__ == "__main__":
    unittest.main()