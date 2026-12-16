"""Tamper-evident, in-memory audit ledger and evidence passport builder.

This module is offline and append-only within one process. It does not provide
durable storage, digital signatures, trusted timestamps, or legal non-repudiation.
Callers must sanitize payloads before recording them.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from copy import deepcopy
from datetime import datetime, timezone
import hashlib
import json
import re
from typing import Any, Iterable


EVENT_TYPES = {
    "OBSERVATION", "FINDING", "PROPOSAL", "APPROVAL",
    "TEST_RESULT", "VALIDATION", "NOTE",
}
ACTOR_TYPES = {"HUMAN", "SYSTEM", "MODEL"}
APPROVAL_DECISIONS = {"APPROVED", "REJECTED"}


def _canonical(value: Any) -> bytes:
    try:
        text = json.dumps(value, sort_keys=True, separators=(",", ":"),
                          ensure_ascii=False, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError("record must contain finite JSON-compatible values") from exc
    return text.encode("utf-8")


def _timestamp(value: str) -> str:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except (AttributeError, TypeError, ValueError) as exc:
        raise ValueError("timestamp must be ISO-8601 with timezone") from exc
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include a timezone")
    return parsed.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def _sha256(value: Any) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


def _validate_payload(event_type: str, actor_type: str, payload: dict[str, Any]) -> None:
    if not isinstance(payload, dict):
        raise ValueError("payload must be an object")
    # Reject obvious secret-bearing field names. Values must still be sanitized by caller.
    sensitive = re.compile(r"(password|passwd|token|secret|api[_-]?key|private[_-]?key)", re.I)
    if any(sensitive.search(str(key)) for key in payload):
        raise ValueError("sensitive field name rejected; sanitize before audit recording")
    if event_type == "APPROVAL":
        if actor_type != "HUMAN":
            raise ValueError("approval events must be attributed to a human actor")
        if payload.get("decision") not in APPROVAL_DECISIONS:
            raise ValueError("approval decision must be APPROVED or REJECTED")
        if not payload.get("proposal_id") or not payload.get("scope"):
            raise ValueError("approval requires proposal_id and scope")
    if event_type == "TEST_RESULT":
        if payload.get("result") not in {"PASS", "FAIL", "INCONCLUSIVE"}:
            raise ValueError("test result must be PASS, FAIL or INCONCLUSIVE")
        if not payload.get("test_id") or not payload.get("evidence_sha256"):
            raise ValueError("test result requires test_id and evidence_sha256")
        if not re.fullmatch(r"[0-9a-f]{64}", str(payload["evidence_sha256"])):
            raise ValueError("test evidence_sha256 must be lowercase SHA-256")


@dataclass(frozen=True)
class AuditEvent:
    sequence: int
    event_id: str
    event_type: str
    actor: str
    actor_type: str
    timestamp: str
    payload: dict[str, Any]
    previous_hash: str
    event_hash: str


class AuditLedger:
    """Append-only hash chain. Mutating returned dictionaries cannot mutate stored events."""

    def __init__(self) -> None:
        self._events: list[AuditEvent] = []
        self._ids: set[str] = set()

    @property
    def events(self) -> tuple[AuditEvent, ...]:
        return tuple(deepcopy(event) for event in self._events)

    def append(
        self,
        event_type: str,
        actor: str,
        actor_type: str,
        timestamp: str,
        payload: dict[str, Any],
        event_id: str | None = None,
    ) -> AuditEvent:
        event_type = str(event_type).upper()
        actor_type = str(actor_type).upper()
        if event_type not in EVENT_TYPES:
            raise ValueError("unsupported event_type")
        if actor_type not in ACTOR_TYPES or not actor.strip():
            raise ValueError("valid actor and actor_type are required")
        normalized_time = _timestamp(timestamp)
        _validate_payload(event_type, actor_type, payload)
        safe_payload = json.loads(_canonical(payload).decode("utf-8"))
        identifier = event_id or f"evt-{len(self._events) + 1:06d}"
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,127}", identifier):
            raise ValueError("invalid event_id")
        if identifier in self._ids:
            raise ValueError("duplicate event_id")

        previous = self._events[-1].event_hash if self._events else "0" * 64
        body = {
            "sequence": len(self._events) + 1,
            "event_id": identifier,
            "event_type": event_type,
            "actor": actor.strip(),
            "actor_type": actor_type,
            "timestamp": normalized_time,
            "payload": safe_payload,
            "previous_hash": previous,
        }
        event = AuditEvent(**body, event_hash=_sha256(body))
        self._events.append(event)
        self._ids.add(identifier)
        return event

    def verify(self) -> dict[str, Any]:
        previous = "0" * 64
        for index, event in enumerate(self._events, start=1):
            body = asdict(event)
            actual_hash = body.pop("event_hash")
            if event.sequence != index:
                return {"valid": False, "failed_sequence": index, "reason": "sequence mismatch"}
            if event.previous_hash != previous:
                return {"valid": False, "failed_sequence": index, "reason": "previous hash mismatch"}
            if _sha256(body) != actual_hash:
                return {"valid": False, "failed_sequence": index, "reason": "event hash mismatch"}
            previous = actual_hash
        return {"valid": True, "event_count": len(self._events),
                "head_hash": previous}

    def export_records(self) -> list[dict[str, Any]]:
        """Return detached JSON-compatible records; callers may persist them themselves."""
        return [json.loads(_canonical(asdict(event)).decode("utf-8"))
                for event in self._events]

    @classmethod
    def from_records(cls, records: Iterable[dict[str, Any]]) -> "AuditLedger":
        """Rebuild a ledger only if every supplied chain link and event hash verifies."""
        ledger = cls()
        for supplied in records:
            if not isinstance(supplied, dict):
                raise ValueError("each audit record must be an object")
            event = ledger.append(
                supplied.get("event_type", ""),
                supplied.get("actor", ""),
                supplied.get("actor_type", ""),
                supplied.get("timestamp", ""),
                supplied.get("payload", {}),
                supplied.get("event_id"),
            )
            if supplied.get("sequence") != event.sequence:
                raise ValueError("audit sequence verification failed")
            if supplied.get("previous_hash") != event.previous_hash:
                raise ValueError("audit chain link verification failed")
            if supplied.get("event_hash") != event.event_hash:
                raise ValueError("audit event hash verification failed")
        return ledger


def build_evidence_passport(
    *,
    passport_id: str,
    asset_id: str,
    claim: str,
    evidence_items: Iterable[dict[str, str]],
    human_approval: bool = False,
    test_result: str = "INCONCLUSIVE",
    independent_review: bool = False,
    provenance_complete: bool = False,
) -> dict[str, Any]:
    """Build a cautious summary; VERIFIED requires every explicit release gate."""
    if not passport_id.strip() or not asset_id.strip() or not claim.strip():
        raise ValueError("passport_id, asset_id and claim are required")
    items = [dict(item) for item in evidence_items]
    if not items:
        raise ValueError("at least one evidence item is required")
    for item in items:
        if set(item) != {"kind", "source_ref", "sha256"}:
            raise ValueError("each evidence item requires exactly kind, source_ref and sha256")
        if not all(str(item[key]).strip() for key in item):
            raise ValueError("evidence item fields must be non-empty")
        if not re.fullmatch(r"[0-9a-f]{64}", item["sha256"]):
            raise ValueError("evidence item sha256 must be lowercase SHA-256")
    if test_result not in {"PASS", "FAIL", "INCONCLUSIVE", "NOT_RUN"}:
        raise ValueError("unsupported test_result")
    gates = {
        "evidence_present": bool(items),
        "human_approval": human_approval,
        "test_passed": test_result == "PASS",
        "independent_review": independent_review,
        "provenance_complete": provenance_complete,
    }
    status = "VERIFIED" if all(gates.values()) else "NOT_VERIFIED"
    body = {
        "schema_version": "1.0",
        "passport_id": passport_id,
        "asset_id": asset_id,
        "claim": claim,
        "status": status,
        "gates": gates,
        "test_result": test_result,
        "evidence_items": items,
        "limitations": [
            "A hash detects changes relative to a trusted recorded digest; it does not prove source truth.",
            "This passport is not digitally signed and does not provide trusted timestamping.",
            "VERIFIED means the listed evidence gates were declared satisfied; it is not certification.",
        ],
    }
    body["passport_sha256"] = _sha256(body)
    return body


def verify_passport(passport: dict[str, Any]) -> bool:
    if not isinstance(passport, dict) or "passport_sha256" not in passport:
        return False
    body = dict(passport)
    supplied = body.pop("passport_sha256")
    return isinstance(supplied, str) and _sha256(body) == supplied
