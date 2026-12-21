# PUI89 — 12 Q1 Manuscript Portfolio Status

**Last updated:** 2026-12-21  
**Repository change:** Draft PR #391  
**Status:** Expanded working manuscripts; not submission-ready.

## Completed in this branch

- Twelve topic-specific manuscript files: C01, C02, S01, S02, H01, H02, N01, N02, V01, V02, M01, M02.
- Each manuscript has an abstract, problem statement, gap/questions, proposed contributions, topic-specific inputs and deterministic GT, methods, metrics, results placeholders, discussion, limitations and reproducibility policy.
- Topic-specific mathematical/signal formulation, falsifiable hypotheses, experiment matrix, baselines/ablations and selected related work added to all 12.
- Cross-paper experimental protocol added.
- Literature review/positioning matrix added.
- Generator-vs-registry scope reconciliation audit added.
- Selected DOI metadata corrected after source verification.

## Evidence status by research stage

| Stage | Status | Evidence boundary |
|---|---|---|
| Manuscript scaffolding | IMPLEMENTED | Draft text in repository |
| Topic-specific methods expansion | IMPLEMENTED | Proposed methods aligned to generator where noted |
| Preliminary literature map | IMPLEMENTED / INCOMPLETE | Selected references only; not systematic review |
| Canonical scope reconciliation | HOLD | Founder decision needed for material conflicts |
| Synthetic data generation | NOT YET RUN in this work | No new generated datasets claimed |
| Schema/GT audit | NOT YET RUN in this work | Existing code checks not executed here |
| Baseline training/evaluation | NOT YET RUN | No scores or results |
| Ablation/robustness experiments | NOT YET RUN | Experiment plans only |
| Physical calibration/field validation | NOT YET DONE | No physical sensor/product evidence |
| Journal selection and fee audit | NOT YET DONE | No journal selected or charges verified |
| Submission | NOT SUBMITTED | No paper sent to a journal |

## Known structural limits in current synthetic generators

- C01 currently generates structured appearance features, not orchard images.
- C02 uses synthetic calibrated projections and known view IDs; correspondence matching and field calibration are not solved.
- S01 uses a deterministic terrain-threshold rule, not a validated locomotion/contact model.
- S02 generates synthetic vibration episodes; no physical Sentinel vibration recording is present.
- H01 uses synthetic identity-free feature channels; no household data are present.
- H02 uses thresholded synthetic sensor evidence; no certified home alarm or field trial.
- N01 generates event-conditioned inertial/contact features, not a full raw luggage waveform corpus.
- N02 uses a simplified single-node RC model; no measured luggage thermal parameters.
- V01 currently samples scenario-level scalar states; continuous road trajectories are a needed extension.
- V02 uses normalized synthetic hazard scores and timestamp ages, not raw automotive sensor streams.
- M01 uses scalar depth/current/visibility features, not rider-view image-based depth estimation.
- M02 uses a simplified yaw equation, not validated two-wheel vehicle dynamics.

## Publication decision

These documents are research working drafts, not complete submission-ready Q1 papers. Q1 publication requires a defensible original contribution, complete direct literature review, verified results, independent reproduction, correct author contribution statements, ethical/data-rights clearance and a current-year journal/category/fee audit. No fabricated results or references may be added to close gaps.
