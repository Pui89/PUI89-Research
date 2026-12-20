"""Tests for parallel fail-closed PUI89 evidence-readiness screening."""
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.shared_ai_core.fast_track_coordinator import REQUIRED_EXECUTION_GATES
from tools.shared_ai_core.screen_fast_track import screen_portfolio, write_atomic

ROOT = Path(__file__).resolve().parents[3]
PORTFOLIO = ROOT / "tools" / "shared_ai_core" / "portfolio_12x6.json"


class FastTrackEvidenceScreenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.portfolio = json.loads(PORTFOLIO.read_text(encoding="utf-8"))

    def test_screens_all_72_and_fails_closed_without_manifest(self):
        report = screen_portfolio(self.portfolio, {}, workers=12)
        self.assertEqual(72, report["workstreams_screened"])
        self.assertEqual(72, len({r["workstream_id"] for r in report["results"]}))
        self.assertEqual(12, report["status_counts"]["SCREENED_BLOCKED_MISSING_EVIDENCE"])
        self.assertEqual(60, report["status_counts"]["ADAPTATION_REVIEW_REQUIRED"])
        self.assertFalse(report["training_started"])

    def test_manifest_claims_need_approval_and_evidence_reference(self):
        packet_id = "WS-01-C01"
        record = {
            "approvals": {gate: True for gate in REQUIRED_EXECUTION_GATES},
            "evidence_refs": {gate: "review://fixture/" + gate for gate in REQUIRED_EXECUTION_GATES},
        }
        report = screen_portfolio(self.portfolio, {"workstreams": {packet_id: record}}, workers=4)
        item = next(r for r in report["results"] if r["workstream_id"] == packet_id)
        self.assertEqual("MANIFEST_COMPLETE_REQUIRES_INDEPENDENT_VERIFICATION", item["status"])
        self.assertFalse(item["training_authorized"])

    def test_approval_without_evidence_reference_is_blocked(self):
        packet_id = "WS-01-C01"
        record = {"approvals": {gate: True for gate in REQUIRED_EXECUTION_GATES}, "evidence_refs": {}}
        report = screen_portfolio(self.portfolio, {"workstreams": {packet_id: record}}, workers=2)
        item = next(r for r in report["results"] if r["workstream_id"] == packet_id)
        self.assertEqual("SCREENED_BLOCKED_MISSING_EVIDENCE", item["status"])

    def test_adaptation_lane_never_becomes_primary_from_manifest(self):
        report = screen_portfolio(self.portfolio, {"workstreams": {}}, workers=8)
        adaptation = [r for r in report["results"] if r["lane"] == "ADAPTATION_GATE"]
        self.assertEqual(60, len(adaptation))
        self.assertTrue(all(r["status"] == "ADAPTATION_REVIEW_REQUIRED" for r in adaptation))


    def test_atomic_writer_emits_parseable_json_with_real_newline(self):
        payload = {"status": "SCREENING_COMPLETE", "workstreams": 72}
        with TemporaryDirectory() as directory:
            target = Path(directory) / "nested" / "screening.json"
            write_atomic(target, payload)
            raw = target.read_bytes()
            self.assertTrue(raw.endswith(b"\n"))
            self.assertEqual(payload, json.loads(raw.decode("utf-8")))

    def test_worker_limit_is_enforced(self):
        with self.assertRaises(ValueError):
            screen_portfolio(self.portfolio, {}, workers=73)


if __name__ == "__main__":
    unittest.main()
