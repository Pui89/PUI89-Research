import unittest

from pui89_core.ai_first import CANONICAL_TOPICS, run_experiment, _flatten_numeric


def make_records(topic="C01", count=60):
    rows = []
    for i in range(count):
        label = "group_a" if i % 2 == 0 else "group_b"
        value = 0.0 if label == "group_a" else 10.0
        rows.append({
            "record_id": f"{topic}-{i}",
            "topic_code": topic,
            "sequence_id": f"episode-{i // 3}",
            "inputs": {
                "sensor": {"signal": value + (i % 3) * 0.01, "quality": 1.0},
                "simulator_event_state": label,
                "ground_truth_target": 1 if label == "group_b" else 0,
            },
            "ground_truth": {
                "status": "KNOWN",
                "value": label,
                "source": "test_fixture_geometry_rule",
            },
        })
    return rows


class AIFirstBaselineTests(unittest.TestCase):
    def test_canonical_registry_contains_exactly_eleven_topics(self):
        self.assertEqual(len(CANONICAL_TOPICS), 11)
        self.assertNotIn("N02", CANONICAL_TOPICS)

    def test_grouped_baseline_runs_and_reports_both_models(self):
        report = run_experiment(make_records(), "C01", seed=89)
        self.assertEqual(report["status"], "EXPERIMENT_COMPLETED_NOT_VALIDATED")
        self.assertEqual(report["split"], "grouped_by_sequence_id")
        self.assertGreater(report["train_count"], 0)
        self.assertGreater(report["test_count"], 0)
        self.assertIn("majority_baseline_accuracy", report)
        self.assertIn("ai_macro_f1_on_covered", report)
        self.assertFalse(report["training_authorized"])

    def test_unknown_ground_truth_is_excluded_not_relabelled(self):
        rows = make_records()
        rows[0]["ground_truth"] = {"status": "UNKNOWN", "value": None, "source": "insufficient"}
        report = run_experiment(rows, "C01")
        self.assertEqual(report["unknown_ground_truth_excluded"], 1)

    def test_mixed_topic_dataset_is_rejected(self):
        rows = make_records()
        rows[-1]["topic_code"] = "S01"
        with self.assertRaises(ValueError):
            run_experiment(rows, "C01")

    def test_small_dataset_is_rejected(self):
        with self.assertRaises(ValueError):
            run_experiment(make_records(count=10), "C01")

    def test_hidden_simulator_and_label_features_are_excluded(self):
        flat = _flatten_numeric({
            "sensor_value": 2.0,
            "simulator_event_state": 1.0,
            "ground_truth_label": 1.0,
            "nested": {"measurement": 3.0},
        })
        self.assertIn("sensor_value", flat)
        self.assertIn("nested.measurement", flat)
        self.assertNotIn("simulator_event_state", flat)
        self.assertNotIn("ground_truth_label", flat)

    def test_unsupported_topic_is_rejected(self):
        with self.assertRaises(ValueError):
            run_experiment(make_records(), "N02")

    def test_topics_without_aligned_targets_are_blocked(self):
        for code in ("S02", "H01", "V02", "M01"):
            with self.subTest(topic=code):
                with self.assertRaises(ValueError):
                    run_experiment(make_records(topic=code), code)


if __name__ == "__main__":
    unittest.main()
