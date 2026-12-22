"""Deterministic, advisory-only security event policy evaluation.

No network access, code execution, mutation, or automated response is performed.
Rules are declarative exact-match predicates; unknown conditions stay unknown.
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import json
import re
from typing import Any, Iterable


SEVERITIES = {"INFO", "LOW", "MEDIUM", "HIGH", "CRITICAL"}
REQUIRED_RULE_FIELDS = {"rule_id", "event_type", "expected_value", "severity", "description"}


@dataclass(frozen=True)
class DetectionRule:
    rule_id: str
    event_type: str
    expected_value: str
    severity: str
    description: str

    @classmethod
    def from_dict(cls, item: dict[str, Any]) -> "DetectionRule":
        if not isinstance(item, dict) or set(item) != REQUIRED_RULE_FIELDS:
            raise ValueError("rule must contain exactly: " + ", ".join(sorted(REQUIRED_RULE_FIELDS)))
        values = {key: str(item[key]).strip() for key in REQUIRED_RULE_FIELDS}
        if not all(values.values()):
            raise ValueError("rule fields must be non-empty")
        if not re.fullmatch(r"[A-Z0-9][A-Z0-9_.-]{1,63}", values["rule_id"]):
            raise ValueError("invalid rule_id")
        if values["severity"] not in SEVERITIES:
            raise ValueError("unsupported severity")
        return cls(**values)


def load_rules(records: Iterable[dict[str, Any]]) -> tuple[DetectionRule, ...]:
    """Validate declarative rules and reject duplicate identifiers."""
    rules = tuple(DetectionRule.from_dict(record) for record in records)
    identifiers = [rule.rule_id for rule in rules]
    if len(identifiers) != len(set(identifiers)):
        raise ValueError("duplicate rule_id")
    return rules


def evaluate_events(
    events: Iterable[dict[str, Any]],
    rules: Iterable[DetectionRule],
    *,
    authorized_asset_id: str,
) -> dict[str, Any]:
    """Evaluate already-authorized, caller-supplied events; never collect or act."""
    if not authorized_asset_id:
        return {"status": "DENIED", "findings": [], "unknowns": ["missing authorized asset id"]}
    rule_set = tuple(rules)
    findings: list[dict[str, str]] = []
    unknowns: list[dict[str, str]] = []
    seen: set[str] = set()

    for index, event in enumerate(events):
        if not isinstance(event, dict):
            unknowns.append({"index": str(index), "reason": "event is not an object"})
            continue
        asset_id = str(event.get("asset_id", ""))
        event_type = str(event.get("event_type", ""))
        value = str(event.get("value", ""))
        if asset_id != authorized_asset_id:
            unknowns.append({"index": str(index), "reason": "asset mismatch or missing asset id"})
            continue
        if not event_type or "value" not in event:
            unknowns.append({"index": str(index), "reason": "missing event_type or value"})
            continue

        matches = [rule for rule in rule_set
                   if rule.event_type == event_type and rule.expected_value == value]
        if not matches:
            unknowns.append({"index": str(index), "reason": "no applicable deterministic rule"})
            continue

        for rule in matches:
            fingerprint = hashlib.sha256(
                json.dumps(
                    {"asset_id": asset_id, "event_type": event_type, "value": value,
                     "rule_id": rule.rule_id, "index": index},
                    sort_keys=True, separators=(",", ":"),
                ).encode("utf-8")
            ).hexdigest()
            if fingerprint in seen:
                continue
            seen.add(fingerprint)
            findings.append({
                "rule_id": rule.rule_id,
                "asset_id": asset_id,
                "event_type": event_type,
                "severity": rule.severity,
                "description": rule.description,
                "evidence_sha256": fingerprint,
                "status": "REVIEW_REQUIRED",
                "automated_action": "NONE",
            })

    status = "REVIEW_REQUIRED" if findings else ("INCOMPLETE" if unknowns else "NO_MATCH")
    return {"status": status, "findings": findings, "unknowns": unknowns}
