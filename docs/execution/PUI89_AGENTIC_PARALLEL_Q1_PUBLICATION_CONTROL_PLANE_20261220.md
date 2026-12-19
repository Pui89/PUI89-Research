# PUI89 Agentic Parallel Q1 Publication Control Plane

**Date:** 20 December 2026  
**Authority:** Canonical 12-topic registry dated 2026-12-19  
**Mission context:** PUI89 builds intelligent AI and robotic products that support people in everyday life — helping them work, live, travel, and stay safe with less effort and greater independence.  
**Status:** OPERATING SPECIFICATION IMPLEMENTED IN REPOSITORY; agent execution, tests, novelty clearance, journal fit and submissions remain evidence-gated.

## 1. Executive operating decision

Operate 12 independent research workstreams in parallel under one evidence-governed publication orchestrator. The purpose is to maximize the speed at which the first genuinely defensible Q1 paper is ready, while building the other 11 without allowing weak topics to delay strong ones.

This is an agentic workflow design and execution protocol, not a claim that 96 autonomous agents or persistent background workers have been deployed. In the current zero-cost setup, the orchestrator uses role-separated analysis tasks, parallel tool calls where safe, repository artifacts, explicit task states and founder approval gates. No paid agent platform, API, cloud GPU or background automation is required.

**Portfolio objective:** 12 topics screened and progressed in parallel; submit each independently only when its own release gates pass. Do not force all 12 into submission merely to achieve a count.

## 2. Orchestrator and specialist-agent roles

Each topic gets the following independent roles. One role must not approve its own work when an independent critic is required.

| Role ID | Specialist | Responsibility | Required artifact |
|---|---|---|---|
| A0 | Portfolio Orchestrator | Maintain canonical IDs, dependencies, parallel queue, stop/go decisions and portfolio ranking | Live board + decision log |
| A1 | Novelty Scout | Multi-query scholarly search, closest-work discovery, terminology variants and negative evidence | Search log + closest-work shortlist |
| A2 | Patent Analyst | Patent claims/families, priority dates, applicants, independent claims and jurisdictional status | Claim-level patent comparison |
| A3 | Research Architect | Research question, hypothesis, contribution, scope boundary, falsification criteria | Frozen protocol |
| A4 | Ground-Truth Auditor | Validate deterministic/synthetic GT, units, coordinate frames, UNKNOWN rules and leakage | GT specification + invariant tests |
| A5 | Data Rights Steward | Provenance, commercial-use/AI-training/publication rights, privacy, origin/control and SHA-256 | File-level rights manifest |
| A6 | Implementation Engineer | Minimal end-to-end generator/baseline, deterministic seeds, reproducibility and resource limits | Versioned source + run manifest |
| A7 | Experimental Statistician | Baselines, grouped splits, ablations, uncertainty, confidence intervals and power/precision rationale | Statistical analysis plan + result tables |
| A8 | Red-Team Reviewer | Seek leakage, confounding, invalid labels, false-safe errors, unsupported claims and reproducibility failures | Adversarial review report |
| A9 | Manuscript Editor | Build paper structure and evidence-linked prose; never fabricate results | Manuscript + claim/evidence ledger |
| A10 | Journal Scout | Scope match, article type, indexing/quartile, fee model, author instructions and recent comparable papers | Journal comparison sheet |
| A11 | Submission Auditor | Final checklist, declarations, figures, references, data/code availability and journal compliance | Submission release checklist |

### Independence rule
- A1/A2 propose novelty; A8 challenges it; founder/lead researcher approves the final decision.
- A4 validates ground-truth provenance; A8 independently challenges edge cases.
- A7 owns statistical correctness; A8 checks leakage and analysis choices.
- A10 recommends journal fit; A11 verifies author instructions and fee details.
- AI-assisted text must be fact-checked by the responsible human author. The founder remains accountable for all submitted claims, authorship, disclosure and journal policy compliance.

## 3. Twelve parallel topic lanes

Each topic receives its own isolated task board, artifacts and release decision. Topic ID and canonical title must exactly match `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`.

| Lane | Research focus | First decision-grade deliverable | Principal risk to eliminate |
|---|---|---|---|
| C01 | Observable coconut appearance groups under visual variation | Four-group operational definition, deterministic boundary/UNKNOWN rules, grouped visual-shift benchmark | Appearance labels accidentally imply maturity/harvest readiness |
| C02 | Occlusion-aware 3D coconut localization | Calibrated scene geometry, multi-view projection/occlusion GT, range and uncertainty baseline | Synthetic camera simplification mistaken for real orchard validity |
| S01 | Robot-conditioned terrain traversability | Declared robot/gait envelope, terrain-factor matrix, geometry/physics baseline | Arbitrary thresholds and universal safe-terrain claims |
| S02 | Terrain-vibration vs robot-anomaly separation | Synchronized dynamics model, factorial terrain/fault matrix, attribution baselines | Simulator components not matching physical vibration transfer |
| H01 | Identity-free occupancy estimation | Threat model, anonymous occupancy GT, utility-versus-leakage benchmark | Claiming privacy without measurable leakage testing |
| H02 | Sensor-fault-aware home hazard evidence | Hazard-specific response model, stale/dropout/contradiction matrix, UNKNOWN evaluation | False alarms, false reassurance and unsafe evidence aggregation |
| N01 | Luggage handling-event reconstruction | Continuous event trajectories, timestamp/contact/impulse GT, event-boundary baseline | Discrete toy events not representing handling dynamics |
| N02 | Thermal residual cooling-degradation detection | Identifiability study, calibrated transient RC model, workload/ambient confounder analysis | Residual confounding, unidentifiable faults, no physical calibration |
| V01 | Vehicle road/water hazard perception | Road/water geometry benchmark, noisy observation model, range-aware false-safe baseline | No calibrated road/water scale or weather realism |
| V02 | Asynchronous multimodal vehicle risk | Event-time alignment benchmark, fault/missingness matrix, calibration/abstention baseline | Quality thresholds not sensor-calibrated |
| M01 | Rider-view floodwater depth and mobility hazard | Camera/water/road geometry, scale reference, visibility/lighting error curves | Monocular depth ambiguity and unsupported ride-safety claims |
| M02 | Two-wheel stability anomaly under sensor faults | Justified bicycle dynamics envelope, road-disturbance/fault separation, sensitivity matrix | Oversimplified yaw model and unvalidated dynamics |

## 4. Agentic execution graph

Run independent work packages concurrently; enforce only true scientific dependencies.

```mermaid
flowchart TD
  A[Canonical registry + mission] --> B[12 isolated topic lanes]
  B --> C[A1 Novelty scout]
  B --> D[A2 Patent analyst]
  B --> E[A3 Research architect]
  B --> F[A4 Ground-truth auditor]
  B --> G[A5 Rights steward]
  C --> H[A8 Independent red team]
  D --> H
  E --> I[A6 Implementation]
  F --> I
  G --> J{Rights pass?}
  I --> K[A7 Experiments + statistics]
  J -->|Yes| K
  J -->|No| L[Quarantine / replace / stop]
  K --> H
  H --> M{Evidence gates pass?}
  M -->|No| N[Repair / narrow / reject]
  M -->|Yes| O[A9 Manuscript editor]
  O --> P[A10 Journal scout]
  P --> Q[A11 Submission auditor]
  Q --> R[Founder approval + submit]
```

The diagram is a workflow specification, not a claim that a hosted autonomous agent runtime is currently running.

## 5. Evidence gates and hard stops

| Gate | Pass condition | Stop condition |
|---|---|---|
| G0 Scope | Canonical ID/title, question, output and boundary locked | Scope drift or product claims masquerading as research |
| G1 Novelty | Claim-level literature + patent-family review supports a specific defensible contribution | Closest prior art collapses the contribution; HOLD/REJECT |
| G2 Rights & ethics | File-level legal, commercial, AI-training, privacy and publication rights approved | Any required rights unknown, restricted or unverifiable |
| G3 Ground truth | Traceable deterministic/physics/geometry/simulator GT; invariant tests; UNKNOWN retained | Human annotation, pseudo-labels, model-as-GT or invalid physical assumptions |
| G4 Protocol | Hypotheses, endpoints, splits, baselines, metrics and statistical plan frozen | Leakage, post-hoc endpoint switching or no falsification test |
| G5 Implementation | Pinned source, deterministic seeds, environment and reproducible command | Source-only changes without execution evidence |
| G6 Experiments | Baselines, ablations, robustness, negative controls and retained raw outputs | No comparison, cherry-picking or unsupported synthetic-to-real claim |
| G7 Statistics | Correct unit of analysis, uncertainty, intervals/effect sizes and sensitivity | Frame leakage, pseudoreplication or unsupported significance claims |
| G8 Claims | Every abstract/conclusion claim links to evidence | Claim exceeds evidence or novelty not cleared |
| G9 Independent review | Red-team issues resolved or transparently bounded | Critical reproducibility/validity issue remains |
| G10 Journal fit | Current scope, article type, indexing/quartile category/year and fees verified | Wrong scope, unverifiable indexing, mandatory unaffordable fee |
| G11 Submission | Complete files, declarations, references, ethics/data/code statements and founder approval | Missing declarations or no founder approval |

Evidence states remain: PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. Never infer a later state from an earlier one.

## 6. Portfolio triage and first-paper selection

Do not select the first paper by product preference or ease of writing. Rank only after evidence arrives.

Suggested 100-point internal triage score (not a journal acceptance probability):
- Novelty defensibility: 25
- Ground-truth validity and traceability: 15
- Experimental completeness and baseline strength: 20
- Reproducibility and independent test status: 15
- Journal scope fit: 10
- Statistical/robustness evidence: 10
- Rights, ethics and submission completeness: 5

**Hard vetoes override score:** G1 not PASS; G2 not PASS; invalid GT; tests not executed; no real experiment outputs; unresolved critical red-team issue; unsupported claims; or no suitable journal.

At each checkpoint:
1. Eliminate hard-veto topics from submission consideration.
2. Score the remaining topics using evidence references, not subjective optimism.
3. Select the highest-scoring eligible paper as the first submission candidate.
4. Keep the next two eligible papers as parallel reserve candidates.
5. If no topic passes, continue experiments; do not submit a weak paper to meet a deadline.

## 7. Preliminary journal routing — candidates, not approvals

Quartile is category- and ranking-system-specific. The table below records preliminary scope candidates and 2025 SJR evidence where located; it does not establish current JCR quartile, acceptance probability, editorial fit or fee waiver. Recheck official Clarivate JCR / Scopus sources and the journal's current author instructions immediately before submission.

| Topic lanes | First journal candidates to investigate | Fit rationale / limitation |
|---|---|---|
| C01, C02 | Computers and Electronics in Agriculture; Biosystems Engineering | Strong agriculture, machine vision, robotics and simulation scope. CEA explicitly expects substantive methodological innovation and warns that preliminary prototyping on existing datasets is insufficient. |
| S01, S02 | Robotics and Autonomous Systems; Journal of Field Robotics; IEEE Transactions on Instrumentation and Measurement (S02 if measurement science is central) | RAS fits fundamental robotics/autonomy; JFR expects strong field-robotics significance and encourages real-world deployment; TIM fits measurement methods, sensor characterization and physical signal attribution. |
| H01, H02 | Engineering Applications of Artificial Intelligence; IEEE Transactions on Instrumentation and Measurement | EAAI expects novel AI methods applied to engineering and validation; TIM is appropriate only if the measurement/sensing contribution is central, not merely a home application. |
| N01, N02 | IEEE Transactions on Instrumentation and Measurement; Measurement; Measurement: Sensors | Strongest if the paper contributes a measurement/reconstruction method, sensor timing/uncertainty or calibrated thermal measurement/fault-detection methodology. Measurement: Sensors is fully OA and therefore likely has an APC; verify affordability. |
| V01, V02 | IEEE Transactions on Intelligent Vehicles; Engineering Applications of Artificial Intelligence; IEEE Transactions on Instrumentation and Measurement | T-IV is a close intelligent-road-vehicle venue but demands a significant vehicle-specific contribution. EAAI fits novel engineering AI. TIM only where measurement/fusion is the core contribution. |
| M01, M02 | IEEE Transactions on Instrumentation and Measurement; Measurement; Engineering Applications of Artificial Intelligence | Match depends on whether the paper's primary contribution is calibrated measurement, dynamics/fault inference or applied AI. Do not submit generic flood detection to a two-wheel journal without a true rider-view/two-wheel contribution. |

### Verified preliminary journal facts (20 December 2026 review)
- SCImago reports **Computers and Electronics in Agriculture** as SJR 2025 Q1 in Animal Science and Zoology; its official publisher page emphasizes methodological novelty and says applying existing technology to a crop for the first time is not enough.
- SCImago reports **Robotics and Autonomous Systems** as SJR 2025 Q1 in several categories, including Control and Systems Engineering; its scope emphasizes fundamental robotics/autonomous systems.
- SCImago reports **Journal of Field Robotics** as SJR 2025 Q1 in Control and Systems Engineering; its scope emphasizes unstructured/dynamic environments and encourages fielded systems. A simulation-only paper may be a poor fit.
- SCImago reports **IEEE Transactions on Instrumentation and Measurement** as SJR 2025 Q1 in Instrumentation; its scope focuses on advancing measurement science, methods and instrumentation.
- SCImago reports **IEEE Transactions on Intelligent Vehicles** as SJR 2025 Q1 in Automotive Engineering; its scope focuses on intelligent vehicles and roadway applications.
- SCImago reports **Biosystems Engineering** as SJR 2025 Q1 in several agriculture/engineering categories; fit must be based on the final scientific contribution, not product branding.

### Zero-budget publication strategy
- Prefer a legitimate subscription publication route where available; do not choose gold open access if the APC is unaffordable.
- Elsevier states that hybrid journals allow authors to publish under the subscription model at no cost; verify the exact journal's current policy and any non-APC charges.
- Do not assume every journal is hybrid or that page/color/overlength charges are zero. Check all fees before choosing.
- Do not optimize for a claimed fast acceptance time. Desk rejection and review duration are not predictable, and fast publication claims are not an acceptance guarantee.

## 8. Submission-ready manuscript standard

Every manuscript must contain:
1. A precise, bounded research question and contribution statement.
2. Claim-level related-work comparison, including negative/contradictory prior art.
3. Reproducible methods with equations, units, coordinate frames, simulator assumptions and parameter ranges.
4. Traceable ground truth and clear separation of synthetic, simulated and physical evidence.
5. Dataset rights/provenance and privacy statement.
6. Predeclared splits, baselines, ablations, robustness tests and statistical plan.
7. Results generated from retained experiment outputs, not hand-authored placeholders.
8. Failure analysis, limitations and a calibrated conclusion.
9. Code/data availability appropriate to rights and privacy.
10. Journal-specific title page, declarations, references, cover letter and checklist.
11. AI-use disclosure where required by the journal; no fabricated citations or AI-generated references.
12. Founder/author approval of every final file and claim.

## 9. Immediate execution queue

**P0 — portfolio control**
- Reconcile PR #287 merged status and refresh main-branch evidence board.
- Run the full test suite locally or in an explicitly approved free environment; retain exact command, Python/dependency versions, commit SHA and output.
- Audit all 12 generators against the canonical registry; do not assume the 10 source-updated topics are validated.
- Generate a reproducibility manifest and deterministic rerun report.

**P1 — independent parallel research**
- Open one claim-level novelty/patent dossier per topic, starting with closest-work collision lists.
- For every topic, complete the smallest decision-grade baseline and falsification experiment.
- Complete rights/provenance review before any real dataset is approved for training.

**P2 — manuscript pipeline**
- Create 12 manuscript skeletons with frozen Methods/Protocol/Limitations sections.
- Draft Introduction/Related Work only from traceable references.
- Keep Results and Abstract performance claims empty until experiments finish.
- Prepare a journal-fit sheet for each topic; maintain at least two suitable candidates plus one fallback, subject to quartile, fees and scope verification.

**P3 — first submission**
- Run a weekly evidence checkpoint (manual/explicitly triggered in the zero-cost workflow).
- Select first paper only by hard gates + weighted evidence score.
- Founder approves journal, final manuscript, declarations and actual submission.

## 10. Operating constraints

- Zero-cost / ChatGPT Free / local-first. No paid API, paid cloud/GPU, paid service, purchase or Kaggle.
- No GitHub Actions unless separately authorized; no unapproved merges, releases, deployments or external submissions.
- No human annotation, manual label correction or pseudo-labels; AI predictions never become ground truth.
- UNKNOWN remains UNKNOWN; missing evidence is not a negative label.
- Real data is admitted only after file-level rights/provenance/privacy/SHA-256 review.
- China-origin media/data may be considered if lawful and file-level rights pass; China-origin/controlled hardware, sensors, robotics, compute, models/weights, cloud, infrastructure and platform dependencies remain excluded under PUI89 policy.
- No product readiness, physical validation, safety certification, novelty, acceptance or Q1 status is claimed without direct evidence.
- Do not submit multiple minimally different papers from the same dataset/experiment without a distinct scientific contribution and transparent overlap disclosure.

## 11. Change control

This specification supplements, and never overrides, the canonical 12-topic registry. If a title or scope differs, the registry wins. The live readiness board remains the operational status source. This document itself is a plan and evidence-control system, not evidence that any topic has passed a gate.


## 12. Live GitHub work queue (created 20 December 2026)

**Portfolio orchestrator:** https://github.com/Pui89/PUI89-Research/issues/302

| Topic | Work item |
|---|---|
| C01 | https://github.com/Pui89/PUI89-Research/issues/290 |
| C02 | https://github.com/Pui89/PUI89-Research/issues/291 |
| S01 | https://github.com/Pui89/PUI89-Research/issues/292 |
| S02 | https://github.com/Pui89/PUI89-Research/issues/293 |
| H01 | https://github.com/Pui89/PUI89-Research/issues/294 |
| H02 | https://github.com/Pui89/PUI89-Research/issues/295 |
| N01 | https://github.com/Pui89/PUI89-Research/issues/296 |
| N02 | https://github.com/Pui89/PUI89-Research/issues/297 |
| V01 | https://github.com/Pui89/PUI89-Research/issues/298 |
| V02 | https://github.com/Pui89/PUI89-Research/issues/299 |
| M01 | https://github.com/Pui89/PUI89-Research/issues/300 |
| M02 | https://github.com/Pui89/PUI89-Research/issues/301 |

The issues are task records and evidence queues, not proof that an agent has completed the work. Each remains open until the deliverables and evidence links are attached and reviewed. The control-plane specification was merged to main via PR #289: https://github.com/Pui89/PUI89-Research/pull/289. The zero-cost local verification runner is proposed separately in draft PR #307: https://github.com/Pui89/PUI89-Research/pull/307.
