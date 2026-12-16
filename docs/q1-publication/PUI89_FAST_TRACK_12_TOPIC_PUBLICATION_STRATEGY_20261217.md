# PUI89 Fast-Track 12-Topic Research-to-Publication Strategy

**Version:** 1.0  
**Date:** 17 December 2026  
**Portfolio:** 6 products × 12 independent research topics  
**Operating mode:** zero-cost-first, local-first, no GitHub Actions dependency  
**Status:** STRATEGY DOCUMENTED; execution and publication outcomes not yet verified.

## 1. Mission and honest target

Build a coordinated portfolio that gives all 12 topics a credible path from research question to independently evidenced manuscript and product-engineering output. Optimize for the **shortest defensible path to submission**, not the shortest path to a publication claim.

No plan can guarantee Q1 acceptance, review duration or publication date. The portfolio will not trade scientific validity, data rights, safety or publication ethics for speed. A topic that fails its gap or evidence test is narrowed, merged only where scientifically justified, redesigned or stopped—not padded into a paper.

## 2. Portfolio rules that accelerate without weakening quality

1. **One topic = one primary scientific claim.** Define one primary RQ, one main contribution and one primary endpoint per manuscript.
2. **Parallelize independent work, not duplicate papers.** Literature screening, data-rights screening, protocol design and manuscript skeletons can proceed in parallel. Experiments start only when the relevant GT and data gates are ready.
3. **Shared infrastructure, separate science.** Reuse manifest validation, experiment logging, metric code, synthetic-scene tooling and report templates. Do not reuse the same claim, result table or contribution across manuscripts.
4. **Smallest publishable valid study.** Start with a tightly scoped, falsifiable experiment; expand only when it changes the scientific conclusion.
5. **Predeclare the test.** Freeze hypotheses, splits, metrics, thresholds, baselines, ablations and exclusion rules before evaluating the locked test set.
6. **Negative results are retained.** Do not cherry-pick seeds, scenarios, metrics or favorable comparisons.
7. **Synthetic-first is allowed, synthetic-only claims stay bounded.** Report the exact simulator assumptions and domain limits. Never call synthetic performance real-world or physical validation.
8. **Rights-first data intake.** No dataset/model enters training until provenance, license, commercial use, AI-training rights, privacy and integrity are screened at the applicable level.
9. **No human annotations or pseudo-labels.** GT comes only from deterministic scene geometry, simulator states, physics, sensor measurements and documented rules. AI outputs are never GT; unsupported labels are UNKNOWN.
10. **One-journal-at-a-time submission.** No simultaneous submission of the same manuscript. Avoid redundant/salami publication; disclose related manuscripts and shared assets.

## 3. Fast-track workstreams

| Workstream | Parallel activity | Exit artifact |
|---|---|---|
| A. Literature and novelty | Search all 12 topics; prioritize closest-work full text and citation chaining. | Search log, bibliography, inclusion/exclusion log, closest-work matrix, G1 decision. |
| B. GT and simulation | Build reusable deterministic primitives, then topic-specific GT rules and scenario generators. | Versioned GT spec, test fixtures, GT validation report, generator hash. |
| C. Data and rights | Discover sources and screen rights independently of model selection. | Rights/provenance record, license evidence, privacy review, SHA-256 manifest. |
| D. Experiments | Build cheap baselines first; then proposed method, ablation, counterfactual and OOD tests. | Frozen protocol, configs, run logs, results, uncertainty and failure report. |
| E. Manuscript | Draft methods, related work, limitations and figure/table shells while experiments run; fill results only from logs. | Complete manuscript, claim-to-evidence map, reproducibility package. |
| F. Venue selection | Match scope and article type; verify indexing, peer review, fees, policies and recent turnaround evidence. | Venue due-diligence sheet and submission checklist. |

## 4. Provisional execution waves

Wave assignment is a **planning hypothesis**, not a novelty verdict or readiness score. Reorder after full-text G1 review and actual compute/GT feasibility checks.

### Wave 1 — pilot the reusable pipeline (first two manuscripts)

| Priority | Topic | Why pilot | Narrow initial paper question | Main stop condition |
|---|---|---|---|---|
| 1 | N01 | A bounded rigid-body handling-event reconstruction task can use simulator-derived event GT without claiming physical damage. | Can deterministic temporal reconstruction recover impact exposure (time, direction, impulse class) under controlled sensor noise and missing samples? | Stop damage-inference claims unless independently measured physical damage GT exists; stop if closest-work review shows the same task/contribution. |
| 2 | H02 | Three-way hazard evidence (hazard / no-hazard / insufficient evidence) under injected sensor faults is experimentally falsifiable. | Does explicit sensor-health reasoning reduce missed hazards and unsupported alerts versus fusion baselines under controlled faults? | Stop if hazard GT or safety envelope cannot be defined independently; simulation results are not home-safety validation. |

### Wave 1 parallel challenger

| Topic | Why challenger | Required de-risking |
|---|---|---|
| S02 | Strong physics/counterfactual experimental design potential. | Resolve close 2026 physics-informed robot-fault prior art; make the primary contribution specifically terrain-excitation versus system-anomaly separation. |

### Wave 2 — geometry, robot and privacy topics

| Topics | Focus before experiments |
|---|---|
| C01, C02 | Separate observable appearance grouping from 3D localization; resolve existing coconut classification and dual-view fruit localization prior art. |
| S01 | Compare against established quadruped traversability maps and multi-cost/physics methods. |
| H01 | Define identity-leakage threat model and privacy-utility endpoints; compare non-imaging sensing. |
| N02 | Narrow from general privacy-preserving robot navigation to a distinct travel/luggage-assistant scene task. |

### Wave 3 — vehicle and two-wheel topics

| Topics | Focus before experiments |
|---|---|
| V01, M01 | Resolve high overlap in flood-depth estimation; freeze distinct camera viewpoint, geometry GT, vehicle context and primary outcome. |
| V02 | Narrow asynchronous timestamp uncertainty + contradiction/fault outputs + calibrated risk abstention. |
| M02 | Avoid generic roll-angle estimation; focus on a distinct stability anomaly/fault question under physics residuals and parameter/sensor shifts. |

**Portfolio promise:** all 12 remain active candidates. Wave order determines which work receives the first full experiment sprint; it does not discard the other topics.

## 5. Minimum experiment package per topic

Every manuscript must include, where applicable and justified:

- At least one simple, transparent baseline and one relevant strong baseline; explain why each is fair.
- Proposed method with a fixed configuration and version.
- Ablation of each claimed novel component.
- Controlled counterfactual/intervention tests tied to the hypothesis.
- OOD or held-out scene/entity/episode evaluation.
- Uncertainty/calibration and abstention evaluation when the system can be uncertain.
- Failure taxonomy and representative failures, not only successful examples.
- Repeated runs/seeds where stochasticity exists; report confidence intervals or suitable uncertainty summaries.
- Leakage audit and locked test set.
- Runtime/compute/memory profile to demonstrate zero-cost feasibility.
- Synthetic/simulation/physical evidence labeled separately.

Do not force irrelevant metrics into a paper. Select PIRB P1–P7 metrics based on the RQ and explain omitted dimensions.

## 6. Manuscript architecture — same reporting discipline, distinct science

1. Title and abstract: precise task and bounded claim.
2. Introduction: practical problem, exact gap, RQ and contributions (normally 2–3, each testable).
3. Related work: closest-work comparison, not a broad citation dump.
4. Problem formulation: variables, operating envelope, assumptions and exclusions.
5. GT/data: generation/acquisition, rights, provenance, label rules, UNKNOWN policy, splits and hashes.
6. Method: enough detail to reproduce; complexity and compute.
7. Experimental protocol: baselines, metrics, thresholds, seeds, ablations and counterfactuals.
8. Results: all predeclared primary outcomes, uncertainty and statistical analysis.
9. Failure/robustness: OOD, sensor faults, negative results and limitations.
10. Product implications: engineering relevance without unsupported product-readiness claims.
11. Reproducibility and ethics statement: code/data availability, rights, AI-use disclosures per venue rules, conflicts and contributions.

A shared template is allowed; copying the same literature review, results or contribution text across papers is not.

## 7. Publication venue strategy — fastest credible route, zero-cost constraint

For each manuscript, shortlist 3–5 venues only after the scope and evidence package are clear:

- Tier A: reputable, well-matched journals with verified indexing and no mandatory fee for the selected publication route.
- Tier B: reputable society or publisher journals with optional OA; use the no-fee subscription route if available and compatible with funder/institution rules.
- Tier C: credible conferences/workshops or domain venues where the article type fits and fees are genuinely zero/waived.

For every candidate, record: current Scopus/WoS status directly from the index; aims/scope; article type; peer-review model; editor/board; median or recent submission-to-first-decision and acceptance-to-publication evidence where available; mandatory and optional APCs; page/overlength charges; copyright/license; preprint policy; data/code policy; and transfer options.

Do not assume a journal is Q1 because of an old metric, a publisher claim or a search snippet. Verify the relevant category and year at the time of submission. Quartiles vary by database/category/year. Never pay or submit based on guaranteed acceptance or implausibly fast publication promises. Use the Think. Check. Submit. checklist and verify all claims independently.

Preprint posting is optional, not peer review and not publication acceptance. Check journal policy, copyright, confidentiality and any IP constraints first. Submit a manuscript to one journal at a time.

## 8. 12-topic publication readiness board

Initial state for every topic: G1 HOLD from the preliminary screen; G2–G8 NOT_ASSESSED. Update only with evidence references and dated decisions. A planning wave is not a readiness status.

| Topic | Wave | Primary contribution candidate | Current decision | Next decisive action |
|---|---|---|---|---|
| C01 | 2 | Observable appearance-group robustness and open-set rejection | HOLD | Full-text review; distinguish from maturity classification. |
| C02 | 2 | Occlusion-aware multi-view geometric localization with uncertainty | HOLD | Full-text review; quantify overlap with dual-view fruit localization. |
| S01 | 2 | Robot/gait-conditioned physics-grounded traversability | HOLD | Compare with quadruped multi-cost traversability literature. |
| S02 | 1 challenger | Terrain excitation vs system anomaly separation | HOLD | Resolve close physics-informed fault diagnosis work. |
| H01 | 2 | Identity-free occupancy with measured privacy leakage/utility | HOLD | Threat model and closest occupancy-sensing review. |
| H02 | 1 | Fault-aware three-state home hazard evidence | HOLD | Define hazard GT, fault matrix and safety envelope. |
| N01 | 1 | Temporal luggage handling-event reconstruction/exposure | HOLD | Full review; synthetic GT and measurable event target. |
| N02 | 2 | Privacy-aware travel free-space and dynamic obstacle perception | HOLD | Differentiate from privacy-preserving robot navigation. |
| V01 | 3 | Vehicle-centric road/water hazard state | HOLD | Separate from generic flood-depth estimation and M01. |
| V02 | 3 | Asynchronous fault-aware multimodal risk with abstention | HOLD | Define timing/fault model and compare fusion baselines. |
| M01 | 3 | Rider-view local water depth and two-wheel hazard envelope | HOLD | Resolve V01 collision with distinct GT and viewpoint. |
| M02 | 3 | Two-wheel stability anomaly/fault under dynamic shifts | HOLD | Differentiate from established roll-angle/state estimation. |

## 9. Execution cadence and stop/go rules

### Sprint 0 — setup

- Freeze topic one-page charters and manuscript IDs.
- Build a shared evidence folder convention, run manifest and citation library.
- Freeze the pilot selection after checking full-text novelty and compute feasibility.

### Sprint 1 — evidence and GT

- Complete closest-work review for N01, H02 and S02 challenger.
- Write deterministic GT specifications and tiny synthetic fixtures.
- Run schema/hash/split validator locally; retain command, stdout/stderr and hashes.

### Sprint 2 — baseline-first experiments

- Implement the simplest baseline before complex models.
- Run smoke test, small controlled experiment, then full predeclared matrix only if the pipeline passes.
- Do not train a large model before data/GT/compute feasibility is demonstrated.

### Sprint 3 — paper and independent check

- Draft methods and protocol from actual code/configs.
- Populate results only from machine-readable run outputs.
- Reproduce key table/figure from clean environment and audit claim-to-evidence mapping.

### Sprint 4 — venue and submission

- Verify journal fit, indexing, fees and policies at submission time.
- Conduct internal technical, language, reproducibility and ethics checks.
- Submit one journal at a time; track desk decision, review, revision and final outcome separately.

### Stop/go rules

- **GO:** gap survives full-text review; rights clear; GT is independent of model predictions; primary endpoint measurable; baseline experiment feasible.
- **HOLD:** any key item unresolved; continue literature/GT design without making claims.
- **REDESIGN:** broad claim overlaps prior work; narrow target or change RQ and rerun collision review.
- **STOP:** no defensible contribution, no lawful data path, invalid GT, or infeasible evaluation under constraints.

## 10. Zero-cost implementation rules

- Local Python and standard-library tools first; CPU/small models before any GPU requirement.
- Colab Free or other free tiers only as optional, non-guaranteed resources; no dependency on availability.
- No paid API, paid cloud/GPU, paid datasets, purchases or Kaggle.
- No GitHub Actions required. Commit artifacts to the existing research branch only when requested/authorized; do not auto-merge or deploy.
- Prefer open formats: CSV/JSONL/Markdown, environment lockfiles, scripts, hashes and plain-text logs.
- Keep compute estimates and actual measured resource use in every experiment record.

## 11. Ethics, authorship and integrity controls

- List authors only for real intellectual/work contributions and obtain each author's approval and accountability; never invent collaborators or affiliations.
- Disclose AI-assisted writing/coding/analysis according to the target journal's current policy; authors remain responsible for correctness and citations.
- Cite primary work accurately; verify DOI, title, year, venue and claims against publisher/index records.
- Do not fabricate, alter or selectively omit data/results. Keep raw run outputs and failed experiments.
- Do not submit the same manuscript to multiple journals concurrently or split one result into minimally differentiated papers.
- Check human/animal/field-test approvals and privacy requirements if future physical studies involve people, homes, vehicles or identifiable data.

## 12. Success definition

A successful portfolio is not "12 papers submitted quickly." It is:

- 12 distinct, defensible topic charters;
- 12 evidence-backed G1 decisions (some may be redesign/stop);
- 12 topic-specific GT and evaluation protocols where feasible;
- reproducible experiments and complete failure reports;
- manuscripts whose claims match their evidence;
- trusted venues with transparent fees and peer review;
- product requirements and physical validation plans that remain honest about prototype status.

**Current truth:** this strategy is documented. No topic has yet passed G1, no pilot experiment has been run by this strategy, and no paper is submitted or accepted.

## References and external guidance

- PRISMA 2020 reporting guideline for systematic reviews: https://www.prisma-statement.org/prisma-2020
- PRISMA 2020 statement and checklist: https://www.prisma-statement.org/prisma-2020-statement
- Think. Check. Submit. journal trust checklist: https://thinkchecksubmit.org/journals/
- BMJ author guidance on journal fit, credentials, review quality and turnaround: https://authors.bmj.com/before-you-submit/how-to-choose-a-journal/
- Cambridge publishing ethics policy on authorship and redundant publication: https://www.cambridge.org/core/journals/data-and-policy/information/journal-policies/publishing-ethics


## 13. Canonical research-design alignment

The canonical topic IDs/titles are controlled by [PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md). The current falsifiable RQ, hypothesis, interventions, automatic GT, primary outcomes and stop conditions for every topic are controlled by [PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md](PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md), with operational methods in Protocol Version 1.1.

Use these current scope distinctions in all fast-track work:
- S02: terrain-induced vibration vs robot/system anomaly attribution (not balance-loss/recovery-state prediction as its primary target).
- H02: multimodal home hazard evidence under sensor faults (not indoor navigation/safe-hold as its primary target).
- V01: road/water perception and geometry; V02: asynchronous sensor integrity and risk fusion.
- M01: rider-view local flood depth and two-wheel hazard envelope; M02: two-wheel instability/anomaly and sensor-fault separation (not generic action-conditioned world modelling).
- AI NOMAD N01/N02 use luggage handling telemetry and privacy-aware travel perception, respectively; legacy wheel–terrain topics are deprecated under these IDs.

Wave assignments remain provisional planning choices. G1 remains HOLD for all 12, and the corrected scopes require exact closest-work re-screening before experiments or novelty claims.
