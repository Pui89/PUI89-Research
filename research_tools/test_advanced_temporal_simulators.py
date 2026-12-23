#!/usr/bin/env python3
"""Contract and integrity tests for temporal synthetic simulators."""
from __future__ import annotations
import contextlib
import io
import json
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
import advanced_temporal_simulators as suite


class AdvancedTemporalSimulatorTests(unittest.TestCase):
    def test_all_five_topic_generators_are_deterministic(self):
        for topic in suite.TOPICS:
            with self.subTest(topic=topic):
                a = suite.make_record(topic, 7, 8901, 64)
                b = suite.make_record(topic, 7, 8901, 64)
                self.assertEqual(a, b)
                self.assertEqual(a["schema"], suite.SCHEMA)
                self.assertEqual(a["topic_id"], topic)
                self.assertEqual(a["evidence_class"], "SYNTHETIC_ONLY")
                self.assertIs(a["physical_validated"], False)
                self.assertIs(a["ground_truth_provenance"]["human_annotation"], False)
                self.assertIs(a["ground_truth_provenance"]["manual_correction"], False)
                self.assertIs(a["ground_truth_provenance"]["ai_pseudo_label"], False)
                self.assertNotIn("sensor_fault_state", a["features"])
                self.assertNotIn("injected_fault", a["features"])

    def test_s02_has_three_mixed_sensor_axes_and_separate_source_oracles(self):
        row = suite.make_record("S02", 1, 123, 64)
        self.assertEqual(len(row["features"]["sensor_axes"]), 3)
        self.assertTrue(all(len(axis) == 64 for axis in row["features"]["sensor_axes"]))
        self.assertEqual(set(row["ground_truth"]["source_waveforms"]),
                         {"terrain", "gait", "motor", "fault"})

    def test_n01_event_boundaries_cover_the_sequence(self):
        row = suite.make_record("N01", 2, 123, 64)
        gt = row["ground_truth"]
        self.assertEqual(len(gt["frame_event_labels"]), 64)
        self.assertEqual(gt["event_boundaries"][0]["start_index"], 0)
        self.assertEqual(gt["event_boundaries"][-1]["end_index"], 64)
        for left, right in zip(gt["event_boundaries"], gt["event_boundaries"][1:]):
            self.assertEqual(left["end_index"], right["start_index"])

    def test_v02_and_m02_emit_time_aligned_oracle_sequences(self):
        v = suite.make_record("V02", 3, 123, 64)
        m = suite.make_record("M02", 4, 123, 64)
        self.assertEqual(len(v["features"]["timestamps_ms"]), 64)
        self.assertEqual(len(v["ground_truth"]["risk_state_sequence"]), 64)
        self.assertEqual(len(m["features"]["imu_roll_measured_rad"]), 64)
        self.assertEqual(len(m["ground_truth"]["stability_state"]), 64)

    def test_generator_and_strict_audit(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "temporal"
            code = suite.generate(Namespace(output_dir=str(root), seed=8901,
                                             scenarios=20, steps=32))
            self.assertEqual(code, 0)
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                audit_code = suite.audit(Namespace(dataset_dir=str(root)))
            report = json.loads(output.getvalue())
            self.assertEqual(audit_code, 0)
            self.assertEqual(report["status"], "PASS")
            self.assertEqual(report["topics"], 5)
            self.assertEqual(report["records_audited"], 100)


if __name__ == "__main__":
    unittest.main(verbosity=2)
