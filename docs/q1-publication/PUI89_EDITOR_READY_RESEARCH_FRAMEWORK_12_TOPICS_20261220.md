# PUI89 Editor-Ready Research Framework — 12 Canonical Topics

**Document date:** 2026-12-20  
**Status:** DOCUMENTED / PROPOSED  
**Applies to:** C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02  
**Naming authority:** `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`

## 1. Purpose

This framework is designed to reduce avoidable editorial desk-rejection risk and improve the probability that a technically sound manuscript is considered suitable for external peer review. It does not guarantee editorial screening success, peer-review acceptance, a Q1 placement, or publication.

It complements (and does not replace) the PUI89 12-topic Research Strengthening Standard. Research strengthening concerns scientific quality; this framework adds an explicit journal-fit, editorial-communication, manuscript-readiness, and submission-integrity layer.

## 2. Editorial decision principle

An editor should be able to identify, from the title, abstract, cover letter, and initial manuscript review:

1. **Fit:** why the manuscript belongs in this journal and matters to its readership.
2. **Problem:** what consequential research problem is being addressed.
3. **Contribution:** what the work adds beyond the closest prior studies.
4. **Evidence:** what experiments substantiate each central claim.
5. **Readiness:** whether the methods, reporting, ethics, data rights, and submission package are credible and complete.

A manuscript can be rejected despite strong technical work if it is outside scope, unclear, insufficiently evidenced, methodologically weak, or non-compliant.

## 3. Ten editorial-readiness dimensions

| Dimension | Required evidence before submission |
|---|---|
| 1. Journal scope fit | A journal-specific scope statement identifying the journal's relevant aims, article type, readership, and recent comparable papers. |
| 2. Clear contribution | Two or three concise, falsifiable contribution statements; each must map to a method or result in the manuscript. |
| 3. Significance | A concrete problem statement explaining who or what is affected and why solving it matters. Avoid unsupported market or societal-impact claims. |
| 4. Evidence sufficiency | Results that directly support the main claims, with appropriate uncertainty and limitations. Proposed experiments are not results. |
| 5. Competitive baselines | Relevant conventional and current methods, fairly implemented or transparently sourced, with comparable data and evaluation conditions. |
| 6. Methodological rigor | Defined data, ground-truth contract, splits, metrics, parameter choices, controls, and statistical procedures where appropriate. |
| 7. Robustness and generalization | Independent evaluation across relevant conditions, including difficult cases and distribution shifts; report failure modes. |
| 8. Practical significance | Quantified operational implications where measurable, such as latency, memory, energy, reliability, or decision quality. |
| 9. Manuscript clarity | Accurate title and abstract, logical structure, readable figures/tables, consistent terminology, and professional language. |
| 10. Integrity and compliance | Verified data provenance and rights, privacy/ethics review where applicable, originality, complete declarations, and journal-format compliance. |

## 4. Three submission gates

### Gate A — Editorial Fit

- The journal's aims and scope explicitly accommodate the problem and contribution.
- The selected article type is appropriate.
- The title and abstract communicate the problem, approach, actual evidence, and contribution without hype.
- The cover letter explains journal fit and the manuscript's specific contribution.
- Recent papers from the target journal have been checked for topical and methodological relevance.
- No claim of guaranteed acceptance or Q1 status is made.

**Gate A outcome:** PASS / HOLD. A scope mismatch is a STOP condition; select a better-fit journal rather than disguising the paper's scope.

### Gate B — Scientific Strength

- The research question and hypotheses are testable and include rejection/failure criteria.
- The closest prior work is identified and compared claim by claim.
- Ground truth is valid for the stated task and its provenance is documented.
- Strong baselines, ablations, stress tests, and independent splits are included as appropriate.
- Metrics match the claims; uncertainty, errors, and negative results are reported.
- Conclusions do not exceed the evidence or evaluation domain.
- Synthetic, simulated, bench, and physical evidence are clearly separated.

**Gate B outcome:** PASS / CONDITIONAL / HOLD. Missing experiments or unsupported claims require HOLD, not optimistic wording.

### Gate C — Submission Integrity and Completeness

- Every dataset and asset has documented provenance and the necessary commercial-use and AI-training rights for the intended use.
- Privacy, consent, ethics approval/exemption, and safety matters are addressed where applicable.
- Authorship, affiliations, funding, conflicts of interest, acknowledgements, and use-of-AI disclosures follow the target journal's current rules.
- The manuscript is original, not simultaneously submitted elsewhere, and all cited sources are accurate.
- Figures, tables, supplementary files, data/code statements, references, and required declarations are complete.
- The cover letter and submission metadata agree with the manuscript.

**Gate C outcome:** PASS / HOLD. Any unresolved rights, ethics, authorship, originality, or declaration issue blocks submission.

## 5. Editor-facing manuscript package

Prepare these items for each target journal:

1. **Title:** specific, informative, and proportionate to the demonstrated result.
2. **Abstract:** problem and gap; objective; method; data/evaluation design; principal quantitative results (only when actually measured); contribution; limitations where required by the journal.
3. **Keywords:** terms used by the journal's research community, not marketing slogans.
4. **Introduction:** importance of the problem, closest prior work, precise gap, research question, and numbered contributions.
5. **Related work:** balanced coverage of the closest competing methods; distinguish genuine differences from implementation variations.
6. **Methods:** enough detail to assess validity and reproduce the work.
7. **Results:** clear comparisons, uncertainty, ablations, robustness and failure analysis.
8. **Discussion:** interpretation, practical meaning, limitations, and what remains unverified.
9. **Figures and tables:** legible at journal scale; each should answer a research question rather than decorate the paper.
10. **Cover letter:** journal-specific fit, central contribution, significance, article type, and required originality/author declarations.

Do not put claims in the abstract or cover letter that are not supported in the manuscript.

## 6. Cover-letter content checklist

A cover letter should briefly state:
- the manuscript title and article type;
- the research problem and why it is relevant to this journal's readership;
- the specific contribution relative to the closest prior work;
- the strongest evidence supporting the contribution;
- confirmation of originality, exclusive submission, and required author approvals, when accurate;
- any journal-required declarations or explanations.

Do not flatter editors, claim that the work is certain to be accepted, or use generic statements such as “AI is rapidly growing” as the main justification.

## 7. Topic-specific editorial positioning checklist

The canonical titles and scopes are controlled only by the registry named above. The descriptions below are positioning prompts, not title changes or novelty approvals.

| Topic | Editor-facing question to answer | Evidence emphasis |
|---|---|---|
| C01 | Why is appearance-group classification under visual variation a meaningful coconut-vision problem? | Clearly defined observable groups, deterministic/synthetic GT, unseen lighting/viewpoint/surface tests, UNKNOWN handling. |
| C02 | What does occlusion-aware 3D reconstruction add beyond existing fruit localization and multi-view geometry? | 3D localization error, calibration/occlusion sensitivity, uncertainty propagation, single-/multi-view and geometry baselines. |
| S01 | Why must traversability depend on robot capability rather than terrain appearance alone? | Robot-conditioned evaluation, held-out terrain/configurations, uncertainty calibration, capability-relevant baselines. |
| S02 | How does the method distinguish terrain-induced vibration from robot anomalies? | Independent physical interventions, source-attribution evidence, fault/terrain baselines, false-attribution analysis. |
| H01 | How can useful occupancy be estimated without identifying residents? | Occupancy utility, privacy leakage assessment, layout/domain shifts, identity-free design evidence. |
| H02 | How are home hazards assessed when sensors fail or disagree? | Hazard / supported no-hazard / UNKNOWN evidence, injected faults, false-safe rate, risk-coverage and detection delay. |
| N01 | What new information is recovered by multimodal luggage handling-event reconstruction? | Event-boundary quality, temporal uncertainty, payload/orientation/contact variation, IMU-only and other baselines. |
| N02 | How does thermal-model residual analysis distinguish cooling degradation from normal workload and ambient changes? | Controlled cooling/workload/ambient/sensor-fault interventions, diagnosis delay, energy-temperature trade-offs. |
| V01 | What vehicle-centric road and water-hazard evidence is added under adverse conditions? | Road/water geometry, visibility/weather stress tests, calibration and uncertainty, relevant perception baselines. |
| V02 | Why does asynchronous event-time fusion improve risk estimation or abstention over conventional fusion? | Timestamp jitter/staleness/dropout tests, event-time vs arrival-time comparisons, fault-aware abstention metrics. |
| M01 | How does rider-view geometry support floodwater depth estimation and two-wheel hazard assessment? | Camera-pose and road-reference uncertainty, depth error, reflections/visibility/pitch stress tests. |
| M02 | How are instability, road disturbance, and sensor faults distinguished for two-wheel systems? | Independent interventions, physics-consistent attribution, fault baselines, false alarms and detection lead time. |

## 8. Journal selection and metrics

For every candidate journal, record the date checked and verify information from current official journal pages and recognized indexing sources:

- aims and scope, accepted article types, and recent comparable articles;
- indexing status and the exact ranking system, year, and subject category;
- JCR quartile/JIF separately from Scopus CiteScore quartile/rank;
- time to first decision, review time, time to acceptance, and publication time where disclosed;
- open-access options, APC, subscription route, and any mandatory charges;
- editorial policies, data/code expectations, ethics requirements, and submission checklist.

Do not equate a short time to first decision with fast peer review or high acceptance probability: first-decision statistics may include desk rejections. Metrics vary by year and category. Q1 is category- and ranking-system-specific, not a universal journal property.

Use journal-matching tools as a shortlist aid only. Confirm fit manually against the current journal scope and recently published papers. Never select a journal solely by impact factor or speed.

## 9. PUI89 evidence and ground-truth safeguards

- No human annotation, manual label correction, or pseudo-labels.
- Permitted automatic ground truth: synthetic scene geometry, simulator state, physics, sensor measurements, deterministic rules, and metadata.
- Model predictions are not ground truth. Unsupported labels or states remain UNKNOWN.
- Record dataset/source, license and rights evidence, privacy review, file inventory, SHA-256, preprocessing, split logic, configuration, and random seeds.
- Separate synthetic, simulated, bench, and physical results. Synthetic evaluation does not establish real-world or product validation.
- Report actual experiments only. Do not invent numerical results, comparisons, citations, acceptance status, or validation claims.

## 10. Universal pre-submission audit

Mark each item PASS / HOLD / NOT APPLICABLE and attach evidence:

- [ ] Target journal scope and article type verified from current official sources.
- [ ] Recent comparable papers reviewed; scope-fit rationale written.
- [ ] Research question, gap, and contributions are explicit and defensible.
- [ ] Closest prior work and differences are documented.
- [ ] Every central claim maps to evidence in the results.
- [ ] Ground-truth contract, data splits, baselines, metrics, and statistical methods are documented.
- [ ] Ablation, robustness, generalization, and failure analyses are adequate for the claims.
- [ ] Limitations and evidence-domain boundaries are explicit.
- [ ] Data rights, provenance, privacy, and ethics are cleared.
- [ ] Authorship and all declarations are confirmed by the authors.
- [ ] Manuscript, figures, references, supplementary materials, and cover letter meet current author instructions.
- [ ] No simultaneous submission or unsupported claims.

**Submission decision:** READY TO SUBMIT only when all applicable items pass and no critical HOLD remains. Otherwise HOLD and identify the missing evidence or correction.

## 11. Status at creation

| Area | Status |
|---|---|
| Framework and topic-specific editor prompts | DOCUMENTED |
| Canonical topic titles/scopes | Unchanged; registry remains sole authority |
| Existing Research Strengthening Standard | Companion document; not replaced |
| Live journal scope/metrics audit for all 12 | NOT YET VERIFIED |
| Topic-specific experimental evidence | NOT ESTABLISHED by this document |
| Novelty / prior-art clearance | HOLD; this framework does not grant Novelty PASS |
| Training, testing, validation, physical validation | NOT ESTABLISHED |
| Q1 status or editorial acceptance | NOT CLAIMED |

## 12. Change control

This document is a companion submission-readiness standard. It does not rename topics, change research scope, approve a journal, establish novelty, certify dataset rights, or authorize training, deployment, manuscript submission, or merging. The canonical registry remains the sole authority for the 12 topic IDs and titles. Update this framework only through a reviewed pull request with supporting evidence.
