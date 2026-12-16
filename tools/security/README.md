# PUI89 Defensive Runtime Security (offline, read-only)

This package provides an initial defensive implementation for caller-supplied telemetry.
It does not scan networks, execute commands, exploit vulnerabilities, patch systems,
collect telemetry, or call external services.

## Quick start

Run the standard-library tests from this directory:

```bash
python -m unittest -v
```

Import the validator in a local Python project:

```python
from defensive_runtime import assess_observations, AssetAuthorization

# Supply an explicitly approved asset record and caller-collected, sanitized
# telemetry payloads. See test_defensive_runtime.py for synthetic examples.
```

## Safety contract

- Missing, expired, mismatched or insufficient authorization is denied.
- Only read-only telemetry is accepted by the authorization helper.
- Every observation requires timezone-aware timestamps, provenance and a valid SHA-256.
- Conflicting observations are retained and reported as INCOMPLETE.
- Common secret-like values are redacted before returning observation text.
- Action proposals are advisory only and cannot set execution_authorized=true.
- No network, shell, filesystem mutation or model/API dependency is present.

## Status

Code and tests are added, but execution in the repository's CI or a maintainer's
local environment is not claimed by this commit. The module is a first offline
foundation, not a complete monitoring product or security certification.

## Deterministic detection policy

`detection_policy.py` evaluates caller-supplied event records against declarative,
exact-match rules. A match produces a finding marked `REVIEW_REQUIRED` with
`automated_action=NONE`. Unmatched or malformed events remain `INCOMPLETE`;
they are never interpreted as proof that an asset is safe.

The rule format contains exactly `rule_id`, `event_type`, `expected_value`,
`severity`, and `description`. It does not accept shell commands, expressions,
scripts, remediation instructions, or arbitrary executable content.

Run both test modules from this directory:

```bash
python -m unittest -v
```

The detection policy and its tests are committed as source only. They have not
been executed in CI or claimed as passing.

## Evidence & audit engine

`audit_ledger.py` provides an append-only in-memory SHA-256 hash chain, strict
event schemas for human approvals and test results, detached JSON export/import
with chain verification, and a conservative Evidence Passport builder.

Important limits:
- The ledger is in-memory; it does not write files or provide durable storage.
- Hash chaining is tamper-evident only when compared with a trusted prior digest.
  It is not a digital signature, trusted timestamp, or legal non-repudiation.
- Human approval events must be attributed to a HUMAN actor; a MODEL actor is
  rejected for approval events.
- A passport remains `NOT_VERIFIED` unless human approval, a passing test,
  independent review and complete provenance are all explicitly supplied.
- `VERIFIED` is an evidence-gate label, not a security certification.
- Callers remain responsible for sanitizing event values; obvious sensitive
  field names are rejected before recording.

Run all synthetic test modules from this directory:

```bash
python -m unittest -v
```

The audit engine and tests are committed as source only; test execution is not
claimed by this change.
