"""Defensive-only runtime security primitives for PUI89.

This module is deliberately offline and read-only. It does not scan networks,
execute commands, exploit vulnerabilities, modify systems, or call AI services.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
import hashlib
import json
import re
from typing import Any, Iterable


SENSITIVE_PATTERNS = (
    re.compile(r"(?i)(password|passwd|token|api[_-]?key|secret)\s*[:=]\s*[^\s,;]+"),
    re.compile(r"(?i)bearer\s+[A-Za-z0-9._~+/-]+=*"),
)


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def parse_time(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamps must include a timezone")
    return parsed.astimezone(timezone.utc)


def redact(text: str) -> str:
    """Conservative redaction for common secret-like log fragments."""
    result = text
    for pattern in SENSITIVE_PATTERNS:
        result = pattern.sub("[REDACTED]", result)
    return result


@dataclass(frozen=True)
class AssetAuthorization:
    asset_id: str
    owner: str
    scope: str
    approved_by: str
    approved_at: str
    expires_at: str
    allowed_operations: tuple[str, ...] = ("read_telemetry",)

    def permits(self, asset_id: str, operation: str, now: datetime | None = None) -> bool:
        if not all((self.asset_id, self.owner, self.scope, self.approved_by)):
            return False
        try:
            expiry = parse_time(self.expires_at)
            start = parse_time(self.approved_at)
        except (TypeError, ValueError):
            return False
        current = now or utc_now()
        return (
            asset_id == self.asset_id
            and start <= current < expiry
            and operation in self.allowed_operations
            and operation == "read_telemetry"
        )


@dataclass(frozen=True)
class Observation:
    asset_id: str
    source_id: str
    observed_at: str
    event_type: str
    value: str
    integrity_sha256: str
    provenance: str

    @classmethod
    def from_payload(cls, payload: dict[str, Any]) -> "Observation":
        required = ("asset_id", "source_id", "observed_at", "event_type", "value", "integrity_sha256", "provenance")
        missing = [key for key in required if not payload.get(key)]
        if missing:
            raise ValueError("missing required observation fields: " + ", ".join(missing))
        parse_time(str(payload["observed_at"]))
        value = str(payload["value"])
        digest = hashlib.sha256(value.encode("utf-8")).hexdigest()
        if digest.lower() != str(payload["integrity_sha256"]).lower():
            raise ValueError("observation integrity hash mismatch")
        return cls(
            asset_id=str(payload["asset_id"]),
            source_id=str(payload["source_id"]),
            observed_at=str(payload["observed_at"]),
            event_type=str(payload["event_type"]),
            value=redact(value),
            integrity_sha256=digest,
            provenance=str(payload["provenance"]),
        )


@dataclass
class RuntimeState:
    asset_id: str
    observations: list[Observation] = field(default_factory=list)
    conflicts: list[str] = field(default_factory=list)
    unknowns: list[str] = field(default_factory=list)

    def add(self, observation: Observation) -> None:
        if observation.asset_id != self.asset_id:
            raise ValueError("observation belongs to a different asset")
        self.observations.append(observation)
        same_type = [o for o in self.observations[:-1] if o.event_type == observation.event_type]
        if same_type and any(o.value != observation.value for o in same_type):
            self.conflicts.append(f"conflicting observations for event_type={observation.event_type}")


@dataclass(frozen=True)
class ActionProposal:
    proposal_id: str
    asset_id: str
    objective: str
    rationale: str
    evidence_hashes: tuple[str, ...]
    risk: str
    rollback: str
    execution_authorized: bool = False
    requires_human_approval: bool = True
    status: str = "PROPOSED"

    def __post_init__(self) -> None:
        if self.execution_authorized:
            raise ValueError("AI-generated proposals cannot authorize execution")
        if not self.requires_human_approval:
            raise ValueError("human approval is mandatory for consequential actions")


def authorize_read(
    authorization: AssetAuthorization | None,
    asset_id: str,
    now: datetime | None = None,
) -> tuple[bool, str]:
    if authorization is None:
        return False, "DENY: no asset authorization"
    if not authorization.permits(asset_id, "read_telemetry", now):
        return False, "DENY: asset, scope, operation or authorization window is invalid"
    return True, "ALLOW: read-only telemetry"


def assess_observations(
    asset_id: str,
    authorization: AssetAuthorization | None,
    payloads: Iterable[dict[str, Any]],
    now: datetime | None = None,
) -> dict[str, Any]:
    """Validate an authorized, caller-supplied telemetry batch; never collects telemetry."""
    allowed, decision = authorize_read(authorization, asset_id, now)
    if not allowed:
        return {"status": "DENIED", "decision": decision, "observations": [], "conflicts": []}

    state = RuntimeState(asset_id=asset_id)
    rejected: list[dict[str, str]] = []
    for index, payload in enumerate(payloads):
        try:
            observation = Observation.from_payload(payload)
            state.add(observation)
        except (TypeError, ValueError) as exc:
            rejected.append({"index": str(index), "reason": str(exc)})

    status = "INCOMPLETE" if rejected or not state.observations or state.conflicts else "OBSERVED"
    return {
        "status": status,
        "decision": decision,
        "asset_id": asset_id,
        "observations": [asdict(item) for item in state.observations],
        "conflicts": state.conflicts,
        "rejected": rejected,
        "unknowns": state.unknowns,
    }


def evidence_sha256(record: dict[str, Any]) -> str:
    """Stable digest for a JSON-serializable evidence record."""
    encoded = json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def make_proposal(
    proposal_id: str,
    asset_id: str,
    objective: str,
    rationale: str,
    evidence_hashes: Iterable[str],
    risk: str,
    rollback: str,
) -> ActionProposal:
    hashes = tuple(evidence_hashes)
    if not hashes or any(not re.fullmatch(r"[0-9a-f]{64}", item) for item in hashes):
        raise ValueError("at least one valid SHA-256 evidence hash is required")
    return ActionProposal(proposal_id, asset_id, objective, rationale, hashes, risk, rollback)


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser(description="PUI89 offline defensive telemetry validator")
    parser.add_argument("--version", action="version", version="pui89-defensive-runtime 0.1.0")
    parser.parse_args()
    print("This module is a library-first, offline validator. Import assess_observations(); no telemetry is collected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
