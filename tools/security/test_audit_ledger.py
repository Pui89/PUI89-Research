import copy
import unittest

from audit_ledger import AuditLedger, build_evidence_passport, verify_passport


TS = "2026-12-16T12:00:00Z"
HASH = "a" * 64


class AuditLedgerTests(unittest.TestCase):
    def test_append_and_verify_chain(self):
        ledger = AuditLedger()
        ledger.append("NOTE", "operator", "HUMAN", TS, {"message": "review started"})
        ledger.append("FINDING", "detector", "SYSTEM", TS, {"finding_id": "F-1"})
        result = ledger.verify()
        self.assertTrue(result["valid"])
        self.assertEqual(result["event_count"], 2)

    def test_tampered_payload_detected_on_import(self):
        ledger = AuditLedger()
        ledger.append("NOTE", "operator", "HUMAN", TS, {"message": "original"})
        records = ledger.export_records()
        records[0]["payload"]["message"] = "tampered"
        with self.assertRaises(ValueError):
            AuditLedger.from_records(records)

    def test_broken_previous_hash_detected(self):
        ledger = AuditLedger()
        ledger.append("NOTE", "operator", "HUMAN", TS, {"message": "one"})
        ledger.append("NOTE", "operator", "HUMAN", TS, {"message": "two"})
        records = ledger.export_records()
        records[1]["previous_hash"] = "f" * 64
        with self.assertRaises(ValueError):
            AuditLedger.from_records(records)

    def test_duplicate_event_id_rejected(self):
        ledger = AuditLedger()
        ledger.append("NOTE", "operator", "HUMAN", TS, {}, event_id="same")
        with self.assertRaises(ValueError):
            ledger.append("NOTE", "operator", "HUMAN", TS, {}, event_id="same")

    def test_naive_timestamp_rejected(self):
        ledger = AuditLedger()
        with self.assertRaises(ValueError):
            ledger.append("NOTE", "operator", "HUMAN", "2026-12-16T12:00:00", {})

    def test_ai_cannot_record_human_approval(self):
        ledger = AuditLedger()
        with self.assertRaises(ValueError):
            ledger.append("APPROVAL", "assistant", "MODEL", TS,
                          {"decision": "APPROVED", "proposal_id": "P-1", "scope": "test"})

    def test_approval_requires_scope_and_decision(self):
        ledger = AuditLedger()
        with self.assertRaises(ValueError):
            ledger.append("APPROVAL", "reviewer", "HUMAN", TS,
                          {"decision": "APPROVED", "proposal_id": "P-1"})

    def test_sensitive_field_name_rejected(self):
        ledger = AuditLedger()
        with self.assertRaises(ValueError):
            ledger.append("NOTE", "operator", "HUMAN", TS, {"api_key": "do-not-store"})

    def test_invalid_test_result_rejected(self):
        ledger = AuditLedger()
        with self.assertRaises(ValueError):
            ledger.append("TEST_RESULT", "runner", "SYSTEM", TS,
                          {"result": "SUCCESS", "test_id": "T-1", "evidence_sha256": HASH})

    def test_events_property_is_detached(self):
        ledger = AuditLedger()
        ledger.append("NOTE", "operator", "HUMAN", TS, {"message": "stored"})
        exposed = ledger.events
        exposed[0].payload["message"] = "external mutation"
        self.assertTrue(ledger.verify()["valid"])
        self.assertEqual(ledger.events[0].payload["message"], "stored")

    def test_export_is_detached(self):
        ledger = AuditLedger()
        ledger.append("NOTE", "operator", "HUMAN", TS, {"message": "stored"})
        exported = ledger.export_records()
        exported[0]["payload"]["message"] = "changed outside"
        self.assertTrue(ledger.verify()["valid"])

    def test_passport_stays_not_verified_without_all_gates(self):
        passport = build_evidence_passport(
            passport_id="EP-1", asset_id="lab-1", claim="synthetic test claim",
            evidence_items=[{"kind": "test-log", "source_ref": "fixture-1", "sha256": HASH}],
            test_result="PASS",
        )
        self.assertEqual(passport["status"], "NOT_VERIFIED")
        self.assertTrue(verify_passport(passport))

    def test_passport_verified_only_when_all_gates_true(self):
        passport = build_evidence_passport(
            passport_id="EP-2", asset_id="lab-1", claim="reviewed synthetic claim",
            evidence_items=[{"kind": "test-log", "source_ref": "fixture-1", "sha256": HASH}],
            human_approval=True, test_result="PASS",
            independent_review=True, provenance_complete=True,
        )
        self.assertEqual(passport["status"], "VERIFIED")
        self.assertTrue(verify_passport(passport))

    def test_passport_tampering_detected(self):
        passport = build_evidence_passport(
            passport_id="EP-3", asset_id="lab-1", claim="claim",
            evidence_items=[{"kind": "log", "source_ref": "x", "sha256": HASH}],
        )
        altered = copy.deepcopy(passport)
        altered["claim"] = "changed"
        self.assertFalse(verify_passport(altered))

    def test_passport_rejects_invalid_hash(self):
        with self.assertRaises(ValueError):
            build_evidence_passport(
                passport_id="EP-4", asset_id="lab-1", claim="claim",
                evidence_items=[{"kind": "log", "source_ref": "x", "sha256": "bad"}],
            )


if __name__ == "__main__":
    unittest.main()
