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
