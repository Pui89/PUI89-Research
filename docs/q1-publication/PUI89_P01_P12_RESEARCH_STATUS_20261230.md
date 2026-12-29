# PUI89 P01–P12 Research Status Board

**Status date:** 30 December 2026  
**Scope authority:** P01–P12 Implementation Pack v1.0 (23 December 2026), Founder-confirmed 29 December 2026.  
**Branch:** `gpt/p01-p12-canonical-scope-lock-20261229`  
**Status semantics:** PASS = artifact inspected/verified; STARTED = preliminary work exists but gate incomplete; PENDING = not yet evidenced; NOT RUN = no execution evidence; BLOCKED = a named dependency prevents the next gate.  
**Important:** This board is a progress snapshot, not a claim that any paper is complete or submission-ready.

## Portfolio summary

- Scope lock and updated governance documents: PASS.
- Six core taxonomy/governance files read back after writes: PASS.
- Topic-specific literature discovery: STARTED for P01, P02, P03, P04, P06, P07, P08, P11 and P12; P05, P09 and P10 still need targeted source discovery.
- Primary-source/full-text/DOI/reference-by-reference audit: PENDING for all 12.
- Novelty clearance: PENDING for all 12.
- Final RQ/hypotheses/variables/assumptions/non-claims: PENDING formal topic-level lock for all 12.
- New P01–P12 topic protocols: PENDING.
- Synthetic simulators and deterministic dataset generators: NOT VERIFIED for the current P01–P12 scope.
- Baselines/proposed methods/experiment runners: NOT VERIFIED for the current P01–P12 scope.
- Unit tests, integrity/leakage/physics/reproducibility checks: NOT RUN / NOT VERIFIED for the current P01–P12 scope.
- Baseline/ablation/robustness/sensitivity experiments: NOT RUN.
- Measured results, confidence intervals and statistical tests: NOT AVAILABLE.
- Full manuscripts and journal-specific submission packages: NOT STARTED.
- No measured results, trained models, rights approvals, independent validation or submissions are claimed by this board.

## Per-topic status

| ID | Product | Literature discovery | Primary-source & DOI audit | Gap / RQ / hypotheses | Method & protocol | Synthetic benchmark / GT | Code / tests | Experiments / analysis | Manuscript / submission |
|---|---|---|---|---|---|---|---|---|---|
| P01 | Coconut Harvest AI | STARTED — coconut maturity/appearance literature leads located; existing work already classifies maturity. | PENDING | PENDING — must separate observable appearance groups from biological maturity. | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P02 | Coconut Harvest AI | STARTED — synthetic fruit 6D pose and RGB-D localization leads located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P03 | AI HOME | STARTED — event-based edge vision and privacy-aware occupancy leads located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P04 | AI HOME | STARTED — edge privacy, information leakage and edge privacy-model profiling leads located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P05 | PUI89 Sentinel | PENDING — targeted literature discovery required. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P06 | PUI89 Sentinel | STARTED — adaptive quadruped locomotion and cross-simulator validation leads located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P07 | AI NOMAD | STARTED — social navigation evaluation principles and quantitative benchmark metrics located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P08 | AI NOMAD | STARTED — wheel/soil interaction, slip estimation and wheel-terrain modelling leads located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P09 | PUI89 AI Global SUV | PENDING — targeted literature discovery required. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P10 | PUI89 AI Global SUV | PENDING — targeted literature discovery required. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P11 | AI Step-Through Scooter | STARTED — LiDAR/camera flood-depth estimation leads located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |
| P12 | AI Step-Through Scooter | STARTED — motorcycle dynamics and control-oriented world-model leads located. | PENDING | PENDING | PENDING | NOT VERIFIED | NOT VERIFIED | NOT RUN | NOT STARTED |

## Existing work that must not be misrepresented

An earlier 72-row research ledger and 12-topic infrastructure work existed under the previous taxonomy and had a status of 2 PRIMARY topics plus 10 CROSS_PRODUCT_TRANSFER_SCREEN entries, with zero approved datasets, admitted payloads, training runs, validated checkpoints or evaluations at that time. Because the Founder has now selected a materially different P01–P12 scope, those earlier rows and implementations are not automatically transferable. They require explicit topic-by-topic mapping and technical revalidation before they can count toward any current P01–P12 gate.

## Next execution gates

1. Complete primary-source discovery for P05, P09 and P10.
2. For every P01–P12 reference candidate, inspect publisher/primary record, DOI resolution, authors, title, venue, date, version and access/licence. Remove unverifiable or irrelevant references.
3. Build a claim-level related-work matrix and novelty-risk register. Do not claim novelty until competing work has been screened.
4. Freeze topic-specific RQs, hypotheses, variables, assumptions, non-claims and automatic-GT contracts.
5. Implement the smallest deterministic synthetic benchmark for each topic; then baselines, proposed methods and experiment runners.
6. Run tests and experiments locally with recorded environment, commit, seeds, configs, hashes, logs and outputs.
7. Write Results only from measured outputs; report uncertainty, confidence intervals, statistical methods and failures.
8. Independently trace every manuscript claim to a source, code path, configuration, log or measured result before submission.

## Global controls

- Exactly 12 active topics; P01–P12 only. Previous C01–M02 identifiers are historical.
- Synthetic-only core; deterministic automatic GT from simulator state, geometry, physics and sensor metadata.
- No human annotation, manual label correction or AI pseudo-labels.
- Zero-cost/free-only; no paid API, cloud/GPU, paid service or Kaggle dependency.
- Rights/provenance/AI-training/commercial-use checks and SHA-256 required for every external file. Unclear, NC, ND or research-only rights are not admitted.
- China-origin media only if file-level rights clear; China-origin models, weights, cloud, compute, hardware, sensors, components and platform dependencies prohibited.
- Synthetic results must not be presented as physical validation or product safety evidence.
- No fabricated citations, novelty, experiments, metrics, confidence intervals, validation or submission status.
