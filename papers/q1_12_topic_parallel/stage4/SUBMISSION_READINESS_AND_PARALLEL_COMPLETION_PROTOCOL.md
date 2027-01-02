# Stage 4 — evidence-backed manuscript completion dossiers (C01–M02)

**Status:** IMPLEMENTED as a research-writing/evidence audit package. This is not a completed systematic review and not a submission-ready set of empirical papers.

## Purpose
Translate the Stage 2 research specifications and Stage 3 search protocol into twelve topic-specific evidence dossiers. Each dossier records the current operational scope, literature anchors, what the sources can and cannot support, critical missing evidence, and the experiments required before claims can be made.

## Non-negotiable integrity rules
- Never invent measured results, sample sizes, statistical significance, PRISMA counts, datasets, author contributions, institutional affiliations, ethics approvals, or journal quartiles/APCs.
- Separate synthetic simulator evidence from physical sensor/robot/vehicle evidence.
- No human annotation, manual correction, or AI pseudo-labels. Ground truth must come from simulator state, geometry, physics, deterministic rules, sensor measurements or metadata. Unsupported cases are UNKNOWN.
- Do not claim the synthetic generator has run, models have trained, tests have passed, or any physical validation has occurred unless independently recorded.
- Resolve the canonical scope discrepancies in the existing SCOPE_RECONCILIATION.md through explicit founder approval; do not silently rewrite topic definitions.
- A DOI in a dossier is a discovery anchor, not a substitute for full-text screening, quality appraisal, citation-context checking, or permission to reuse data/figures.

## Submission readiness gates
1. **Scope:** one stable research question, explicit non-claims and alignment with canonical topic.
2. **Literature:** reproducible search dates/strings, deduplicated records, eligibility log, full-text screening, critical synthesis and verified references.
3. **Methods:** executable code, deterministic seeds, parameter provenance, leakage checks, baselines, ablations and uncertainty/abstention protocol.
4. **Data:** lawful file-level rights for AI training and commercial use, provenance, privacy review, SHA-256 manifests and split integrity.
5. **Results:** actual run logs, independent evaluation, confidence intervals/effect sizes, failure analysis, robustness and reproducibility.
6. **External validity:** physical calibration/field evidence where claims concern real products; otherwise explicitly label the work simulation-only.
7. **Manuscript:** complete abstract, introduction, related work, methods, results, discussion, limitations, conclusions, declarations, figures/tables, references and supplementary material.
8. **Journal:** current-year JCR category-specific Q1 and Scopus quartile independently checked; scope fit and peer-review legitimacy checked; all submission/APC/page/publication/mandatory charges verified as $0.
9. **Authorship and submission:** accurate affiliation, corresponding author email, ORCID where required, contributor approval, originality/plagiarism checks, data/code availability and final editorial compliance.

## Current evidence boundary
The present package strengthens literature positioning and exposes the highest-risk gaps. It does not produce empirical results. The existing synthetic portfolio runner and Stage 2 protocols remain NOT YET RUN. No dataset rights approval, training, statistical evaluation, physical validation, journal fee audit or submission is implied by this commit.

## Parallel execution order
- **Track A — literature:** complete all twelve searches and screening logs in parallel; retrieve and appraise full texts; verify every bibliographic field.
- **Track B — reproducibility:** run the approved zero-cost synthetic generator locally/Colab Free; audit labels, leakage, schemas and hashes.
- **Track C — experiments:** execute per-topic baselines, ablations, robustness, uncertainty and held-out tests; archive machine-readable results.
- **Track D — manuscripts:** integrate only verified sources and actual result tables; prepare figures and supplementary appendices.
- **Track E — journal compliance:** shortlist only after manuscript type and evidence maturity are clear; verify Q1 and $0 total author charges.

Tracks may proceed concurrently, but the submission gate is conjunctive: no paper is labelled READY TO SUBMIT while any mandatory gate is open.

## Per-paper status
| Topic | Literature anchors | Critical blocker before submission |
|---|---|---|
| C01 | One contrast-only coconut maturity paper | Real images, external validation, appearance-vs-maturity distinction |
| C02 | Multi-view fruit localization/calibration | Correspondence detection and physical calibration |
| S01 | Quadruped terrain traversability | Robot-specific calibration and physical validation |
| S02 | Vibration diagnosis/sensor fault | Quadruped-specific measured signals; scope reconciliation |
| H01 | Privacy-preserving occupancy | Multi-room/occupant generalization and privacy evaluation |
| H02 | Home IoT and multimodal hazard | Hazard-specific physical validation; scope reconciliation |
| N01 | IMU event recognition | Raw luggage waveforms and event ground truth; scope reconciliation |
| N02 | Thermal RC and residual diagnosis | Physical thermal bench validation |
| V01 | Flood depth and road hazard | Synchronized temporal vehicle data and threshold calibration |
| V02 | Multisensor calibration/fusion | Raw asynchronous vehicle sensor streams and ground truth |
| M01 | Video flood-depth estimation | Scooter-view image data; current scalar-feature limitation |
| M02 | Two-wheel stability and sensor faults | Validated dynamics and scooter data; scope reconciliation |

## Author declaration placeholders
These must be completed truthfully by the actual author before submission:
- Funding: state the actual funding status; do not infer.
- Conflicts of interest: author to declare.
- Author contributions: author to approve; AI assistance must be disclosed if required by journal policy.
- Data availability: provide only after lawful data release is confirmed.
- Code availability: provide a working, tested repository commit and environment specification.
- Ethics: state why formal review is or is not applicable based on the actual data and institution; do not fabricate approval.
- Acknowledgments: include only actual contributors and permissions.

## Editorial note
The strongest defensible path may not be twelve identical “full research article” submissions. Some topics may require a methods paper, simulation study, dataset paper, or scope redesign. Do not force a Q1 article type when the evidence does not support it.
