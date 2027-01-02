# PUI89 — Fastest Full-Manuscript Review: Internal First-Pass Addendum

**Date:** 2027-01-02  
**Repository:** Pui89/PUI89-Research  
**Branch reviewed:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**PR:** #451 — OPEN / DRAFT / NOT MERGED  
**Reviewed head at inspection:** `fe4b6698a6261cce1f1b6f09d44bbd6dbda910d1`  
**Review type:** Internal AI-assisted first-pass audit of the 12 Markdown manuscripts, canonical registry, current portfolio register and existing topic reviewer notes.  
**Important:** This is not the human review by อ.โอ, not external peer review, not novelty clearance, and not a journal acceptance or submission-readiness decision.

## 1. Scope and integrity

The canonical registry v1.3 was read from the reviewed branch. All 12 canonical manuscript files and all 12 topic reviewer reports were fetched from the same branch. The registry controls topic IDs, titles, product ownership and scope. N02 remains exclusively the thermal-model residual/cooling-degradation topic and remains PROPOSED / DOCUMENTED ONLY.

The PR is open and draft, with 431 commits and 122 changed files at inspection. It was not merged. No external AI service was used, no manuscript was uploaded to Valency, and no public publication or DOI action was taken.

## 2. Portfolio disposition

| ID | First-pass disposition | Dominant scientific blocker |
|---|---|---|
| C01 | MAJOR REVISION | Synthetic image benchmark only; label ontology and real-orchard external validity unverified; nuisance-shift degradation material. |
| C02 | MAJOR REVISION | Known correspondences and fixed calibration; no detector/matcher or physical orchard test; group coverage lower-bound instability. |
| S01 | MAJOR REVISION | Learner below majority in all ten seeds; rule-derived labels and contact mechanics unvalidated; false-safe risk must dominate evaluation. |
| S02 | MAJOR REVISION | Classification does not establish source separation; inverse-crime/generator-signature risk; below-majority results in most seeds. |
| H01 | MAJOR REVISION | Synthetic occupancy utility only; identity-free inputs do not prove privacy; no adversary/linkage attack or formal privacy evidence. |
| H02 | MAJOR REVISION / SAFETY HOLD | High UNKNOWN burden and incomplete end-to-end evidence-state/fusion/risk–coverage validation; physical sensor validation absent. |
| N01 | MAJOR REVISION | One observation per sequence does not establish temporal reconstruction; event-boundary and clock/timing tests absent. |
| N02 | HOLD — PROPOSAL ONLY | No implementation, identified parameters, experiment or measured results; novelty remains unresolved against established thermal fault-diagnosis prior art. |
| V01 | MAJOR REVISION | Synthetic scenario-state baseline below majority; no calibrated image/geometry or physical road/weather validation. |
| V02 | MAJOR REVISION / NOVELTY HOLD | Fixed eligibility rule is not learned asynchronous fusion or calibrated abstention; low known coverage and no real timestamp/fault streams. |
| M01 | MAJOR REVISION | Scalar synthetic scenario baseline below majority; no rider-view image, camera calibration or metric-depth ground truth. |
| M02 | MAJOR REVISION / SAFETY HOLD | Simplified yaw/fault generator is not validated two-wheel/rider dynamics; physical fault discrimination absent. |

No manuscript is advanced to PASS or Submission-Ready by this first-pass review. The working disposition is 11 MAJOR REVISION and N02 HOLD. This does not substitute for อ.โอ's review.

## 3. High-priority cross-paper corrections

1. **Do not equate synthetic benchmark performance with real-world performance.** Every abstract, contribution statement, discussion and conclusion must retain the evidence class and external-validity boundary.
2. **Make the comparison baseline decision-critical.** Where a learner is below majority, state that plainly and redesign the task or narrow the claim; do not present accuracy alone as evidence of value.
3. **Separate label-generation rules from independent evaluation truth.** Audit for shared latent variables, deterministic target reconstruction, generator-specific shortcuts and inverse-crime.
4. **Report coverage with conditional metrics.** H02 and V02 must show UNKNOWN burden and risk–coverage/selective-risk evidence alongside conditional accuracy/sensitivity/specificity.
5. **Make safety-related error costs primary.** S01, H02, V01, V02 and M02 require false-safe/false-negative analysis, event-level metrics and abstention behavior; aggregate accuracy is insufficient.
6. **Correct task/evidence mismatch.** N01 needs temporal sequences and event boundaries; M01 needs rider-view image geometry and metric depth; C02 needs detector/matcher and calibration uncertainty; S02 needs signal reconstruction metrics rather than classification alone.
7. **Keep privacy claims narrow.** H01 may describe identity-free input design, but must not claim demonstrated privacy protection without threat model and attack-based evaluation.
8. **Keep N02 as a proposal.** Do not insert simulator output or draft code as empirical evidence until implementation, parameter identification and an independently specified experiment are completed.
9. **Complete reference verification.** DOI resolution, full-text source-to-claim matching, complete bibliographic metadata, systematic search records and patent-family searches remain open gates.
10. **Journal compliance is not established.** Verify current journal scope, indexing/quartile/year, author instructions, page/word limits, fees and article type before producing a journal-specific release.

## 4. Direct editorial defects observed in the fetched manuscript text

- **C02:** Abstract contains a duplicated `Methods:` label/paragraph start. Remove the empty duplicate label and retain one coherent methods statement.
- **S01:** Abstract has excess blank lines immediately after the heading. Normalize the abstract formatting without changing scientific content.
- **Portfolio metadata drift:** PR #451's description still cites an older H02 12,000-record / 27.13% KNOWN snapshot, while the current branch's reviewer/evidence register describes a later 36,000-record run and 27.41% KNOWN. Reconcile the PR description, manuscript, register, evidence files and run provenance to one exact current source of truth before any release.
- **Audit-version drift:** The earlier protocol-to-manuscript gap audit identifies an older reviewed commit. Re-run or explicitly version the audit against the inspected branch head before treating it as a current-head audit.

These are editorial/provenance corrections; they do not alter experimental results.

## 5. Topic-specific next actions, ordered by scientific risk

### Tier 1 — Safety, target validity and evidence-state integrity
- H02: freeze the current experiment source/configuration; reconcile the 36,000-record evidence, exact KNOWN/UNKNOWN counts, seed provenance and PR text; finish matched-coverage sensor/fusion baselines, risk–coverage, negative controls and independent bench-ground-truth protocol.
- V02: implement actual asynchronous timestamped streams and learned/calibrated abstention; test delay, jitter, drift, out-of-order delivery, dropout and missing-not-at-random faults.
- S01: redesign evaluation around false-traversable risk at matched coverage; use independent contact/dynamics evidence and identical grouped splits for all baselines.
- M02: validate the two-wheel/rider dynamics envelope and counterfactual fault-vs-disturbance separation before making instability-detection claims.

### Tier 2 — Core task/evidence mismatch
- C02: add detector/matcher and calibration uncertainty or narrow the paper explicitly to known-correspondence geometric triangulation; report coverage and region size together.
- S02: independently generate and mix source components, evaluate reconstruction and source-attribution metrics, and test unseen transfer functions.
- N01: generate continuous multi-rate sequences with event onset/offset, clock drift, jitter, dropout and independent contact-event truth.
- M01: build a calibrated rider-view image/depth benchmark; separate metric-depth estimation from the downstream hazard assessment.

### Tier 3 — External validity, privacy and novelty
- C01: freeze the operational ontology with expert review, then test rights-cleared multi-orchard data with group-disjoint external evaluation.
- H01: define an explicit adversary model; perform cross-session linkage and attribute-inference attacks; report privacy–utility trade-offs separately.
- V01: move from scalar scenario-state classification to calibrated road/water geometry and temporal warning metrics under held-out adverse conditions.
- N02: complete claim-level literature and patent-family screening before deciding whether a defensible research contribution exists; do not report empirical results yet.

## 6. Editorial fixes and release controls

The two directly observed formatting defects (C02 duplicated Methods label and S01 excess abstract whitespace) are safe to correct in the next manuscript-edit pass. No scientific values, labels, conclusions or references should be modified without checking their source evidence.

Before finalizing any correction, rerun:
- manuscript-to-registry title/scope consistency;
- abstract-to-results numerical consistency;
- methods-to-code/configuration consistency;
- table/figure-to-source-data consistency;
- reference DOI and source-to-claim verification;
- document build and rendered-page inspection;
- SHA-256 manifest and package integrity.

## 7. Human reviewer handoff — อ.โอ

Please ask อ.โอ to independently assess:
1. whether each research question is scientifically worthwhile and sufficiently novel;
2. whether the chosen methods identify the stated estimand;
3. whether the automatic ground truth is independent of the model inputs and baselines;
4. whether the statistical design and uncertainty statements are defensible;
5. whether the negative results require redesign or a narrower contribution;
6. whether each manuscript should proceed, be reframed, or be stopped.

Record อ.โอ's comments separately from this internal AI-assisted first pass. Do not attribute this report to อ.โอ.

## 8. Final decision

**Portfolio: MAJOR REVISION / HOLD.**  
**Submission-ready: 0/12 on the available evidence.**  
**Human review by อ.โอ: PENDING.**  
**Valency/external AI: NOT AUTHORIZED.**  
**PR #451: KEEP OPEN AS DRAFT; DO NOT MERGE solely on the basis of this review.**

The fastest scientifically defensible route is to repair the highest-risk evidence and task mismatches first, not to expand word counts or polish prose while the underlying claims remain unsupported.
