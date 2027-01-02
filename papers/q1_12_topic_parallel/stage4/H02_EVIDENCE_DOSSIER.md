# H02 — Multimodal home hazard evidence with sensor-quality gating

**Product:** AI HOME  
**Manuscript status:** Working research draft; NOT YET READY TO SUBMIT  
**Evidence status:** Literature anchors identified; full systematic screening and empirical validation remain incomplete.

## 1. Defensible research question
How reliably can multimodal home hazard evidence with sensor-quality gating be estimated under controlled variations and degraded evidence, while preserving an explicit UNKNOWN/abstention state when required information is insufficient?

## 2. Scope and operational definition
Water, smoke, temperature, electrical current and humidity evidence with sensor freshness/fault states; require at least three fresh non-faulty modalities, else UNKNOWN.

## 3. Literature anchors and relevance
Alam et al. (2024), IoT-based home automation with network mapper and MQTT, Computers and Electrical Engineering, DOI 10.1016/j.compeleceng.2024.109807; Attallah (2023), multimodal gas-leak detection using e-nose and thermal imaging, DOI 10.3390/chemosensors11070364; Heng et al. (2026), multimodal degradation-aware IoT hazard, DOI 10.3390/s26237472.

These references are discovery anchors. Before final submission, verify complete author lists, exact titles, journal/volume/pages, publication dates, DOI resolution, study design, limitations and the exact claims used in the manuscript. Screen full texts and record exclusions. Do not cite an article as direct evidence when it is only an adjacent comparator.

## 4. Proposed contribution (claim ceiling)
Scope HOLD: current generator is home-hazard evidence fusion, not the registry’s human-aware navigation task. Hazard evidence must never be called proof that a home is safe.

## 5. Required experimental programme
1. Deterministic synthetic benchmark with documented parameter ranges, seeds and simulator version.
2. Baselines: transparent deterministic rule, simple statistical/geometry baseline, and an appropriately sized learned baseline only if the approved free runtime permits it.
3. Ablations: remove each input modality/feature group; disable quality/freshness gating; remove uncertainty/abstention; vary sensor noise and calibration.
4. Robustness: held-out combinations of environment, operating condition, sensor faults, missing modalities and distribution shift.
5. Metrics: task-specific error/classification metrics, calibration, selective risk versus coverage, UNKNOWN rate, failure severity and runtime/memory where measured.
6. Statistical reporting: repeated independent seeds, confidence intervals, effect sizes and appropriate paired comparisons; no single-run claims.
7. Leakage audit: prove that simulator-only labels, hidden fault variables, ground-truth states and future information are excluded from model inputs.
8. External validation: acquire lawful independent physical measurements where the claims concern real-world product performance.

## 6. Data and automatic ground truth
Only deterministic simulator states, geometry, physics, sensor measurements, deterministic rules and metadata may supply labels. No human annotation, manual correction or AI pseudo-labels. Maintain separate synthetic and physical ground-truth fields. Unknown/unsupported states must remain UNKNOWN. Each file requires provenance, file-level rights review for AI training and commercial use, privacy review where relevant, and SHA-256.

## 7. Results that must not be fabricated
No numerical result, sample count, accuracy, F1, RMSE, confidence interval, p-value, speedup, robustness gain, physical safety claim or comparison winner is available until the experiment is run and its raw outputs are archived. Results tables in the manuscript must be populated from machine-readable logs only.

## 8. Limitations and validity threats
Primary gap: hazard-specific physical calibration, sensor fault/correlation modeling, and independent false-alarm/missed-event evaluation. Simulated sensor scores do not establish real hazard detection. Need modality ablations, correlated-fault scenarios, stale-data sweeps and calibrated decision costs.

Additional threats: simulator-to-reality gap; parameter misspecification; correlated sensor errors; threshold selection bias; dataset leakage; limited operating envelope; benchmark mismatch; and publication bias in the related literature. Discuss each threat that remains after experiments.

## 9. Manuscript completion checklist
- [ ] Search log, deduplication, inclusion/exclusion and full-text appraisal complete.
- [ ] All references verified against publisher/Crossref metadata.
- [ ] Introduction and critical related-work synthesis cite screened sources.
- [ ] Methods specify equations, assumptions, units, parameters, software versions and seeds.
- [ ] Generator executed; schemas, labels, hashes and leakage independently audited.
- [ ] Baselines, ablations, robustness and statistical analyses executed.
- [ ] Figures and tables generated from archived results.
- [ ] Results and discussion written from actual outputs only.
- [ ] Physical validation completed or claims explicitly limited to simulation.
- [ ] Canonical scope alignment approved where required.
- [ ] Journal scope, current Q1 status and total author charges verified ($0 required).
- [ ] Authorship, declarations, data/code availability and journal formatting finalized.

## 10. Current decision
**HOLD — research-writing/evidence dossier implemented; empirical manuscript completion remains blocked.** This file is not a claim of completed literature review, trained model, tested system, validated product, or submission-ready paper.
