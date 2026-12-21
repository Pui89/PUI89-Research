# PUI89 — 12-Paper Q1 Parallel Execution Tracker

**Updated:** 2026-12-21  
**Programme:** 6 products × 12 independent research manuscripts  
**Execution mode:** Maximum-speed parallel work; zero-cost  
**Status:** Manuscript scaffolds exist; empirical and submission gates remain open.

## Non-negotiable controls

- No human annotation, manual label correction, or AI pseudo-labels.
- Ground truth must come from deterministic rules, simulator state, geometry, physics, direct sensor measurements, or traceable metadata.
- Preserve UNKNOWN when evidence is missing, corrupted, ambiguous, stale, or outside the declared operating envelope.
- Keep simulator-only oracle variables out of model inputs.
- Keep synthetic, bench, and physical evidence explicitly separate.
- No invented results, citations, datasets, licences, tests, validation, novelty, or journal acceptance.
- No paid API, paid cloud/GPU, Kaggle, or unapproved GitHub Actions.
- Data/media may be discovered worldwide, including China, subject to asset-level rights, privacy, provenance and SHA-256 review. Non-media technology dependencies remain subject to PUI89 origin/control exclusions.
- AI NOMAD 2027 product-development project is OUT OF SCOPE. N01/N02 are retained only as distinct research workstreams in the existing six-product/twelve-topic research portfolio; N02 must not be treated as the AI NOMAD 2027 design project.

## Parallel manuscript lanes

| ID | Research topic | Product | Current manuscript status | Immediate critical work |
|---|---|---|---|---|
| C01 | Deterministic Synthetic Ground Truth for Four-Class Observable Coconut Surface-Appearance Grouping | Coconut Harvest AI | Working draft | Freeze observable four-group taxonomy; audit generator/registry scope; run generator and tests |
| C02 | Multi-View Geometry-Based 3D Localization of Coconut Harvest Targets under Occlusion | Coconut Harvest AI | Working draft | Validate camera/target transforms, depth/mask alignment, occlusion splits and geometry metrics |
| S01 | Robot-Specific Terrain Traversability Assessment from Geometric and Contact-Related Synthetic Ground Truth | PUI89 Sentinel | Working draft | Freeze terrain/contact target definitions; verify physical plausibility and robot-specific assumptions |
| S02 | Signal-Based Vibration Source Attribution for a Quadruped Inspection Robot under Sensor Faults | PUI89 Sentinel | Working draft | Audit analytic vibration model, fault injection, UNKNOWN rules and leakage controls |
| H01 | Identity-Free Indoor Occupancy-State Estimation from Privacy-Constrained Multimodal Signals | AI HOME | Working draft | Resolve topic wording; define privacy-safe signal model and independent occupancy truth |
| H02 | Fault-Aware Multimodal Evidence Fusion for Indoor Home-Hazard State Assessment | AI HOME | Working draft | Novelty collision audit is HIGH/HOLD; do not claim novelty or freeze contribution prematurely |
| N01 | Inertial Event Reconstruction for Luggage Handling Using Deterministic Rigid-Body and Contact Ground Truth | AI NOMAD research track | Working draft | Reconcile canonical scope; validate rigid-body/contact assumptions and event labels |
| N02 | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control for Mobile Edge-AI Luggage | AI NOMAD research track | Working draft | Keep separate from AI NOMAD 2027; audit thermal model, residual targets and control evaluation |
| V01 | Temporal Road-Hazard State Estimation from Noisy Distance, Water-Depth and Friction Signals | PUI89 AI Global SUV | Working draft | Define hazard state and temporal truth; build scenario-separated robustness protocol |
| V02 | Asynchronous Multimodal Vehicle-Risk Evidence Fusion with Quality- and Freshness-Aware Abstention | PUI89 AI Global SUV | Working draft | Resolve registry wording; test timestamp skew, freshness, missingness and abstention |
| M01 | Rider-View Flood-Hazard Assessment with Visibility-Dependent Water-Depth Uncertainty | AI Step-Through Scooter | Working draft | Establish visibility/depth truth and uncertainty protocol; separate synthetic from real-world evidence |
| M02 | Two-Wheel Stability-Anomaly Detection under IMU and Wheel-Speed Sensor Faults | AI Step-Through Scooter | Working draft | Reconcile canonical scope; test fault observability and stability-label validity |

## Shared parallel work packages

1. **Scope and novelty:** audit canonical topic registry, generator, prior art, patents and closest competing methods independently for each paper. Scope mismatches and novelty collisions remain HOLD until resolved.
2. **Rights and provenance:** identify candidate sources; verify exact asset-level commercial use and AI-training rights, privacy, provenance, origin/control policy and file hashes before admission. Candidate registration is not dataset acquisition.
3. **Synthetic ground truth:** specify and audit deterministic topic-specific generators, model-visible inputs, hidden simulator state, UNKNOWN conditions and oracle-leakage checks.
4. **Execution:** run generator, validators and tests in an authorized zero-cost environment. Preserve commands, environment, logs, seeds, versions and SHA-256 manifests. Authored tests are not passing tests.
5. **Experiments:** freeze train/validation/test splits; execute transparent baselines, justified learned baselines, ablations, robustness/fault tests, calibration and uncertainty/abstention evaluation.
6. **Statistics:** use independent scenario families/seeds, confidence intervals and appropriate paired comparisons; report failures and negative results.
7. **Manuscript completion:** complete verified related work, methods, actual results, figures, limitations, reproducibility and references. Every table and figure must be regenerable from preserved evidence.
8. **Journal release:** verify current JCR category quartile and Scopus quartile, journal scope, indexing, editorial practices, and all submission/APC/page/publication charges. Only genuinely $0 publication routes qualify.
9. **Submission authorization:** each manuscript requires independent evidence review and Founder approval. No external submission is authorized by this tracker.

## Release gates (per paper)

| Gate | Required evidence | Current portfolio state |
|---|---|---|
| G0 Scope | Founder-approved canonical scope and title; generator/registry alignment | HOLD where mismatched |
| G1 Novelty | Current literature, patent and citation-chain audit | Not cleared; H02 HIGH/HOLD |
| G2 Rights | Approved data/model/asset manifests and SHA-256 | HOLD; no approved training source established |
| G3 Ground truth | Deterministic rule, UNKNOWN logic, no leakage | Proposed/partially implemented; audit required |
| G4 Protocol | Frozen splits, baselines, metrics, statistical plan | Not yet frozen for all papers |
| G5 Experiments | Executed generators, tests, training and results | NOT RUN / NOT VERIFIED |
| G6 Independent validation | Independent reproduction and evidence audit | NOT RUN |
| G7 Journal fit | Verified Q1 category, scope and $0 charges | NOT ASSESSED for each paper |
| G8 Submission | Complete manuscript and Founder authorization | NOT READY |

## Required manuscript structure

Each paper must contain: title; structured abstract; keywords; introduction; verified related work; explicit research gap and falsifiable questions; contributions; problem formulation; data and rights statement; topic-specific synthetic-data generation; deterministic ground-truth and UNKNOWN policy; leakage-resistant split design; baselines; experimental protocol; metrics and statistical analysis; actual results; ablations and robustness; discussion; limitations; reproducibility statement; ethics/privacy/safety statement; verified references; supplementary artifacts.

**Results policy:** Until a run is completed and independently reproducible, the Results section must say NOT YET AVAILABLE and retain empty result tables. Proposed methods must not be described as completed experiments.

## Current evidence snapshot

- PR #391 already contains 12 working manuscript drafts and a portfolio README.
- PR #314 describes the 12-topic execution control plane; its data/model approval, generation, training and validation claims remain gated.
- PR #371 documents simulator-oracle leakage controls; tests are NOT YET RUN.
- PR #281 selects S02 as a pilot only; novelty remains HOLD and Q1 readiness is NOT READY.
- PR #167 records H02 novelty collision risk as HIGH/HOLD.
- No paper is declared submission-ready by this tracker.

This tracker coordinates parallel work. It does not merge branches, run GitHub Actions, download data, train models, submit manuscripts, or override Founder approval.
