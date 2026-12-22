# PUI89 Portfolio and Canonical Research Scope — 19 December 2026

**Evidence source:** `docs/q1-publication/PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md (updated on the 12-topic restoration branch)` in main commit `dd89d9e6988479df0052f30c77b8b4a66d91560c`.  
**Status:** DOCUMENTED / canonical identity and scope; not research completion.

## Portfolio invariant

PUI89 has exactly six active products and a 12-topic working research scope. N02 is provisional pending final title/scope approval and novelty review. Shared AI Core is shared infrastructure, not a seventh product.

| Product | Active topic IDs |
|---|---|
| Coconut Harvest AI | C01, C02 |
| PUI89 Sentinel | S01, S02 |
| AI HOME | H01, H02 |
| AI NOMAD | N01, N02* (provisional) |
| PUI89 AI Global SUV | V01, V02 |
| AI Step-Through Scooter | M01, M02 |

## AI NOMAD working-scope topics

**N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data** remains the established NOMAD topic.

**N02* — Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage** is restored as a provisional candidate. It separates genuine environmental changes from motion-induced sensing artefacts under low-power multimodal sensing, with explicit uncertainty and abstention.

N02* is not yet final canonical-approved or novelty-cleared. Do not revive the retired legacy N02 title “Privacy-Preserving Context-Aware Travel Environment Perception.” N01 impact exposure is not proof of physical damage; damage diagnosis requires independent physical damage ground truth.

## Ground-truth and evidence controls

The canonical registry and portfolio research governance require synthetic ground truth to remain traceable to geometry, simulator state, physics, deterministic rules and metadata. AI predictions are not ground truth. Insufficient evidence must remain UNKNOWN. No human annotation, manual label correction or pseudo-labels are allowed for ground truth.

Evidence maturity must not be overstated:
- DOCUMENTED is not IMPLEMENTED.
- IMPLEMENTED is not EXECUTED.
- Test source is not TESTED.
- Synthetic evaluation is not physical validation.
- A research prototype is not a validated product capability.

## Repository consistency item still under review

PR #232, `chore/canonical-11-topic-consistency-20261219`, concerns the earlier 11-topic migration and must be reconciled with the restored 12-topic scope before adoption. Its description says it updates English/Thai documents and runtime topic identity to the canonical eleven-topic registry, disables the legacy synthetic generator fail-closed, adds N02 retired-topic rejection and records a migration notice. The PR explicitly says tests have not been executed and no training, novelty clearance or physical validation is claimed.

**Decision:** The founder-directed 12-topic working scope supersedes the earlier 11-topic count. Treat N02 as provisional and all novelty gates as HOLD. This branch records the correction; it does not itself change main until reviewed and merged.
