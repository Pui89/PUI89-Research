# PUI89 — Parallel Q1 Submission Sprint (12 Topics)

**Version:** 1.0  
**Date:** 20 December 2026  
**Authority:** Execution policy under the canonical 12-topic registry dated 19 December 2026.  
**Status:** IMPLEMENTED AS A REPOSITORY EXECUTION SPECIFICATION; experiments, novelty clearance, journal selection and submission remain evidence-gated.  
**Objective:** Reach the earliest defensible Q1 submission while advancing all 12 topics concurrently.

## 1. Executive decision

Run 12 independent topic workstreams in parallel, supported by shared reproducibility, data-rights, synthetic-ground-truth, evaluation and manuscript infrastructure. Do not wait for the entire portfolio before submitting an individually qualified paper.

Maximum speed means removing idle dependencies, reusing validated tooling and stopping low-value work early. It does not mean weakening novelty review, inventing results, treating synthetic data as physical evidence, bypassing rights checks or submitting incomplete science.

**Submission principle:** submit the first paper whose own scope, novelty, rights, method, experiments, statistics, reproducibility and journal-fit gates all pass. The first paper is selected by evidence, not by product preference or a predetermined topic.

## 2. Canonical portfolio lock

The only active topic IDs are C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01 and M02, as defined in `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`.

- Six products × twelve active topics.
- Shared AI Core is infrastructure, not a seventh product.
- N01 and N02 are distinct AI NOMAD topics.
- N02 is the thermal-model residual / cooling-degradation topic in the canonical registry. No retired travel-environment perception scope may be restored.
- Topic titles, ownership, GT and explicit boundaries must not drift.

## 3. Twelve simultaneous topic workstreams

| ID | Product | Primary executable research lane | First decision-grade artifact |
|---|---|---|---|
| C01 | Coconut Harvest AI | Four-group external appearance benchmark under controlled visual shifts | Generator specification, boundary/UNKNOWN tests, grouped split and rule baseline |
| C02 | Coconut Harvest AI | Occlusion-aware multi-view 3D localization and geometric reconstruction | Calibrated scene/geometry protocol, projected GT validator and range/pose baseline |
| S01 | PUI89 Sentinel | Robot-conditioned terrain traversability with uncertainty | Declared robot envelope, terrain-factor simulator and physics/geometry baseline |
| S02 | PUI89 Sentinel | Physics-guided terrain-vibration vs robot-anomaly separation | Synchronized dynamics scenarios, injected-fault matrix and attribution baseline |
| H01 | AI HOME | Privacy-preserving identity-free occupancy estimation | Threat model, anonymous scene generator, occupancy baseline and privacy-leakage tests |
| H02 | AI HOME | Sensor-fault-aware multimodal home-hazard evidence assessment | Hazard/fault/contradiction matrix, UNKNOWN policy and evidence-sufficiency baseline |
| N01 | AI NOMAD | Multimodal luggage handling-event reconstruction | Rigid-body event episodes, timestamp/impulse GT and event-boundary baseline |
| N02 | AI NOMAD | Thermal-model residual-based cooling-degradation detection and energy-aware control | Thermal RC assumptions, identifiable fault cases, residual baseline and energy/temperature trade-off |
| V01 | PUI89 AI Global SUV | Vehicle-centric road and water-hazard perception | Road/water geometry scenes, range-aware hazard baseline and adverse-condition split |
| V02 | PUI89 AI Global SUV | Asynchronous multimodal vehicle risk estimation with fault-aware abstention | Event-time alignment benchmark, stale/dropout/conflict cases and abstention baseline |
| M01 | AI Step-Through Scooter | Rider-view floodwater depth and two-wheel mobility hazard assessment | Camera/road/water geometry protocol, scale reference and uncertainty baseline |
| M02 | AI Step-Through Scooter | Physics-guided two-wheel stability anomaly detection under sensor faults | Declared dynamics envelope, disturbance/fault scenarios and physics baseline |

Each lane owns its hypotheses, ground truth, data, splits, baselines, metrics, analysis and manuscript. Shared tools may be reused; evidence may not be pooled across topics unless a preregistered scientific reason supports it.

## 4. Parallel work packages — start concurrently

Every topic runs the following work packages at the same time where dependencies permit:

**WP-A — Novelty and prior art**
- Search scholarly papers, preprints, theses, standards, datasets and patent families.
- Break the proposed contribution into atomic claims and compare closest work feature-by-feature.
- Review patent claims and family/priority information, not titles alone.
- Record search strings, dates, sources, full-text availability, exclusions and negative evidence.
- Deliver a claim-to-prior-art matrix, defensible gap, falsification test and PASS/HOLD/REJECT recommendation.
- All 12 currently remain Novelty HOLD until topic-specific evidence changes the decision. N02 has an explicit novelty HOLD in the canonical registry.

**WP-B — Research design**
- Freeze the operational question, unit of analysis, assumptions, primary endpoint and falsification criteria.
- Define permitted GT sources and UNKNOWN conditions.
- Predeclare grouped splits, baselines, ablations, OOD/fault tests, statistical plan and stopping rules.
- Keep synthetic, simulated and physical evidence in separate strata.

**WP-C — Data and rights**
- Discover data in parallel; no Kaggle and no paid sources.
- For each file/asset: verify lawful access, commercial use, AI-training and derivative rights, provenance, privacy, publication permission and SHA-256.
- China-origin media may be considered only after file-level rights/privacy checks. China-origin or China-controlled models, weights, hardware, sensors, robotics, compute, cloud, infrastructure and platform dependencies remain excluded.
- No asset enters an approved training manifest while a required rights field is pending or unknown.
- Stop broad discovery once the preregistered pilot has sufficient lawful and diverse coverage; move effort to experiments.

**WP-D — Implementation and synthetic GT**
- Implement the smallest end-to-end topic-specific vertical slice first.
- Use deterministic seeds and versioned rules; preserve source state, units, timestamps, coordinate frames and family IDs.
- No human annotation, manual correction or pseudo-labels. Model outputs are never ground truth.
- UNKNOWN remains null/abstain; never convert missing evidence to a negative label.
- Add validators for physical constraints, geometry, temporal consistency, determinism, hashes and leakage.

**WP-E — Baselines and evaluation**
- Run transparent rule/geometry/physics baselines before large learned models.
- Compare against credible simple and strong baselines under the same locked split.
- Evaluate per-condition performance, calibration, uncertainty, selective risk, fault/OOD robustness, ablations, compute and failure cases.
- Use confidence intervals/effect sizes and grouped or paired analysis appropriate to the design.
- A synthetic-only study may support a bounded simulation/method paper; it cannot claim real-world performance.

**WP-F — Manuscript in parallel**
- Create the manuscript skeleton, related-work matrix, methods, GT specification, preregistered protocol, limitations and reproducibility instructions while experiments run.
- Do not populate Results, abstract performance claims or figures with invented or placeholder findings.
- Generate final tables/figures only from retained experiment outputs.
- Maintain a claim-to-evidence ledger for every quantitative and novelty claim.

**WP-G — Journal and submission readiness**
- Shortlist journals by exact subject scope, article type, methodological expectations, fees/APC, data policy and author instructions.
- Verify current Q1 status, category and year from an authoritative ranking source at submission time; quartile is category-specific and can change.
- Prefer a credible no-mandatory-APC route when budget is zero; verify any waiver or optional open-access charges rather than assuming them.
- Prepare cover letter, title page, declarations, data/code availability, ethics/consent where applicable, references, supplement and journal checklist.
- Submit each paper independently once its own release gates pass.

## 5. Sprint sequence and concurrency

### Sprint 0 — Immediate repository and evidence preflight
Run concurrently across all 12:
1. Verify canonical topic ID/title/product alignment.
2. Audit each generator branch and GT source against the canonical registry.
3. Run the existing unit tests locally; retain exact command, environment, commit and output.
4. Run deterministic reruns, manifest/hash checks and family-level leakage checks.
5. Open a separate G1 novelty/patent work record for every topic.
6. Create all 12 manuscript skeletons and experiment registers.
7. Keep training blocked until rights, protocol and founder approval gates pass.

### Sprint 1 — Smallest valid vertical slice
Build and validate a small, deterministic, topic-specific pilot for every lane. Do not scale sample count until:
- schema and topic identity pass;
- GT source/rule is inspectable;
- UNKNOWN cases behave correctly;
- repeat runs are byte/reproducibly consistent as specified;
- independent episode/family splits show no leakage;
- physics/geometry invariants pass.

### Sprint 2 — Baselines and falsification
Run the preregistered baseline, negative controls, ablations and counterfactual/fault tests. Reject or narrow hypotheses that fail. Do not select a model by popularity; use it only if it adds measurable value over the baseline and its license, origin, commercial-use and training rights pass.

### Sprint 3 — First-paper selection
At each review checkpoint, rank only topics with evidence using:
1. G1 novelty status (PASS required for submission);
2. rights and ethics status (PASS required);
3. GT validity and independence;
4. completed baseline and proposed-method experiments;
5. robustness, statistical precision and reproducibility;
6. complete claim-to-evidence traceability;
7. current journal fit and fee feasibility.

The first submission is the highest-readiness topic that passes every mandatory gate. Do not pick a topic solely because it has the easiest synthetic generator.

### Sprint 4 — Rolling submissions
Submit papers one by one as their own packages pass. Continue the remaining topic lanes without waiting for editorial decisions on earlier papers. Track desk rejection, reviewer requests, revisions and resubmission as separate work items; never represent submission as acceptance.

## 6. Portfolio prioritization without serializing work

**Parallel implementation cohort 1:** N01, S02, M02, V02 and H02 — structured sensor/dynamics/fault problems suited to compact deterministic pilots. This is an execution-efficiency hypothesis, not a novelty ranking or a commitment that these papers will submit first.

**Parallel implementation cohort 2:** C02, S01, V01 and M01 — geometry, depth, terrain and water-surface tasks requiring stronger calibration and geometric validation.

**Parallel implementation cohort 3:** C01 and H01 — appearance ontology and privacy/occupancy tasks requiring careful construct validity, privacy threat modelling and generalization tests.

**N02:** run thermal-model implementation, identifiability analysis and claim-level novelty review concurrently. Its thermal scope is canonical, but novelty remains HOLD. Do not let N02 block the other eleven topics.

All 12 conduct WP-A literature/patent review immediately. Cohorts prioritize implementation resources only; they do not defer scholarly screening.

## 7. Current codebase facts and correction to older execution notes

Repository inspection on 20 December 2026 found:
- `src/pui89_core/topic_generators.py` contains branches for all 12 canonical topic IDs.
- `tests/test_topic_generators.py` contains tests for all 12, including N02 thermal scope, UNKNOWN behavior and deterministic generation.
- `docs/platform/PUI89_TOPIC_SPECIFIC_SYNTHETIC_GENERATORS_2026-12-16.md` documents the 12 structured generators and explicitly says test execution is not yet verified.
- N02 source currently implements a simplified lumped thermal-RC simulation with injected cooling faults and sensor-fault-aware UNKNOWN output. This is a simulation prototype, not a calibrated hardware model.
- The structured generator is not equivalent to a complete photorealistic, calibrated sensor, ROS, physical-measurement or validated simulator pipeline. C02 still needs the documented perspective/multi-view geometry vertical slice.
- The older execution note that described N02 as a travel-environment free-space generator is stale relative to the current source and canonical registry. Preserve it only as a historical issue; do not treat it as the current source state.
- Source and test files being present do not prove that tests have been executed or passed. Record actual run evidence before changing status to TESTED.

## 8. Mandatory publication release gates

A topic is SUBMISSION-READY only when all applicable gates are PASS with evidence references:

| Gate | Required evidence |
|---|---|
| G0 Scope | Canonical ID/title, question, unit of analysis and boundaries frozen |
| G1 Novelty | Claim-level scholarly and patent review; closest-work matrix; independent second pass; no fatal unresolved collision |
| G2 Rights/ethics | Asset-level rights, privacy, provenance, ethics and publication permissions |
| G3 Ground truth | Deterministic/physical/geometry GT validated; UNKNOWN policy and independence established |
| G4 Protocol | Hypotheses, primary endpoint, splits, baselines, sample-size/precision rationale and statistics preregistered |
| G5 Implementation | Pinned code/config/environment, tests actually run, deterministic artifacts retained |
| G6 Experiments | Baselines, proposed method, ablations, OOD/fault/counterfactual tests and failure analysis executed |
| G7 Statistics | Effect sizes, uncertainty/confidence intervals, grouped/paired analysis and multiplicity handled |
| G8 Claims | Every paper claim maps to evidence; synthetic/simulation/physical results separated |
| G9 Independent review | Independent methodological review, author contributions and conflicts recorded |
| G10 Journal fit | Current Q1 category/year, scope, article type, fees and instructions verified |
| G11 Submission package | Complete manuscript, cover letter, declarations, references, data/code statements, supplement and checklist |

Any mandatory HOLD, missing result or unresolved rights issue blocks submission. No average score can override a failed critical gate.

## 9. Submission-readiness board schema

Maintain one row per topic with:
`topic_id, canonical_title, owner, G0_scope, G1_novelty, G2_rights_ethics, G3_ground_truth, G4_protocol, G5_implementation, G6_experiments, G7_statistics, G8_claims, G9_independent_review, G10_journal_fit, G11_submission_package, blockers, next_action, evidence_refs, last_verified_utc`.

Allowed values: `NOT_STARTED`, `IN_PROGRESS`, `PASS`, `HOLD`, `REJECT`, `NOT_APPLICABLE_WITH_REASON`. Never infer PASS from a document title, code existence or plan.

## 10. Zero-cost and safety constraints

- Free/local/offline/CPU-first by default; no paid API, paid cloud/GPU, subscription, purchase or paid external service without explicit approval.
- No Kaggle.
- No unapproved GitHub Actions, merges or deployments.
- No human annotation, manual correction or pseudo-labels.
- No dangerous field tests, public robot operation, flood riding or unapproved physical experiments.
- No China-origin/controlled restricted technology dependencies.
- Keep training approval separate from dataset discovery and code implementation.
- Preserve all negative results, failures, exclusions, deviations and uncertainty.

## 11. Definition of programme success

**Near-term success:** all 12 topic lanes have synchronized scope, G1 review records, preregistered protocols, deterministic pilots, baseline plans and explicit blockers.

**First submission success:** at least one complete manuscript passes G0–G11 and is actually submitted to a verified Q1 journal. Submission is not acceptance.

**Portfolio success:** each topic advances independently; every paper is submitted only when scientifically defensible; no fabricated novelty, results, rights or validation; reusable infrastructure reduces cost and cycle time without erasing topic-specific evidence.

**Current honest status at creation:** this document operationalizes the parallel programme. It does not claim tests have run, novelty has passed, experiments are complete, any manuscript is submission-ready, or any journal has accepted a paper.
