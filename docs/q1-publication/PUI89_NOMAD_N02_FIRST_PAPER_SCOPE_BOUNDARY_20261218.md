# PUI89 AI NOMAD N02 — First-Paper Scope Boundary (2026-12-18)

**Status:** DOCUMENTED SCOPE DECISION  
**Research registry:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Product:** AI NOMAD  
**Decision:** Keep emergency SOS and radio communications in the AI NOMAD product requirements, but exclude them from the first N02 paper's research question, method, experiments, metrics, and claims.

## 1. Purpose

This document prevents the first N02 paper from becoming an overly broad combination of environmental perception, personal safety hardware, and emergency communications. The SOS capability is not cancelled or removed from the product roadmap. It is a separate product-engineering workstream and may support a future independent research question if justified by novelty and evidence.

## 2. First N02 paper — in scope

The first paper may investigate the following connected research problem, subject to a full-text prior-art audit and a defensible novelty finding:

**Privacy-preserving, wearer-relative, direction-specific environmental risk assessment under sensor uncertainty and physical camera privacy mode.**

Potential research elements:
- Direction-specific environmental perception around the wearer/backpack; claimed 360-degree coverage must be measured and must not be assumed from a design diagram.
- Risk assessment relative to wearer position and orientation, retaining sector-level outputs rather than averaging away a hazardous sector.
- Multimodal sensing and sensor-health/reliability assessment.
- Evidence sufficiency and an explicit `UNKNOWN` / abstention outcome when observations are missing, conflicting, unhealthy, occluded, or insufficient.
- Privacy-mode evaluation with cameras physically disabled; only available non-camera evidence may be used, and unsupported sectors must remain `UNKNOWN`.
- Five-level risk indicator only as an output representation of a validated risk estimate. The indicator is not itself the scientific contribution and must never imply guaranteed safety.

Potential evaluation, if supported by the final research question:
- Directional coverage and detection performance.
- Risk estimation/classification performance and calibration.
- False alarms, missed hazards, uncertainty calibration, abstention coverage/risk.
- Sensor removal, degradation, occlusion, and camera-off conditions.
- Baseline comparisons, ablations, repeatability, and statistical analysis.

Synthetic simulator ground truth may be used for initial experiments when generated deterministically from scene geometry, simulator states, physics, or metadata. Synthetic and physical measured ground truth must be reported separately. No human annotation, manual label correction, or pseudo-labels are permitted under PUI89 policy.

## 3. First N02 paper — explicitly out of scope

The following are retained as AI NOMAD product requirements but excluded from the first paper unless a later, documented scope review changes the research question:
- LoRa / LoRaWAN radio hardware, gateway deployment, network provisioning, and radio-range optimization.
- Cellular or satellite SOS service integration.
- Emergency beacon protocols and radio transmission testing.
- Police, military, rescue, dispatch-center, or public-safety agency interoperability.
- End-to-end emergency message delivery, responder acknowledgement, dispatch, and response-time evaluation.
- SOS user-interface and emergency workflow validation.

These capabilities must not be claimed as implemented, tested, reliable, or connected to any responder based solely on this scope document or product requirements.

## 4. Product requirements remain active

AI NOMAD may continue to specify owner-controlled SOS through legally permitted and compatible communication providers, including a provisioned LoRaWAN gateway, cellular service, or supported satellite SOS provider. Any police, military, rescue, or public-safety receiving path requires a compatible receiving service or formally authorized integration. Restricted agency frequencies must not be used without explicit authorization and approved equipment.

Product evidence must distinguish:
- `TRANSMITTING`
- `SENT_TO_NETWORK_OR_GATEWAY`
- `DELIVERED_OR_ACKNOWLEDGED_BY_RECEIVER`
- `FAILED_OR_NO_ACKNOWLEDGEMENT`

A transmitted packet is not proof of responder receipt, dispatch, or assistance. Location sharing requires explicit owner consent or a separately reviewed lawful emergency policy.

## 5. Possible future research workstream — not approved as a paper

A future study could independently examine reliable multi-path emergency signaling under network disconnection, including message authentication, delivery acknowledgement, gateway/network failure, power constraints, and authorized responder integration. This is only a research opportunity, not an approved topic, novelty claim, or Q1 candidate. It must undergo its own prior-art review, registry alignment, rights/legal review, and measurable experimental design before approval.

## 6. Decision and evidence status

- First-paper SOS exclusion: **APPROVED SCOPE DECISION / DOCUMENTED**.
- SOS product capability: **RETAINED AS PROPOSED PRODUCT REQUIREMENTS**.
- First-paper novelty: **HOLD — NOT ESTABLISHED**.
- Algorithm, dataset, implementation, experiments, baselines, and statistical results: **NOT YET IMPLEMENTED / TESTED / VALIDATED**.
- Radio hardware, network provisioning, responder integration, and end-to-end SOS tests: **NOT YET SELECTED / IMPLEMENTED / VERIFIED / TESTED**.
- No PR merge, deployment, GitHub Actions run, purchase, or physical build is authorized by this document.

## 7. Change control

Any proposal to bring SOS communications into the first N02 paper must identify the exact research question it changes, explain why the combined scope is scientifically necessary, demonstrate a distinct contribution through prior-art review, and update this scope document before experiments or manuscript claims are expanded.
