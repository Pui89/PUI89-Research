import hashlib
import unittest
from datetime import datetime, timezone

from defensive_runtime import (
    ActionProposal, AssetAuthorization, Observation, assess_observations,
    evidence_sha256, make_proposal, redact,
)


NOW = datetime(2026, 12, 16, 12, 0, tzinfo=timezone.utc)
AUTH = AssetAuthorization(
    asset_id="pui89-lab-01",
    owner="PUI89",
    scope="local synthetic fixture only",
    approved_by="human-owner",
    approved_at="2026-12-16T00:00:00Z",
    expires_at="2026-12-17T00:00:00Z",
)


def payload(value="service=healthy"):
    return {
        "asset_id": "pui89-lab-01",
        "source_id": "synthetic-test",
        "observed_at": "2026-12-16T11:59:00Z",
        "event_type": "service_status",
        "value": value,
        "integrity_sha256": hashlib.sha256(value.encode()).hexdigest(),
        "provenance": "synthetic fixture",
    }


class DefensiveRuntimeTests(unittest.TestCase):
    def test_missing_authorization_fails_closed(self):
        result = assess_observations("pui89-lab-01", None, [payload()], NOW)
        self.assertEqual(result["status"], "DENIED")
        self.assertEqual(result["observations"], [])

    def test_wrong_asset_is_denied(self):
        result = assess_observations("other-asset", AUTH, [payload()], NOW)
        self.assertEqual(result["status"], "DENIED")

    def test_expired_authorization_is_denied(self):
        result = assess_observations(
            "pui89-lab-01", AUTH, [payload()],
            datetime(2027, 1, 1, tzinfo=timezone.utc),
        )
        self.assertEqual(result["status"], "DENIED")

    def test_observation_hash_mismatch_is_rejected(self):
        bad = payload()
        bad["integrity_sha256"] = "0" * 64
        result = assess_observations("pui89-lab-01", AUTH, [bad], NOW)
        self.assertEqual(result["status"], "INCOMPLETE")
        self.assertIn("hash mismatch", result["rejected"][0]["reason"])

    def test_missing_timestamp_is_rejected(self):
        bad = payload()
        bad["observed_at"] = ""
        result = assess_observations("pui89-lab-01", AUTH, [bad], NOW)
        self.assertEqual(result["status"], "INCOMPLETE")

    def test_conflicting_values_are_preserved(self):
        result = assess_observations(
            "pui89-lab-01", AUTH, [payload("healthy"), payload("degraded")], NOW
        )
        self.assertEqual(result["status"], "INCOMPLETE")
        self.assertEqual(len(result["conflicts"]), 1)

    def test_secrets_are_redacted(self):
        self.assertIn("[REDACTED]", redact("api_key=abc123"))
        self.assertNotIn("abc123", redact("api_key=abc123"))

    def test_proposal_is_advisory_only(self):
        digest = evidence_sha256({"finding": "synthetic"})
        proposal = make_proposal("p-1", "pui89-lab-01", "review patch", "test rationale",
                                 [digest], "low", "restore previous config")
        self.assertFalse(proposal.execution_authorized)
        self.assertTrue(proposal.requires_human_approval)

    def test_proposal_cannot_authorize_execution(self):
        with self.assertRaises(ValueError):
            ActionProposal("p-2", "asset", "objective", "rationale", ("a" * 64,),
                           "high", "rollback", execution_authorized=True)

    def test_proposal_requires_evidence_hash(self):
        with self.assertRaises(ValueError):
            make_proposal("p-3", "asset", "objective", "rationale", [], "low", "rollback")

    def test_naive_timestamp_rejected(self):
        bad = payload()
        bad["observed_at"] = "2026-12-16T11:59:00"
        with self.assertRaises(ValueError):
            Observation.from_payload(bad)


if __name__ == "__main__":
    unittest.main()
