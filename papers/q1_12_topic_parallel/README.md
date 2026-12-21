# PUI89 — Twelve Parallel Q1 Manuscript Programme

**Portfolio:** 6 products × 12 topic lanes  
**Status:** Manuscript scaffolds committed for review; none is submission-ready.  
**Execution:** Synthetic generator and paper experiments are NOT YET RUN in this change.  
**Policy:** zero-cost research; no human annotation, manual label correction or AI pseudo-labels; deterministic GT only; UNKNOWN for insufficient evidence; no fabricated results; no unapproved CI or paid compute.

## Portfolio

- [C01](C01.md) — Deterministic Synthetic Ground Truth for Four-Class Observable Coconut Surface-Appearance Grouping (Coconut Harvest AI)
- [C02](C02.md) — Multi-View Geometry-Based Three-Dimensional Localization of Coconut Harvest Targets under Occlusion (Coconut Harvest AI)
- [S01](S01.md) — Robot-Specific Terrain Traversability Assessment from Geometric and Contact-Related Synthetic Ground Truth (PUI89 Sentinel)
- [S02](S02.md) — Signal-Based Vibration Source Attribution for a Quadruped Inspection Robot under Sensor Faults (PUI89 Sentinel)
- [H01](H01.md) — Identity-Free Indoor Occupancy-State Estimation from Privacy-Constrained Multimodal Signals (AI HOME)
- [H02](H02.md) — Fault-Aware Multimodal Evidence Fusion for Indoor Home-Hazard State Assessment (AI HOME)
- [N01](N01.md) — Inertial Event Reconstruction for Luggage Handling Using Deterministic Rigid-Body and Contact Ground Truth (AI NOMAD)
- [N02](N02.md) — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control for Mobile Edge-AI Luggage (AI NOMAD)
- [V01](V01.md) — Temporal Road-Hazard State Estimation from Noisy Distance, Water-Depth and Friction Signals (PUI89 AI Global SUV)
- [V02](V02.md) — Asynchronous Multimodal Vehicle-Risk Evidence Fusion with Quality- and Freshness-Aware Abstention (PUI89 AI Global SUV)
- [M01](M01.md) — Rider-View Flood-Hazard Assessment with Visibility-Dependent Water-Depth Uncertainty (AI Step-Through Scooter)
- [M02](M02.md) — Two-Wheel Stability-Anomaly Detection under IMU and Wheel-Speed Sensor Faults (AI Step-Through Scooter)

## Mandatory release gates for every paper

1. Founder-approved topic scope and title; resolve registry/generator mismatch.
2. Lawful data rights, provenance, privacy, origin/control and SHA-256 admission.
3. Deterministic GT audit; no oracle leakage; explicit UNKNOWN behaviour.
4. Generator and test execution with preserved logs and environment.
5. Frozen split protocol; baseline, ablation, robustness and calibration results.
6. Independent reproduction of every table and figure.
7. Verified literature and journal-scope/indexing/fee review.
8. Author approval before submission.

## Critical scope reconciliation

The implementation-aligned generator and Shared AI Core registry do not currently agree on several topic definitions. Examples include C01 (observable appearance groups vs maturity-stage wording), S02 (vibration attribution vs balance-loss prediction), H02 (home-hazard evidence vs human-aware navigation), N01 (luggage handling events vs wheel-terrain interaction), and M02 (stability anomaly under sensor faults vs hybrid action-conditioned prediction). H01, S01 and V02 also need tighter wording. These are **HOLD** items: this pack records generator-aligned working scopes but does not silently redefine Founder-approved canonical topics. Reconcile before freezing paper titles or submitting.

## Evidence boundary

The current repository has a fast-track runner and synthetic topic generators, but this manuscript-pack change does not execute them. No training, experimental result, physical calibration, field validation, product safety claim or journal submission is asserted. Synthetic-only results must be labelled as such.


## Manuscript expansion update (2026-12-21)

Each of the 12 topic drafts now includes a topic-specific formalization or signal model, falsifiable hypotheses, experiment matrix, baseline/ablation plan and selected related-work references with DOI links. A shared experimental protocol is available in [EXPERIMENTAL_PROTOCOL.md](EXPERIMENTAL_PROTOCOL.md). These additions are proposed methods and literature positioning; they are not executed results.

### Scope and evidence caveats

- C01 is explicitly observable appearance grouping, not biological maturity classification.
- Several registry/generator mismatches remain unresolved and are HOLD before title freeze: C01, S02, H02, N01 and M02; H01, S01 and V02 need tighter scope wording.
- Some current generators emit structured feature vectors rather than raw images or full continuous sensor waveforms. Manuscripts must not imply image-CNN or continuous-signal experiments unless the generator is extended and actually run.
- Reference lists are preliminary, not exhaustive. Verify complete author metadata, page ranges, DOI resolution and relevance during final literature review.
- Results sections remain empty until the local CPU execution, audits, baselines, ablations and robustness tests are completed and independently reproduced.


## Additional programme artifacts

- [Experimental protocol](EXPERIMENTAL_PROTOCOL.md)
- [Literature review and positioning matrix](LITERATURE_REVIEW_MATRIX.md)
- [Canonical scope reconciliation audit](SCOPE_RECONCILIATION.md)
- [Portfolio status and evidence gates](PORTFOLIO_STATUS.md)
