"""Tests for the full-speed PUI89 6×12 local launcher."""
import unittest
from argparse import Namespace
from pathlib import Path
from research_tools.run_pui89_fast_track_6x12 import (
    EXPECTED_WORKSTREAMS, build_command, validate_registry,
)


def fixture_registry():
    products = [
        "Coconut Harvest AI", "PUI89 Sentinel", "AI HOME",
        "AI NOMAD", "PUI89 AI Global SUV", "AI Step-Through Scooter",
    ]
    mapping = {
        "C01": products[0], "C02": products[0], "S01": products[1], "S02": products[1],
        "H01": products[2], "H02": products[2], "N01": products[3], "N02": products[3],
        "V01": products[4], "V02": products[4], "M01": products[5], "M02": products[5],
    }
    return {
        "products": products,
        "topics": [{"id": topic, "product": product} for topic, product in mapping.items()],
        "workstreams": [
            {"product": product, "topic_id": topic}
            for product in products for topic in mapping
        ],
    }


class FastTrackLauncherTests(unittest.TestCase):
    def test_validates_all_72_pairs(self):
        result = validate_registry(fixture_registry())
        self.assertEqual(6, result["products"])
        self.assertEqual(12, result["topics"])
        self.assertEqual(EXPECTED_WORKSTREAMS, result["workstreams"])
        self.assertEqual("PASS", result["coverage"])

    def test_rejects_missing_workstream(self):
        registry = fixture_registry()
        registry["workstreams"].pop()
        with self.assertRaises(ValueError):
            validate_registry(registry)

    def test_rejects_topic_product_mapping_drift(self):
        registry = fixture_registry()
        registry["topics"][0]["product"] = "AI HOME"
        with self.assertRaises(ValueError):
            validate_registry(registry)

    def test_command_uses_all_12_workers_and_no_baseline_by_default(self):
        args = Namespace(
            output_dir=Path("runs/test"), count=1200, seed=8901, timeout=1800,
            authorize_synthetic_baseline=False,
        )
        command = build_command(args)
        self.assertIn("12", command)
        self.assertNotIn("--authorize-synthetic-baseline", command)


if __name__ == "__main__":
    unittest.main()
