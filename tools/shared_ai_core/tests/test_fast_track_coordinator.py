"""Contract tests for the PUI89 fast-track parallel coordinator."""
import json
import unittest
from pathlib import Path
from tools.shared_ai_core.fast_track_coordinator import (
    REQUIRED_EXECUTION_GATES, build_execution_blueprint, build_packets,
    execution_gate_report, run_parallel_screening, validate_portfolio,
)
from tools.shared_ai_core.pipeline_registry import PRODUCTS as PIPELINE_PRODUCTS

ROOT = Path(__file__).resolve().parents[3]
PORTFOLIO = ROOT / "tools" / "shared_ai_core" / "portfolio_12x6.json"

class FastTrackCoordinatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.portfolio = json.loads(PORTFOLIO.read_text(encoding="utf-8"))

    def test_builds_exactly_72_unique_workstreams(self):
        packets = build_packets(self.portfolio)
        self.assertEqual(72, len(packets))
        self.assertEqual(72, len({p.workstream_id for p in packets}))
        self.assertEqual(72, len({(p.product, p.topic_id) for p in packets}))

    def test_separates_primary_and_adaptation_lanes(self):
        plan = build_execution_blueprint(self.portfolio)
        self.assertEqual(12, plan["lanes"]["PRIMARY_FAST_TRACK"])
        self.assertEqual(60, plan["lanes"]["ADAPTATION_GATE"])
        self.assertTrue(all(
            p["next_action"] == "parallel_adaptation_screen"
            for p in plan["packets"] if p["lane"] == "ADAPTATION_GATE"
        ))

    def test_rejects_incomplete_matrix(self):
        broken = dict(self.portfolio)
        broken["workstreams"] = self.portfolio["workstreams"][:-1]
        with self.assertRaises(ValueError):
            validate_portfolio(broken)

    def test_pipeline_registry_uses_exact_canonical_product_names(self):
        self.assertEqual(tuple(self.portfolio["products"]), PIPELINE_PRODUCTS)

    def test_rejects_incorrect_topic_owner_mapping(self):
        broken = json.loads(json.dumps(self.portfolio))
        broken["workstreams"][0]["topic_owner_product"] = "AI HOME"
        with self.assertRaises(ValueError):
            validate_portfolio(broken)

    def test_rejects_owner_lane_mismatch(self):
        broken = json.loads(json.dumps(self.portfolio))
        non_owner = next(w for w in broken["workstreams"] if w["applicability"] == "ADAPTATION_REVIEW_REQUIRED")
        non_owner["applicability"] = "PRIMARY"
        with self.assertRaises(ValueError):
            validate_portfolio(broken)

    def test_rejects_worker_count_outside_72_ceiling(self):
        with self.assertRaises(ValueError):
            build_execution_blueprint(self.portfolio, max_workers=73)
        with self.assertRaises(ValueError):
            build_execution_blueprint(self.portfolio, max_workers=0)

    def test_all_execution_gates_are_required(self):
        report = execution_gate_report({})
        self.assertFalse(report["execution_authorized"])
        self.assertEqual(list(REQUIRED_EXECUTION_GATES), report["blocked"])
        approved = {gate: True for gate in REQUIRED_EXECUTION_GATES}
        self.assertTrue(execution_gate_report(approved)["execution_authorized"])

    def test_parallel_screening_keeps_progress_when_one_packet_fails(self):
        packets = build_packets(self.portfolio)[:4]
        def screen(packet):
            if packet.workstream_id == packets[1].workstream_id:
                raise RuntimeError("fixture failure")
            return {"screened": packet.topic_id}
        result = run_parallel_screening(packets, screen, max_workers=4)
        self.assertEqual((4, 3, 1), (
            result["submitted"], result["completed"], result["failed"]
        ))
        self.assertFalse(result["training_started"])
        self.assertFalse(result["dataset_download_started"])

if __name__ == "__main__":
    unittest.main()
