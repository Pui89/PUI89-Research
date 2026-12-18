import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve()
SRC = HERE.parents[1] / "src"
sys.path.insert(0, str(SRC))

from benchmark import generate, write_jsonl
from evaluate import evaluate, predict


class BenchmarkTests(unittest.TestCase):
    def test_deterministic_generation(self):
        self.assertEqual(list(generate(25, 89)), list(generate(25, 89)))

    def test_ground_truth_classes_are_declared(self):
        rows = list(generate(100, 3))
        self.assertTrue({r["gt_class"] for r in rows}.issubset({
            "NORMAL", "ENVIRONMENT_CHANGE", "MOTION_ARTIFACT", "SENSOR_FAULT", "UNKNOWN"
        }))

    def test_predict_does_not_require_ground_truth(self):
        row = {
            "channel_missing": False, "gas_channel_a_delta": 0.0,
            "gas_channel_b_delta": 0.0, "motion_rms": 0.1,
            "temperature_delta": 0.0, "pressure_delta": 0.0,
        }
        self.assertEqual(predict(row), "NORMAL")

    def test_missing_data_abstains(self):
        row = {
            "channel_missing": True, "gas_channel_a_delta": 1.0,
            "gas_channel_b_delta": 0.0, "motion_rms": 1.0,
            "temperature_delta": 1.0, "pressure_delta": 1.0,
        }
        self.assertEqual(predict(row), "UNKNOWN")

    def test_end_to_end_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample.jsonl"
            write_jsonl(generate(50, 89), path)
            result = evaluate(path)
            self.assertEqual(result["samples"], 50)
            self.assertIn("confusion_matrix", result)



from baselines import BASELINES
from compare import compare
from split import build_manifest


class ExtendedBenchmarkTests(unittest.TestCase):
    def test_four_baselines_are_registered(self):
        self.assertEqual(set(BASELINES), {
            "B0_raw_threshold", "B1_paired_channel",
            "B2_motion_conditioned", "B3_fault_aware"
        })

    def test_episode_split_is_deterministic_and_disjoint(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data.jsonl"
            write_jsonl(generate(4000, 89), data)
            first = build_manifest(data, 89)
            second = build_manifest(data, 89)
            self.assertEqual(first, second)
            self.assertEqual(set(first["episode_counts"]), {"train", "validation", "test"})
            self.assertEqual(len(first["episode_to_split"]), len(set(first["episode_to_split"])))

    def test_comparison_uses_frozen_episode_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data.jsonl"
            manifest_path = Path(tmp) / "split.json"
            write_jsonl(generate(4000, 89), data)
            import json
            manifest = build_manifest(data, 89)
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            result = compare(data, manifest_path)
            self.assertEqual(set(result["baselines"]), set(BASELINES))
            self.assertIn("test", result["baselines"]["B3_fault_aware"])
            self.assertIn("macro_recall", result["baselines"]["B0_raw_threshold"]["test"])\n            ci = result["baselines"]["B0_raw_threshold"]["test"]["confidence_intervals_95"]\n            self.assertEqual(ci["method"], "episode_cluster_percentile_bootstrap")\n            self.assertIn("macro_recall", ci["intervals"])

    def test_unknown_episode_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data.jsonl"
            manifest_path = Path(tmp) / "split.json"
            write_jsonl(generate(4000, 89), data)
            import json
            manifest = build_manifest(data, 89)
            manifest["episode_to_split"].pop(next(iter(manifest["episode_to_split"])))
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(ValueError):
                compare(data, manifest_path)

    def test_manifest_rejects_changed_dataset_bytes(self):
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "data.jsonl"
            manifest_path = Path(tmp) / "split.json"
            write_jsonl(generate(4000, 89), data)
            import json
            manifest = build_manifest(data, 89)
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            data.write_text(data.read_text(encoding="utf-8") + "\\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                compare(data, manifest_path)

    def test_temporal_generator_is_deterministic(self):
        from temporal import generate_episodes
        self.assertEqual(list(generate_episodes(8, 60, 89)),
                         list(generate_episodes(8, 60, 89)))

    def test_temporal_generator_has_complete_episode_lengths(self):
        from temporal import generate_episodes
        rows = list(generate_episodes(5, 60, 89))
        self.assertEqual(len(rows), 300)
        for episode_index in range(5):
            episode = [r for r in rows if r["episode_id"] == f"episode-{episode_index:05d}"]
            self.assertEqual([r["step"] for r in episode], list(range(60)))

    def test_temporal_generator_rejects_too_short_sequences(self):
        from temporal import generate_episodes
        with self.assertRaises(ValueError):
            list(generate_episodes(2, 20, 89))

    def test_adaptive_sampler_obeys_per_episode_budget(self):
        from adaptive_sampling import adaptive_indices, fixed_indices
        from temporal import generate_episodes
        rows = list(generate_episodes(1, 120, 89))
        budget = int(len(rows) * 0.35)
        adaptive = adaptive_indices(rows, budget)
        fixed = fixed_indices(len(rows), budget)
        self.assertLessEqual(len(adaptive), budget)
        self.assertEqual(len(fixed), budget)
        self.assertEqual(adaptive, sorted(set(adaptive)))

    def test_temporal_evaluator_reports_sampling_metrics(self):
        from adaptive_sampling import evaluate as evaluate_sampling
        from temporal import generate_episodes, write_jsonl as write_temporal
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "temporal.jsonl"
            write_temporal(generate_episodes(30, 120, 89), path)
            result = evaluate_sampling(path, 0.35)
            self.assertEqual(result["status"], "SYNTHETIC_TEMPORAL_SIMULATION_ONLY")
            for method in ("fixed_rate", "adaptive"):
                self.assertIn("event_episode_recall", result["methods"][method])
                self.assertIn("sample_fraction", result["methods"][method])
                self.assertIn("mean_detection_delay_steps", result["methods"][method])
                self.assertIn("pre_event_false_alarm_rate", result["methods"][method])


    def test_temporal_frozen_split_and_holdout_evaluation(self):
        from adaptive_sampling import evaluate as evaluate_sampling
        from temporal import generate_episodes, write_jsonl as write_temporal
        from temporal_split import build_manifest
        import json
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "temporal.jsonl"
            manifest_path = Path(tmp) / "temporal_split.json"
            write_temporal(generate_episodes(200, 120, 89), data)
            manifest = build_manifest(data, 89)
            self.assertEqual(manifest, build_manifest(data, 89))
            self.assertEqual(set(manifest["episode_counts"]), {"train", "validation", "test"})
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            result = evaluate_sampling(data, 0.35, manifest_path)
            self.assertEqual(set(result["splits"]), {"train", "validation", "test"})
            self.assertEqual(result["split_manifest"]["dataset_sha256"], manifest["dataset_sha256"])
            for split_name in ("train", "validation", "test"):
                self.assertIn("adaptive", result["splits"][split_name])
                self.assertGreater(result["splits"][split_name]["adaptive"]["episodes"], 0)

    def test_temporal_split_rejects_changed_dataset_bytes(self):
        from adaptive_sampling import evaluate as evaluate_sampling
        from temporal import generate_episodes, write_jsonl as write_temporal
        from temporal_split import build_manifest
        import json
        with tempfile.TemporaryDirectory() as tmp:
            data = Path(tmp) / "temporal.jsonl"
            manifest_path = Path(tmp) / "temporal_split.json"
            write_temporal(generate_episodes(200, 120, 89), data)
            manifest_path.write_text(json.dumps(build_manifest(data, 89)), encoding="utf-8")
            data.write_text(data.read_text(encoding="utf-8") + "\\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                evaluate_sampling(data, 0.35, manifest_path)


    def test_baseline_comparison_reports_episode_bootstrap_intervals(self):
        from compare import score_with_episode_bootstrap
        from baselines import b3_fault_aware
        rows = list(generate(4000, 89))
        result = score_with_episode_bootstrap(rows, b3_fault_aware, replicates=100, seed=89)
        self.assertEqual(result["method"], "episode_cluster_percentile_bootstrap")
        self.assertEqual(result["confidence_level"], 0.95)
        interval = result["intervals"]["macro_recall"]
        self.assertEqual(len(interval), 2)
        self.assertLessEqual(interval[0], interval[1])

    def test_bootstrap_rejects_too_few_replicates(self):
        from compare import score_with_episode_bootstrap
        from baselines import b3_fault_aware
        with self.assertRaises(ValueError):
            score_with_episode_bootstrap(list(generate(4000, 89)), b3_fault_aware, replicates=20)


if __name__ == "__main__":
    unittest.main()
