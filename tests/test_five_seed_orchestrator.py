"""Unit tests for the five-seed orchestration and evidence checks."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.run_five_seed_portfolio import EXPECTED_TOPICS, default_worker_budget, maximum_worker_budget, validate_seed_output


class FiveSeedOrchestratorTests(unittest.TestCase):
    def test_default_worker_budget_never_exceeds_detected_cpu_count(self):
        for cpu_count in (1, 2, 4, 8, 16, 32):
            with self.subTest(cpu_count=cpu_count):
                seed_workers, topic_workers = default_worker_budget(cpu_count)
                self.assertGreaterEqual(seed_workers, 1)
                self.assertLessEqual(seed_workers, 5)
                self.assertGreaterEqual(topic_workers, 1)
                self.assertLessEqual(topic_workers, 4)
                self.assertLessEqual(seed_workers * topic_workers, cpu_count)

    def test_worker_budget_caps_nested_fanout_for_16_logical_cpus(self):
        self.assertEqual(maximum_worker_budget(16), 8)
        seed_workers, topic_workers = default_worker_budget(16)
        self.assertEqual(seed_workers * topic_workers, 8)

    def test_worker_budget_is_at_least_one_on_small_hosts(self):
        for cpu_count in (0, 1):
            with self.subTest(cpu_count=cpu_count):
                self.assertEqual(maximum_worker_budget(cpu_count), 1)
                self.assertEqual(default_worker_budget(cpu_count), (1, 1))

    def test_seed_output_hash_and_topic_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            results = {}
            for topic in EXPECTED_TOPICS:
                payload = (('{"topic":"' + topic + '"}\n').encode()) * 100
                digest = hashlib.sha256(payload).hexdigest()
                (root / f"{topic}.jsonl").write_bytes(payload)
                (root / f"{topic}.manifest.json").write_text(
                    json.dumps({"sha256_jsonl": digest}), encoding="utf-8"
                )
                results[topic] = {
                    "generated": 100, "known": 100, "unknown": 0,
                    "dataset_sha256": digest,
                    "structural_validation": {"status": "PASS"},
                    "semantic_validation": {"status": "PASS"},
                    "training": {"status": "NOT_RUN"},
                }
            (root / "portfolio_summary.json").write_text(json.dumps({
                "seed": 8901, "requested_records_per_topic": 100, "results": results,
            }), encoding="utf-8")
            audit = validate_seed_output(root, 8901, 100)
            self.assertEqual(audit["artifact_integrity_status"], "PASS")
            self.assertEqual(audit["experiment_status"], "BLOCKED")
            self.assertEqual(audit["experiment_pass_topics"], 0)
            self.assertEqual(audit["experiment_blocked_topics"], 12)
            self.assertTrue(all(v["experiment_status"] == "BLOCKED" for v in audit["topics"].values()))
            self.assertEqual(len(audit["topics"]), 12)

    def test_experiment_pass_requires_trained_model_and_scored_holdout(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            results = {}
            for topic in EXPECTED_TOPICS:
                payload = (b"{}\n") * 100
                digest = hashlib.sha256(payload).hexdigest()
                (root / f"{topic}.jsonl").write_bytes(payload)
                (root / f"{topic}.manifest.json").write_text(
                    json.dumps({"sha256_jsonl": digest}), encoding="utf-8"
                )
                results[topic] = {
                    "generated": 100, "known": 100, "unknown": 0,
                    "dataset_sha256": digest,
                    "structural_validation": {"status": "PASS"},
                    "semantic_validation": {"status": "PASS"},
                    "training": {"status": "TRAINED_BASELINE"},
                    "holdout_gate": {"status": "PASS"},
                    "holdout": {"test": {
                        "status": "SCORED_SYNTHETIC_HOLDOUT",
                        "test_known": 30, "accuracy": 0.8, "macro_f1": 0.75
                    }},
                }
            (root / "portfolio_summary.json").write_text(json.dumps({
                "seed": 8901, "requested_records_per_topic": 100, "results": results,
            }), encoding="utf-8")
            audit = validate_seed_output(root, 8901, 100)
            self.assertEqual(audit["artifact_integrity_status"], "PASS")
            self.assertEqual(audit["experiment_status"], "PASS")
            self.assertEqual(audit["experiment_pass_topics"], 12)

    def test_non_finite_holdout_metrics_never_pass_experiment_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            results = {}
            for topic in EXPECTED_TOPICS:
                payload = (b"{}\\n") * 100
                digest = hashlib.sha256(payload).hexdigest()
                (root / f"{topic}.jsonl").write_bytes(payload)
                (root / f"{topic}.manifest.json").write_text(
                    json.dumps({"sha256_jsonl": digest}), encoding="utf-8"
                )
                results[topic] = {
                    "generated": 100, "known": 100, "unknown": 0,
                    "dataset_sha256": digest,
                    "structural_validation": {"status": "PASS"},
                    "semantic_validation": {"status": "PASS"},
                    "training": {"status": "TRAINED_BASELINE"},
                    "holdout_gate": {"status": "PASS"},
                    "holdout": {"test": {
                        "status": "SCORED_SYNTHETIC_HOLDOUT",
                        "test_known": 30, "accuracy": float("nan"), "macro_f1": 0.75
                    }},
                }
            (root / "portfolio_summary.json").write_text(json.dumps({
                "seed": 8901, "requested_records_per_topic": 100, "results": results,
            }), encoding="utf-8")
            audit = validate_seed_output(root, 8901, 100)
            self.assertEqual(audit["artifact_integrity_status"], "PASS")
            self.assertEqual(audit["experiment_status"], "BLOCKED")
            self.assertEqual(audit["experiment_pass_topics"], 0)

    def test_hash_mismatch_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            results = {}
            for topic in EXPECTED_TOPICS:
                payload = (b"{}\n") * 100
                digest = hashlib.sha256(payload).hexdigest()
                (root / f"{topic}.jsonl").write_bytes(payload)
                (root / f"{topic}.manifest.json").write_text(
                    json.dumps({"sha256_jsonl": "0" * 64}), encoding="utf-8"
                )
                results[topic] = {
                    "generated": 100, "known": 100, "unknown": 0,
                    "dataset_sha256": digest,
                    "structural_validation": {"status": "PASS"},
                    "semantic_validation": {"status": "PASS"},
                }
            (root / "portfolio_summary.json").write_text(json.dumps({
                "seed": 8901, "requested_records_per_topic": 100, "results": results,
            }), encoding="utf-8")
            with self.assertRaisesRegex(RuntimeError, "SHA-256 mismatch"):
                validate_seed_output(root, 8901, 100)


if __name__ == "__main__":
    unittest.main()
