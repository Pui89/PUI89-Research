# PUI89 Four-Paper Master Release — Execution Record

**Date:** 2027-01-02  
**Release branch:** `release/four-paper-fast-execution-20270102`  
**Base:** `research/coconut-three-paper-prework-20270102`  
**Purpose:** One evidence-controlled release index for three promotion manuscripts plus the independent PSP-C03 journal manuscript.  
**Integrity rule:** This file records verified repository state and executed corrections only. It does not convert missing evidence into PASS or submission readiness.

## 1. Authoritative scope and identity

**Founder-approved Synthetic-First standard (2 January 2027):** all 12 canonical topics use synthetic data, including synthetic images and/or videos as appropriate. Real photographs, field trials and physical tests are optional external-validity extensions unless an approved research question or explicit journal claim requires them. Absence of real data is not an automatic failure gate. Synthetic papers must still validate generator/simulator assumptions, deterministic GT, data integrity, independent splits, leakage, scenario coverage, multi-seed reproducibility, fair baselines, uncertainty, statistics and novelty. Claims are limited to the tested synthetic environment and parameter envelope. Expert taxonomy review is required only for claims of expert-defined or real-world semantic validity; deterministic synthetic labels instead require auditable definitions, boundary cases and counterexamples.

The canonical registry is `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md` (version 1.3, dated 2026-12-30). It preserves 12 topic IDs. C02-R (reachability) and C02-S (system-level safety-aware planning/fault recovery) are subordinate studies under C02, not additional topic IDs.

For this release, keep four manuscript packages distinct:

1. **Promotion Paper 01 — C01:** *Automatic Coconut Appearance-Group Classification under Visual Variations*.
2. **Promotion Paper 02 — C02 with C02-R:** C02 localization/geometric reconstruction plus a separately evidenced reachability sub-study. C02 localization metrics are not reachability evidence.
3. **Promotion Paper 03 — C02-S:** system-level safety-aware harvesting planning, fault detection and recovery. It must have its own simulator, ground truth, faults, baselines, metrics and results. It is not PSP-C03.
4. **International journal paper — PSP-C03:** *Scenario-Based Fail-Closed Dynamic-Hazard Verification and Recovery Planning for Robotic Coconut Harvesting in Synthetic Orchard Environments.* This is a separate manuscript and evidence stream, not a relabeling of C02-S.

The registry's canonical topic IDs and boundaries remain unchanged. The PSP-C03 package title is a manuscript package label and does not create a thirteenth topic ID.

## 2. Baseline inspected

- Repository: `Pui89/PUI89-Research` (accessible, push permission reported by repository listing).
- Release base branch: `research/coconut-three-paper-prework-20270102`.
- Canonical registry read from `main`.
- Existing C01 manuscript and synthetic evidence read from the prework branch.
- Existing C02 manuscript and five-seed evidence read from the prework / Q1 execution branches.
- Existing prework gap audit read from `research/coconut-three-paper-prework-20270102`.
- The 2026-12-30 scope-amendment path referenced by the registry returned NOT_FOUND on `main`; the registry itself contains the approved C02-R/C02-S scope mapping. Do not claim the amendment file was inspected.

## 3. Per-paper evidence status

### Paper 01 — C01

**Current evidence found**
- Working manuscript: `papers/q1_12_topic_parallel/C01.md`.
- Evidence: `papers/q1_12_topic_parallel/evidence/C01_IMAGE_BENCHMARK_EVIDENCE_20270101.md`.
- Synthetic benchmark: 6,000 procedural 96×96 RGB images; five deterministic seeds; 1,200 object groups; five views per group; group-disjoint 3,600/1,200/1,200 split.
- Image-only HSV histogram + RBF-SVM: pooled accuracy 68.92%; macro-F1 68.21%; group-bootstrap 95% CI for macro-F1 64.21–71.91%.
- Synthetic nuisance holdouts: unseen background 51.51%; high occlusion 55.43%; extreme viewpoint 63.99%; high illumination 61.15%.
- Structured latent-parameter baselines and exact generator rule are oracle/reference analyses, not image-only deployment baselines.

**Decision**
- Synthetic benchmark execution: VERIFIED in the existing evidence record.
- G1 novelty: HOLD pending claim-level prior-art review; absence of expert taxonomy certification is not itself a failure under the deterministic synthetic-label scope.
- G4 synthetic dataset/GT integrity: existing evidence reports independent decoding, SHA-256, unique IDs, deterministic label recomputation and group-disjoint splits PASS; renderer/construct validity remains bounded to the declared synthetic generator.
- G6 statistical validity: partial evidence exists (five seeds and group-bootstrap intervals); complete the prespecified statistical and robustness audit before gate closure.
- Submission readiness: NO-GO because novelty, full statistical audit, independent review and journal compliance remain open.

**Highest-priority closure**
- Freeze and document observable parameter definitions, deterministic label function, boundary cases and counterexamples.
- Conduct documented systematic literature/patent search and claim-level novelty comparison.
- Extend synthetic-only ablations and robustness only where they resolve a stated weakness; retain group-level uncertainty and nuisance-specific results.
- Do not add real-image collection or expert taxonomy certification as mandatory work unless the research claim is deliberately expanded beyond the synthetic scope.

### Paper 02 — C02 + C02-R

**Current evidence found**
- Working manuscript: `papers/q1_12_topic_parallel/C02.md`.
- Evidence: `papers/q1_12_topic_parallel/evidence/C02_SYNTHETIC_5SEED_EVIDENCE_20270101.md`.
- Five seeds × 1,200 structured records; SHA-256/record-count checks and scenario-group split audit reported PASS in the evidence record.
- Mean 3D error 0.070823 m (between-seed SD 0.003989 m); mean range MAE 0.070614 m; mean per-seed P95 0.220206 m.
- Corrected validation selector chooses scale 1.25 in all five seeds; held-out point position coverage mean 97.20%.
- Group-bootstrap lower bound remains below 95% in three of five seeds.
- Group-max conformal comparator mean group coverage 95.56%; one seed 91.67%; mean radius 24.4% larger.
- Known correspondences and fixed pinhole calibration; no detector, RGB-D image pipeline, physical camera calibration or orchard validation.

**Executed correction in this release**
- Updated the C02 abstract to report the corrected selector and the unresolved group-bootstrap uncertainty rather than the superseded 84.44% group-coverage statement as the primary result.
- Corrected the seed typo `8905` to `8901`.
- Clarified the original selector's group-level under-coverage and revised the proposed contribution wording.

**Decision**
- Existing synthetic geometry baseline: VERIFIED as synthetic-only.
- Calibration selector unit/integrated tests: reported 15/15 PASS in the linked workflow evidence; not a full paper gate.
- G1 novelty: HOLD; recent multi-view fruit localization and conformal 3D reconstruction prior art materially narrow the gap.
- G4 synthetic geometry/observation GT: PARTIAL; current evidence uses known correspondences and structured synthetic projection records, not a verified rendered image/depth perception pipeline. This is a synthetic-scope evidence gap, not a requirement for real photographs.
- C02-R reachability: NOT VERIFIED in the inspected evidence; no reachability conclusion may be inferred from localization error.
- Submission readiness: NO-GO.

**Highest-priority closure**
- Complete the synthetic image/depth observation and renderer pipeline if required by the final C02 claim; test calibration perturbation, correspondence failure and occlusion.
- Compare against strong, fair multi-view/robust geometry and uncertainty baselines.
- Create independent C02-R reachability GT and test robot kinematic/collision constraints; keep it separate from C02 localization metrics.
- Use group-aware precision/power rationale and predeclared test splits.

### Paper 03 — C02-S (promotion manuscript)

**Current evidence found**
- Registry defines C02-S as a subordinate system-level safety-aware planning and fault-recovery study under C02.
- Inspected prework audit did not find an independent C02-S manuscript/evidence package at its inspected baseline.
- Existing C02 localization and C02-R reachability metrics cannot be used as C02-S outcomes.

**Decision**
- Implementation/experiments: NOT VERIFIED.
- Independent simulator, scenario ground truth, fault injection, matched baselines, safety/recovery metrics and multi-seed results: NOT VERIFIED.
- G1–G10: HOLD / NOT EVALUABLE.
- Submission readiness: NO-GO.

**Highest-priority closure**
- Define C02-S independently with simulator-only truth kept out of planner inputs.
- Freeze orchard-layout and fault-combination splits; compare nominal, retry-only, reactive replanning and supervised safe-stop/retreat/abort policies under equal sensing and compute budgets.
- Report collision incidence, continuous clearance, unsafe motion after fault, detection/containment latency, correct stop/abort, recovery success by fault, task completion and uncertainty/UNKNOWN rates.
- Keep C02-S outcomes distinct from PSP-C03.

### International paper — PSP-C03

**Current evidence found**
- No independent PSP-C03 manuscript or topic-specific evidence file was found in the inspected prework baseline. The 140/140 software-test and 480 planar two-link scenario figures previously reported in conversation are not independently re-verified by this repository inspection and are not accepted here as physical safety evidence.
- Direct recent prior art identified in the prework audit: Thimmaiah & Poobalasubramanian (2026), *Journal of Field Robotics*, DOI 10.1002/rob.70385. Broad coconut digital-twin, IK/SAC, retry and recovery novelty claims are therefore not defensible without a claim-level distinction.
- RA-L is only a candidate journal, not a frozen target. Its 8-page cap is an absolute maximum; target 6 pages. Essential scientific information must remain in the manuscript and supplementary text/figures must not be used to evade the cap.

**Decision**
- Independent PSP-C03 simulator/ground truth/experiments: NOT VERIFIED in inspected repository baseline.
- Oracle/non-oracle fair comparison: NOT VERIFIED.
- Dynamic-hazard coverage, fail-closed, compound faults, continuous collision/swept volume, recovery metrics: NOT VERIFIED as an independent evidence package.
- Physical validation: NOT AVAILABLE / NOT VERIFIED.
- G1–G10: HOLD / NOT EVALUABLE.
- Submission readiness: NO-GO.

**Highest-priority closure**
- Establish a distinct fault-injection safety-assurance benchmark contribution, if claim-level prior-art review supports it.
- Planner inputs must contain only causal observations available at decision time. Keep future truth and injected fault labels in evaluator-only records.
- Compare oracle only as an explicitly non-deployable upper bound against a causal non-oracle planner with matched information, compute and collision geometry.
- Verify continuous swept-volume collision checking in the declared geometry; label planar two-link tests as planar simulation only, never full 3D physical validation.
- Predeclare dynamic-hazard and compound-fault distributions; evaluate safe stop/abort and recovery success/failure by fault and severity.
- Fit all essential methods/results/figures/references/limitations within a rendered IEEE two-column PDF of no more than 8 pages (prefer 6).

## 4. Cross-paper separation rules

- C01 labels are observable appearance groups only, not maturity, quality or harvest readiness.
- C02 localization is not C02-R reachability.
- C02-R reachability is not C02-S system safety or PSP-C03 dynamic-hazard assurance.
- C02-S and PSP-C03 must use separate primary questions, scenario GT, test splits, outcomes and manuscript claims. Shared software infrastructure may be documented, but shared data/results must be explicitly labelled and cannot be counted twice as independent validation.
- Simulator truth, future hazard state and fault injection labels are evaluator-only unless modelled as available causal observations.
- Software tests are not physical safety certification. Synthetic tests are not field validation.

## 5. Gate summary (evidence-based)

| Gate | C01 | C02/C02-R | C02-S | PSP-C03 |
|---|---|---|---|---|
| G1 Novelty | HOLD | HOLD | HOLD / not evaluated | HOLD / not evaluated |
| G2 Literature/DOI | Partial; systematic review pending | Partial; systematic review pending | Not complete | Prior-art collision identified; full review pending |
| G3 Method validity | Partial synthetic protocol | Partial synthetic geometry | Not verified | Not verified |
| G4 Dataset/GT | Synthetic GT integrity reported PASS; renderer/construct validity bounded | Synthetic structured geometry only; image/depth perception GT incomplete | Not verified | Not verified |
| G5 Reproducibility | Existing evidence record; source rerun needed | Existing five-seed evidence; source rerun needed | Not verified | Not verified |
| G6 Statistics | Partial; not full gate | Partial; group uncertainty remains | Not verified | Not verified |
| G7 Figures/numbers | Working manuscript figures; final audit pending | Working figures; final audit pending | Not verified | Not verified |
| G8 Independent review | Not complete | Not complete | Not complete | Not complete |
| G9 Journal compliance | Not selected | Not selected | Not selected | RA-L candidate only; final PDF/page audit absent |
| G10 Package integrity | Incomplete | Incomplete | Not verified | Not verified |

## 6. Journal and submission boundary

No paper in this release is submission-ready. Do not infer Q1/Q2 readiness from a journal's quartile alone. Quartile must be checked for the exact subject category and database/year (SJR versus JCR must be named), and scope, article type, fees, page limits, references and required declarations must be verified against current official instructions. The prior prework lists candidate journals but does not freeze a final target.

For PSP-C03, RA-L must not be treated as an 8-page target by default: prepare a complete 6-page version if feasible, absolute maximum 8 pages, and do not relocate essential text or figures to supplementary material to evade the limit.

## 7. Release integrity and remaining execution blockers

This release is a continuation branch, not a merge or final journal submission. Original source files and branches are preserved. No files or manuscripts were deleted.

**Verified write in this release:** C02 abstract and two evidence-text corrections committed to this branch.  
**Not executed in this environment:** repository-wide experiment reruns, new C02-R/C02-S/PSP-C03 experiments, native PDF rendering/page-count verification, external image acquisition, physical validation, independent human peer review, journal submission.

**Execution blockers**
1. The connected GitHub interface can read/write repository text files but does not provide a verified local Python/robotics execution environment or binary artifact download/rendering in this task.
2. The current inspected C02 evidence is structured synthetic projection data, not yet a verified rendered image/depth perception pipeline; this is a synthetic-scope implementation gap, not a demand for real data.
3. No independent C02-R, C02-S or PSP-C03 experimental evidence package was found in the inspected prework baseline.
4. Physical orchard/robot validation and human expert review cannot be manufactured from software-only evidence; neither is a universal prerequisite under the Synthetic-First scope unless a paper makes claims that require them.
5. The referenced 2026-12-30 scope-amendment file path returned NOT_FOUND on `main`; the canonical registry's embedded scope statement was used instead.

**Release decision:** CONTINUATION / SCIENTIFIC HOLD. This release consolidates verified status and makes one evidence-based correction; it is not a four-paper final submission release.
