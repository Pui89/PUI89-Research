# PUI89 12-Topic Research Portfolio Screening
Date: 2026-12-18
Status: IMPLEMENTED AS A SCREENING REGISTER; NOT A NOVELTY AUDIT.

## Purpose
Apply the PUI89 Q1 FAST-TRACK ENGINE to the canonical 12-topic portfolio before committing substantial engineering, data acquisition, or model-training effort. This register is triage, not an automated literature review, novelty detector, Q1 journal checker, or acceptance prediction.

## Canonical topic register
The IDs and titles below are the sole naming authority for this screening register.

| ID | Canonical title | Initial screening status |
|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | NOT ASSESSED |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | NOT ASSESSED |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | NOT ASSESSED |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | NOT ASSESSED |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | NOT ASSESSED |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | HOLD — prior-art concern; novelty not established |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | NOT ASSESSED |
| N02 | Privacy-Preserving Context-Aware Travel Environment Perception | HOLD — direct/strong prior-art overlaps identified; novelty not established |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | NOT ASSESSED |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | NOT ASSESSED |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | NOT ASSESSED |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | NOT ASSESSED |

## Screening procedure
For each topic, record a 0–2 score only when an evidence reference is supplied:
- 0 = demonstrated blocker or unsupported
- 1 = partial evidence / unresolved
- 2 = evidence-backed readiness
- blank = not assessed; never silently convert blank to zero.

Dimensions:
1. Problem importance and practical relevance
2. Novelty evidence from a documented prior-art search (score is provisional; cannot establish novelty)
3. Research-question clarity and falsifiability
4. Distinct contribution(s) beyond cited prior art
5. Synthetic/physics-based ground-truth feasibility
6. Dataset/model rights and provenance readiness
7. Baseline feasibility and fair comparison plan
8. Pre-registered protocol and metric readiness
9. Evidence and compute access under zero-cost constraints
10. Journal scope fit (quartile must be verified for target year/category)

## Hard gates (not averaged away)
- Novelty: HOLD until relevant prior art, full text where available, references and closest methods have been compared. No score can turn HOLD into PASS.
- Rights: HOLD any external dataset/model whose commercial-use, AI-training, provenance or privacy rights are unresolved.
- Ground truth: no human annotation, manual label correction or pseudo-labels. Use only synthetic geometry, simulator states, physics, direct sensor measurements, deterministic rules and metadata. AI predictions are not ground truth; unsupported cases remain UNKNOWN.
- Evidence: never claim tests, downloads, training, validation or physical performance that have not been run and recorded.
- Q1: verify journal quartile, category, year, scope and publication route independently. No acceptance guarantee.

## Decision rules
- GO TO PROTOCOL DESIGN: all hard gates have documented evidence and no fatal feasibility blocker; novelty remains subject to full audit.
- PIVOT: valuable problem but a narrower, distinct, testable contribution is needed.
- STOP / DEPRIORITIZE: closest prior art already covers the claimed contribution, rights cannot be cleared, or a falsifiable experiment is not feasible within constraints.
- HOLD: evidence is insufficient. HOLD is not a negative research finding.

Do not select a portfolio winner from incomplete rows. Rank only after all compared candidates have comparable evidence coverage. A high numeric total cannot override any hard gate.

## Current execution rule
Start with the most mature evidence package, not the most attractive product concept. N02 is not automatically the winner: it remains on HOLD pending full-text prior-art comparison and a defensible gap. H02 also remains held due prior-art concerns. Other topics are unassessed, not implicitly passed or failed.

## Evidence log required per topic
Store dated search queries, databases, inclusion/exclusion criteria, full-text availability, closest-work comparison, rights evidence, synthetic/physics GT specification, baselines, protocol, and decision rationale. Record reviewer and review date. Re-screen when material new prior art appears.

## Zero-cost and governance constraints
No paid API, paid cloud/GPU, paid datasets, Kaggle, unapproved GitHub Actions, merges or deployments. This PR adds documentation only. No tests, downloads, training, external literature audit or validation are claimed.
