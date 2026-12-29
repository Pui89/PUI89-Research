# PUI89 Research Topic Naming and Scope Lock Policy

**Effective date:** 29 December 2026  
**Status:** REQUIRED GOVERNANCE CONTROL — P01–P12  
**Authority:** [PUI89 Canonical 12-Topic Research Registry v2.0](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md), based on the 23 December 2026 Implementation Pack and confirmed by Founder on 29 December 2026.

## 1. Single source of truth

The P01–P12 Canonical Registry is the only active authority for research-topic IDs, product ownership, canonical working titles, research scope, automatic ground-truth sources, evaluation direction and explicit non-claims.

The former C01/C02, S01/S02, H01/H02, N01/N02, V01/V02 and M01/M02 taxonomy is superseded and historical. Do not use those IDs as active research identifiers. Do not silently map an old topic to a P01–P12 topic based on similar wording; use the complete scope in the current registry.

## 2. Active identifiers

| ID | Product | Canonical working title |
|---|---|---|
| P01 | Coconut Harvest AI | Automatic Coconut Appearance-Stage Classification |
| P02 | Coconut Harvest AI | 3D Localization and Harvest Readiness |
| P03 | AI HOME | Privacy-Aware Indoor Multimodal Perception |
| P04 | AI HOME | Privacy-Preserving Edge Intelligence |
| P05 | PUI89 Sentinel | Open-Set Terrain and Anomaly Perception |
| P06 | PUI89 Sentinel | Adaptive Quadruped Mobility |
| P07 | AI NOMAD | Human-Aware Navigation |
| P08 | AI NOMAD | Wheel–Terrain Interaction |
| P09 | PUI89 AI Global SUV | Temporal Road-Hazard World Modeling |
| P10 | PUI89 AI Global SUV | ECHO-Safe Intelligence |
| P11 | AI Step-Through Scooter | Flood-Hazard and Water-Depth Estimation |
| P12 | AI Step-Through Scooter | Action-Conditioned Two-Wheeler World Models |

Use the exact full canonical working title from the registry in formal artifacts. The shortened titles in this table are display labels only.

## 3. Mandatory preflight

Before creating or modifying any topic-related artifact, verify:
- P01–P12 ID and product ownership against the registry.
- Exact canonical title where a title is stored.
- Research focus, automatic GT, evaluation direction and explicit non-claims.
- Dataset, simulator, model, experiment and manuscript identifiers.
- No retired taxonomy or historical scope is being imported.

If any check fails, block the affected artifact and reconcile it against the registry before continuing.

## 4. Scientific evidence and status

Scope lock is not novelty clearance or research completion. Keep literature verification, novelty, rights clearance, implementation, testing, validation and submission as separate evidence states. The 23 December implementation pack explicitly did not verify literature review, rights-cleared datasets, simulator implementation, training, experiments, results, independent validation or journal submission. Do not advance any state without traceable artifacts and logs.

Synthetic-only core, deterministic automatic GT, no human annotation/manual label correction/AI pseudo-labels, file-level rights screening, SHA-256 integrity checks and zero-cost-first constraints are mandatory. Synthetic results must not be represented as physical or product validation.

## 5. Twelve mandatory stages

Every paper must complete the 12-stage gate in the Canonical Registry: literature review; research gap; formulation; method; synthetic benchmark; implementation; verification; experiments; analysis; full manuscript; independent validation; and submission package. A paper cannot be called complete or submission-ready merely because prose is drafted.

## 6. Change control

Any future change to an ID, product mapping, title, research scope, automatic GT or non-claim requires explicit Founder approval, a reviewed registry update and synchronized downstream changes. Historical artifacts must be marked SUPERSEDED / HISTORICAL; never treat historical Git commits as current scope.
