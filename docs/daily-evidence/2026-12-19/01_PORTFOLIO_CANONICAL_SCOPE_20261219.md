# PUI89 Portfolio and Canonical Research Scope — 19 December 2026

**Evidence source:** `docs/q1-publication/PUI89_CANONICAL_11_TOPIC_REGISTRY_20261218.md` in main commit `dd89d9e6988479df0052f30c77b8b4a66d91560c`.  
**Status:** DOCUMENTED / canonical identity and scope; not research completion.

## Portfolio invariant

PUI89 has exactly six active products and eleven active research topics. Shared AI Core is shared infrastructure, not a seventh product.

| Product | Active topic IDs |
|---|---|
| Coconut Harvest AI | C01, C02 |
| PUI89 Sentinel | S01, S02 |
| AI HOME | H01, H02 |
| AI NOMAD | N01 only |
| PUI89 AI Global SUV | V01, V02 |
| AI Step-Through Scooter | M01, M02 |

## Canonical AI NOMAD topic

**N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data**

The registry scopes N01 to handling-event reconstruction and impact-exposure estimation from time-aligned inertial/contact telemetry across payload and orientation changes. Its permitted automatic-GT anchors include rigid-body simulator state, contact events/impulses, sensor transforms and deterministic event rules.

Boundaries:
- Impact exposure is not proof of physical damage.
- Damage diagnosis requires independent physical damage ground truth.
- No replacement N02 topic is introduced. N02 remains retired.

## Ground-truth and evidence controls

The canonical registry and portfolio research governance require synthetic ground truth to remain traceable to geometry, simulator state, physics, deterministic rules and metadata. AI predictions are not ground truth. Insufficient evidence must remain UNKNOWN. No human annotation, manual label correction or pseudo-labels are allowed for ground truth.

Evidence maturity must not be overstated:
- DOCUMENTED is not IMPLEMENTED.
- IMPLEMENTED is not EXECUTED.
- Test source is not TESTED.
- Synthetic evaluation is not physical validation.
- A research prototype is not a validated product capability.

## Repository consistency item still under review

PR #232, `chore/canonical-11-topic-consistency-20261219`, is open and Draft. Its description says it updates English/Thai documents and runtime topic identity to the canonical eleven-topic registry, disables the legacy synthetic generator fail-closed, adds N02 retired-topic rejection and records a migration notice. The PR explicitly says tests have not been executed and no training, novelty clearance or physical validation is claimed.

**Decision:** Use the canonical registry as the identity authority. Treat the consistency migration as pending review until PR #232 is merged; do not treat its proposed changes as part of main.
