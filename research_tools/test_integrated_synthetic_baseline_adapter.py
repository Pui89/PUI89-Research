#!/usr/bin/env python3
"""Regression tests for native structured-v1 baseline ingestion and leakage gates."""
from __future__ import annotations

import hashlib
import json
import tempfile
import unittest
from pathlib import Path

import integrated_synthetic_baseline as baseline


TOPICS = sorted(baseline.EXPECTED_TOPICS)
SPLITS = {
    "train": ("scene-train-a", "scene-train-b"),
    "validation": ("scene-val-a", "scene-val-b"),
    "test": ("scene-test-a", "scene-test-b"),
}


def label_for(topic: str, variant: int):
    values = {
        "C01": ("green-dominant", "brown-dominant"),
        "C02": ("visible", "mostly_occluded"),
        "S01": ("traversable", "non_traversable"),
        "S02": ("terrain_dominant", "robot_anomaly_dominant"),
        "H01": (0, 3),
        "H02": ("none", "water_leak"),
        "N01": ("stationary", "impact_transient"),
        "N02": ("nominal", "degraded"),
        "V01": ("low", "high"),
        "V02": ("nominal", "hazard"),
        "M01": ("low", "high"),
        "M02": ("stable", "unstable"),
    }
    return values[topic][variant]


def build_dataset(root: Path):
    manifest = {
        "schema": "pui89.synthetic.structured.v1",
        "seed": 8901,
        "total_records": 0,
        "topics": {},
    }
    for topic in TOPICS:
        target = baseline.TARGET_FIELDS[topic]
        rows = []
        for split, groups in SPLITS.items():
            for group in groups:
                for variant in (0, 1):
                    label = label_for(topic, variant)
                    rows.append({
                        "schema": "pui89.synthetic.structured.v1",
                        "topic_id": topic,
                        "sample_id": f"{topic}-{group}-v{variant}",
                        "scenario_group_id": group,
                        "split": split,
                        "features": {
                            "sensor_signal": float(variant * 10),
                            "sensor_mode": "normal",
                            "ground_truth_leak_probe": 999.0,
                            "occlusion_fraction": 0.5,
                            "friction_coefficient": 0.4,
                            "sensor_fault": "stuck",
                            "injected_fault": "dropout",
                            "imu_fault": "bias",
                        },
                        "ground_truth": {target: label},
                        "ground_truth_provenance": {
                            "source": "deterministic_generator_state_and_rules",
                            "rationale": "unit-test fixture",
                            "human_annotation": False,
                            "manual_correction": False,
                            "ai_pseudo_label": False,
                        },
                        "evidence_class": "SYNTHETIC_ONLY",
                        "physical_validated": False,
                    })
        path = root / f"{topic}.jsonl"
        raw = "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode()
        path.write_bytes(raw)
        manifest["topics"][topic] = {
            "path": path.name,
            "records": len(rows),
            "sha256": hashlib.sha256(raw).hexdigest(),
        }
        manifest["total_records"] += len(rows)
    (root / "manifest.json").write_text(json.dumps(manifest, sort_keys=True), encoding="utf-8")
    return manifest


class NativeStructuredBaselineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.manifest = build_dataset(self.root)

    def tearDown(self):
        self.temp.cleanup()

    def test_native_schema_loads_all_twelve_topics(self):
        manifest, digest, rows = baseline._load_and_verify(self.root)
        self.assertEqual(len(digest), 64)
        self.assertEqual(set(rows), set(TOPICS))
        self.assertEqual(sum(len(value) for value in rows.values()), 12 * 12)

    def test_all_twelve_topic_baselines_are_evaluable(self):
        _, _, rows = baseline._load_and_verify(self.root)
        for topic in TOPICS:
            with self.subTest(topic=topic):
                result = baseline._score_topic(rows[topic], topic)
                self.assertEqual(result["status"], "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY")
                self.assertGreater(result["train_known_records"], 0)
                self.assertGreater(result["test_known_records"], 0)
                self.assertEqual(result["test_label_coverage"], 1.0)
                for forbidden in ("ground_truth_leak_probe", "occlusion_fraction",
                                  "friction_coefficient", "sensor_fault",
                                  "injected_fault", "imu_fault"):
                    self.assertIn(forbidden, result["excluded_leakage_features"])
                self.assertEqual(result["feature_count"], 2)
                if topic == "H01":
                    self.assertIsNotNone(result["numeric_mae"])
                    self.assertIsNotNone(result["occupied_f1"])

    def test_scenario_group_leakage_is_rejected(self):
        path = self.root / "C01.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        rows[0]["split"] = "test" if rows[0]["split"] == "train" else "train"
        raw = "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode()
        path.write_bytes(raw)
        self.manifest["topics"]["C01"]["sha256"] = hashlib.sha256(raw).hexdigest()
        (self.root / "manifest.json").write_text(json.dumps(self.manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "scenario-group split leakage"):
            baseline._load_and_verify(self.root)

    def test_pseudo_label_provenance_is_rejected(self):
        path = self.root / "H02.jsonl"
        rows = [json.loads(line) for line in path.read_text().splitlines()]
        rows[0]["ground_truth_provenance"]["ai_pseudo_label"] = True
        raw = "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode()
        path.write_bytes(raw)
        self.manifest["topics"]["H02"]["sha256"] = hashlib.sha256(raw).hexdigest()
        (self.root / "manifest.json").write_text(json.dumps(self.manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "forbidden label source"):
            baseline._load_and_verify(self.root)

    def test_hash_mismatch_is_rejected(self):
        path = self.root / "M02.jsonl"
        path.write_text(path.read_text() + "{}\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "SHA-256 mismatch"):
            baseline._load_and_verify(self.root)


if __name__ == "__main__":
    unittest.main(verbosity=2)
