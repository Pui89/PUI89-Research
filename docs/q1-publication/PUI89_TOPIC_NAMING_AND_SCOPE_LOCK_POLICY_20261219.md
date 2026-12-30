# PUI89 Research Topic Naming and Scope Lock Policy

**Effective date:** 19 December 2026  
**Status:** REQUIRED GOVERNANCE CONTROL  
**Authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

## 1. Single source of truth

The Canonical 12-Topic Registry is the only authority for research-topic IDs, product ownership, canonical titles, research scope, automatic ground-truth sources and explicit boundaries. Every README, website page, protocol, dataset manifest, simulator, model card, experiment, report, manuscript and generated artifact must follow that registry.

The portfolio contains exactly 12 topic IDs across six products:

| ID | Canonical title |
|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

## 2. Mandatory rules for all future development

1. Use the exact topic ID and canonical title from the registry in every new research artifact.
2. Do not create aliases, alternate titles, informal replacement names or parallel topic identities.
3. Do not infer a topic title from a folder name, old branch, issue, pull request, model name, simulator name or previous conversation.
4. If a title, scope or ID is missing or inconsistent, stop the affected work and resolve it against the registry before creating code, data, experiments or manuscripts.
5. Do not silently change an ID, product mapping, research question, ground-truth source or scope boundary.
6. A topic-scope change requires explicit Founder approval, a reviewed registry change and synchronized updates to all dependent artifacts before it becomes current.
7. New documents must link to this registry and must not reproduce retired or competing topic identities.
8. Historical Git commits are not current specifications. Never copy research scope from a historical commit when the current registry differs.
9. Dataset manifests, simulator output, code constants, tests and reports must carry the canonical topic ID. Where a title is stored, it must match the registry exactly.
10. When evidence is insufficient, record UNKNOWN or NOT YET VERIFIED; do not invent a title, scope or completion status.

## 3. N02-specific control

N02 is the thermal-model-residual and energy-aware cooling-control topic stated in the registry. Its status is PROPOSED / DOCUMENTED and Novelty HOLD. No novelty clearance, implementation, training, testing, experiment or physical validation is implied. Any N02 work must remain within the registry's declared thermal envelope, automatic-GT rules and explicit boundary.

## 4. Required preflight before any research work

Before generating or modifying a topic-related artifact, confirm:

- Topic ID exists in the canonical registry.
- Product ownership matches the registry.
- Canonical title matches exactly wherever a title is stored.
- Research question, scope, automatic GT and explicit boundary match.
- Dataset, simulator, model and experiment identifiers point to the correct topic.
- No conflicting topic definition is being imported from a historical artifact.

If any check fails, block the change and request a registry review. Do not proceed using a guessed correction.

## 5. Active protocol and audit

The active methods are in [PUI89 Canonical 12-Topic Research Protocols v1.1](PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md). The previous protocol body is superseded and must not define active topic identity or scope. See [Full 12-Topic Consistency Audit — 20 December 2026](PUI89_FULL_12_TOPIC_CONSISTENCY_AUDIT_20261220.md) for findings and remaining checks.

## 6. Status and evidence integrity

Naming consistency does not establish scientific novelty or implementation. Keep Proposed, Discovered, Screened, Approved, Implemented, Trained, Tested and Validated as separate evidence stages. N02 remains Novelty HOLD until claim-level literature and patent review supports a defensible distinction.


## 7. Founder-approved coconut manuscript workstream amendment (30 December 2026)

The Founder-approved scope amendment at papers/coconut_synthetic_three_paper_portfolio/FOUNDER_APPROVED_SCOPE_AMENDMENT_20261230.md authorizes three coordinated coconut manuscripts while preserving six products and twelve canonical topic IDs. C01 anchors Paper 01; C02 anchors Paper 02 and its subordinate C02-R reachability study; C02-S is a system-level safety/recovery study integrating C02/C02-R outputs, not a new topic ID. Each output requires its own evidence. Localization accuracy cannot be used as reachability or safety evidence. The amendment does not authorize claims of novelty, implementation, training, testing, physical validation, or certification.
