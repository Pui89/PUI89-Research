"""Fail-closed smoke tests for the 12-topic synthetic fast-track pipeline.

Run from the repository root:
    python -m unittest discover -s tests -p "test_fasttrack_12x6.py" -v

These tests validate deterministic synthetic artifacts only. They do not validate
physical fidelity, novelty, real-world performance, or authorize model training.
"""
from __future__ import annotations

import hashlib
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

    def test_all_topics_exclude_known_simulator_oracle_inputs(self):
        forbidden = {
            "C02": {"target_center_camera_m", "range_m", "reprojection_error_px"},
            "S02": {"terrain_component_simulator_mps2", "robot_component_simulator_mps2",
                    "robot_anomaly_amplitude_mps2", "terrain_amplitude_mps2",
                    "terrain_excitation_hz", "robot_fault_frequency_hz"},
            "H02": {"simulator_hazard_state"},
            "N01": {"simulator_event_state", "peak_impact_exposure_index"},
            "N02": {"simulator_thermal_resistance_k_per_w", "cooling_degradation_injected",
                    "degradation_severity", "fan_efficiency_factor", "airflow_factor",
                    "simulator_true_temperature_c", "thermal_model_residual_c"},
            "V02": {"latent_hazard_score"},
            "M02": {"surface_friction_true", "simulator_true_yaw_rate_rad_s", "sensor_fault_injected"},
        }
        for topic in TOPIC_PRODUCTS:
            with self.subTest(topic=topic):
                rows = generate_topic_records(topic, count=1000, seed=8901)
                self.assertEqual(validate_topic_records(rows)["status"], "PASS")
                self.assertEqual(validate_semantic_records(rows)["status"], "PASS")
                for row in rows:
                    self.assertTrue(forbidden.get(topic, set()).isdisjoint(row["inputs"]))
                if forbidden.get(topic):
                    leaked = dict(rows[0])
                    leaked["inputs"] = dict(rows[0]["inputs"])
                    leaked["inputs"][next(iter(forbidden[topic]))] = "INJECTED_ORACLE_FIELD"
                    self.assertEqual(validate_topic_records([leaked])["status"], "FAIL")
                    self.assertEqual(validate_semantic_records([leaked])["status"], "FAIL")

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
                expected_residual = round(
                    inputs["temperature_telemetry_c"] - inputs["healthy_reference_temperature_c"], 4
                )
                self.assertLessEqual(abs(value["thermal_model_residual_c"] - expected_residual), 0.0002)
                self.assertEqual(value["fan_energy_wh"], inputs["fan_energy_wh"])
                self.assertEqual(
                    value["degradation_detectable_from_telemetry"],
                    expected_residual > 1.0,
                )
        self.assertGreater(unknown_count, 0)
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
                self.assertEqual(metadata["structural_audit"]["status"], "PASS")
                self.assertEqual(metadata["semantic_audit"]["status"], "PASS")
                self.assertEqual(set(metadata["split_record_counts"]), {"train", "validation", "test"})
                self.assertFalse(metadata["training_authorized"])
                self.assertEqual(metadata["physical_validation"], "NOT_PERFORMED")


if __name__ == "__main__":
    unittest.main()
