# Section 1 — Correlated Temporal Trajectory Generator (N01 / N02)

**Status:** IMPLEMENTED ON FEATURE BRANCH; runtime tests NOT YET VERIFIED.  
**Coverage:** AI NOMAD N01 and N02 only. The other ten topic generators remain independent-scene datasets until topic-specific temporal dynamics are explicitly specified.

## What is implemented

`src/pui89_core/section1_temporal_trajectories.py` creates complete, correlated synthetic sequences:

- **N01:** time-aligned IMU acceleration, angular-speed and contact/impulse channels with event-conditioned frame-level states, onset/offset timing and contact consistency.
- **N02:** a lumped thermal RC process with a degraded thermal plant and healthy-reference trajectory under a shared fan command; time-series telemetry, fan power/energy, sensor fault/stale injection and UNKNOWN abstention.

Each trajectory has its own stable ID. Same seed/configuration reproduces the same JSONL bytes. A temporal validator checks sequence lengths, monotonic timestamps, contact/impulse consistency and label-policy flags. A manifest records trajectory counts, frame counts and SHA-256.

## Run from repository root

```python
from pathlib import Path
from pui89_core.section1_temporal_trajectories import (
    generate_temporal_trajectories, validate_temporal_trajectories,
    canonical_temporal_jsonl, temporal_dataset_manifest,
)
for topic in ("N01", "N02"):
    rows = generate_temporal_trajectories(topic, count=300, seed=89)
    audit = validate_temporal_trajectories(rows)
    assert audit["status"] == "PASS", audit
    out = Path("artifacts/section1_trajectories") / topic
    out.mkdir(parents=True, exist_ok=True)
    (out / "trajectories.jsonl").write_bytes(canonical_temporal_jsonl(rows))
    (out / "manifest.json").write_text(__import__("json").dumps(
        temporal_dataset_manifest(rows), sort_keys=True, indent=2
    ) + "\\n")
```

## Build datasets with frozen trajectory-level splits

The module now includes `build_temporal_trajectory_portfolio()`, which writes N01 and N02 JSONL trajectories, per-topic manifests, SHA-256 digests and train/validation/test splits grouped by complete `sequence_id`.

```python
from pui89_core.section1_temporal_trajectories import build_temporal_trajectory_portfolio
result = build_temporal_trajectory_portfolio(
    "artifacts/section1_trajectories", count=300, seed=89
)
assert result["status"] == "PASS"
```

## Scientific boundaries

These are controlled simulator trajectories, not measured physical luggage. The N02 thermal model is a declared simplified RC proxy; the N01 rigid-body event model is not calibrated to a suitcase. No physical performance, damage prevention, thermal safety, model training or novelty is claimed. The generator does not authorize training.
