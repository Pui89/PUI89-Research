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
