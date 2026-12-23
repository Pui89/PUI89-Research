#!/usr/bin/env python3
"""Contract tests for deterministic synthetic generator outputs across 12 topics."""
from __future__ import annotations

import random
import unittest

import parallel_synthetic_engine as engine


class SyntheticGeneratorContractTests(unittest.TestCase):
    def test_canonical_topic_registry_is_exactly_twelve(self):
        self.assertEqual(set(engine.TOPICS), {
            "C01", "C02", "S01", "S02", "H01", "H02",
            "N01", "N02", "V01", "V02", "M01", "M02",
        })

    def test_all_topics_emit_deterministic_provenance_and_evidence_flags(self):
        for topic in sorted(engine.TOPICS):
            with self.subTest(topic=topic):
                first = engine.make_record(topic, 7, 2, random.Random(8901))
                second = engine.make_record(topic, 7, 2, random.Random(8901))
                self.assertEqual(first, second)
                self.assertEqual(first["schema"], engine.SCHEMA)
                self.assertEqual(first["topic_id"], topic)
                self.assertEqual(first["evidence_class"], "SYNTHETIC_ONLY")
                self.assertIs(first["physical_validated"], False)
                provenance = first["ground_truth_provenance"]
                self.assertEqual(provenance["source"], "deterministic_generator_state_and_rules")
                self.assertIs(provenance["human_annotation"], False)
                self.assertIs(provenance["manual_correction"], False)
                self.assertIs(provenance["ai_pseudo_label"], False)
                self.assertTrue(first["features"])
                self.assertIsNotNone(first["ground_truth"])

    def test_group_split_is_stable(self):
        for topic in sorted(engine.TOPICS):
            group = f"{topic}-scene-000007"
            self.assertEqual(engine.split_for_group(group), engine.split_for_group(group))

    def test_c01_is_observable_appearance_not_biological_maturity(self):
        row = engine.make_record("C01", 3, 1, random.Random(123))
        self.assertIn(row["ground_truth"], {
            "green-dominant", "yellow-dominant", "brown-dominant", "mixed-or-uncertain"
        })
        self.assertIn("not maturity", row["ground_truth_provenance"]["rationale"].lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
