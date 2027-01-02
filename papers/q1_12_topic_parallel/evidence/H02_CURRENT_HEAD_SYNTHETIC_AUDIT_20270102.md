# H02 Historical Five-Seed Synthetic Execution and Scientific Audit

> **SUPERSEDED for current H02 status by [H02 Ten-Seed Priority Execution Evidence](H02_TEN_SEED_PRIORITY_EVIDENCE_20270102.md).** This file remains as a historical audit of the earlier generator/evidence revision; do not use its five-seed metrics or v0.8.0 findings as current v1.0.1 evidence.

**Audit date:** 2027-01-02  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `gpt/q1-first-H02-N01-full-execution-20270102`  
**Original generator-evidence commit:** `45a17b321aba82561a42d959e64078ad8bc5225c`  
**Latest validated PR HEAD:** `9c6069b58c32d987ea7924a366ec34988f8006d5` (H02 generator unchanged since the original evidence commit)  
**Original data run:** [Run 53190437627](https://github.com/Pui89/PUI89-Research/actions/runs/53190437627)  
**Latest full validation:** [Run 53196269010](https://github.com/Pui89/PUI89-Research/actions/runs/53196269010)  
**PR:** [#451 — H02: conflict-aware multimodal sensor fault simulation](https://github.com/Pui89/PUI89-Research/pull/451)  
**Original evidence artifact:** ID `18421632056`; ZIP SHA-256 `372a2bbd1e3827e6dfa755d3e5624465f436cac62dc06ffbe528eddd344fe55c`  
**Latest validation artifact:** ID `18422859589`; ZIP SHA-256 `33e894c29a774d0eafe1aa8244f40a61fed9c49b743d24f23efd9bdf05e078fe`

## 1. Verified execution facts

- Workflow ran on the audited HEAD above and completed with `conclusion=success`.
- All 16 workflow steps completed successfully, including canonical configuration structure checks, compileall, pytest, dossier structure checks, governance tests, workstream screening tests, statistical utility tests, scenario split tests, five-seed orchestration and artifact upload.
- Original source test suite: **18 passed**. Latest validation on PR HEAD 9c6069 ran **21 tests passed** (including the new H02 latent-outcome audit tests).
- The five-seed runner completed seeds `8901, 18901, 28901, 38901, 48901`.
- Each seed generated 1,200 synthetic records per topic × 12 topics = 14,400 records. Portfolio total: 72,000 synthetic records, including 6,000 H02 records.
- Each seed's H02 structural and semantic audit reports PASS. This is a record-integrity/contract result, not scientific validity or physical validation.
- Both artifact archive digests were independently recomputed locally and match their GitHub Actions artifact digests. The latest artifact was extracted and its five H02 per-seed baseline metrics matched the original dataset exactly.

## 2. H02 per-seed baseline results

| Seed | Known test records | Test-label coverage | Nearest-centroid accuracy | Macro-F1 | Test groups | Majority accuracy | Gaussian NB accuracy |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 18901 | 76 | 26.95% | 100.00% | 100.00% | 24 | 72.37% | 97.37% |
| 28901 | 67 | 22.04% | 100.00% | 100.00% | 28 | 65.67% | 100.00% |
| 38901 | 85 | 26.90% | 100.00% | 100.00% | 28 | 72.94% | 100.00% |
| 48901 | 76 | 26.57% | 100.00% | 100.00% | 31 | 57.89% | 100.00% |
| 8901 | 89 | 28.53% | 100.00% | 100.00% | 33 | 66.29% | 98.88% |

Across the five seeds, mean test-label coverage was **26.20%** (sample SD 2.44 percentage points). Nearest-centroid accuracy and macro-F1 were 100% in every seed. Mean Gaussian NB accuracy was 99.25%; mean majority-class accuracy was 67.03%. Mean accuracy under Gaussian feature noise sigma 1.0 was 93.18%; mean accuracy under a global +1 training-SD feature shift was 70.94%. Label-permutation negative-control status was PASS in all five seed reports.

H02 dataset SHA-256 by seed:

| Seed | H02 JSONL SHA-256 |
|---:|---|
| 18901 | `3154f3e1576762006e64e42f52f06ab2610b9ba996f09c6ffcdae0c0292c09de` |
| 28901 | `2193fa4bab7d132096a3bf431ef2ca3feed9d4507f93a000f43617408f9c4364` |
| 38901 | `487e7918ed4a79240bfa22a29233293573c50adfcc257f7398b5b92dadf7d1dc` |
| 48901 | `a3f35468b25ad7c8b25769bae1d350182cf57e20480a5fb00220108aca71385c` |
| 8901 | `1ab5d3b1d69caf8c8f8c6cb25c00b645df6537d902df425d7a3867830d764d90` |

## 3. Scientific audit — material HOLD findings

### 3.1 The target is a deterministic function of directly observed input fields

The H02 semantic validator recomputes the usable sensor set from `inputs.sensor_fault` and `inputs.sensor_age_ms`, derives conflict from `inputs.observed_hazard_flags`, then derives KNOWN/UNKNOWN and the binary evidence label from those same observed flags. This is internally consistent, but it means the supervised prediction task is substantially a reconstruction of a deterministic rule already encoded in the inputs.

The five-seed 100% nearest-centroid score is therefore **not evidence of real-world hazard-detection capability**. The exact deterministic evidence rule is not yet included as a fair explicit baseline in the report. The 100% result must not be presented as a validated AI performance claim.

### 3.2 Injected sensor-fault truth is exposed as an input

In the current generator, `inputs.sensor_fault[name]` is set true whenever the injected fault mode is non-`none` (or quality is below threshold). The injected mode itself is retained in the GT evaluation reference. The fault flag supplied to the model is therefore an oracle-perfect fault indicator for injected modes, not an independently estimated sensor-health signal. The current semantic test explicitly asserts this perfect mapping.

This makes the fault-aware evidence decision easier than a deployed system in which sensor faults must be inferred from observable diagnostics. It also prevents the current experiment from establishing fault-detection performance.

### 3.3 Shared aggregate hazard observation is an idealized sensor model

The generator creates five hazard-family latent booleans, collapses them to one aggregate `hazard_present` value, and then makes all five channels estimate that same aggregate state using channel-specific sensitivity/specificity. This is a useful controlled abstraction for agreement/conflict logic, but it does not yet model realistic sensor coverage (e.g. a water-leak sensor observing water leakage rather than all hazard families). The paper must not describe this as validated physical sensor behavior.

### 3.4 The UNKNOWN policy is not an evaluated learned three-state predictor

UNKNOWN is assigned by the simulator/evidence rule whenever fewer than three fresh non-faulty channels remain or usable reports conflict. The classical classifier is fitted only on KNOWN records. No end-to-end three-state predictor or risk–coverage/selective-risk evaluation is established by the current 100% classification score.

### 3.5 Configuration and manuscript are not aligned to the current experiment

- `config/q1_experiments/H02.yaml` still marks primary endpoint, practical significance threshold, generator revision, GT method revision, split fractions, model family, calibration policy, sample-size rationale and multiple-comparison policy as TBD; it also identifies itself as specification-only.
- `papers/q1_12_topic_parallel/H02.md` is a WORKING DRAFT and its abstract still reports the older 81.91% / 79.50% baseline and the earlier no-conflict generator behavior. Those figures do not describe the audited HEAD experiment and must not be reused as current results.
- The existing five-seed evidence note dated 2027-01-01 cites an earlier workflow/commit. This audit supersedes it for current-HEAD execution provenance but does not erase the historical record.

## 4. Independent latent-outcome audit of all 6,000 H02 records

A separate reproducible audit was added at `research_tools/audit_h02_evidence_outcomes.py`, with tests in `tests/test_h02_evidence_outcomes.py` and machine-readable results in [H02_LATENT_OUTCOME_AUDIT_20270102.json](H02_LATENT_OUTCOME_AUDIT_20270102.json). The audit verifies each seed's manifest SHA-256 before reading its records.

Across all five seeds:

- 6,000 H02 synthetic records; 1,508 KNOWN (25.13%) and 4,492 UNKNOWN (74.87%).
- 545 cross-sensor conflicts were generated and abstained as UNKNOWN.
- Among KNOWN records, comparison with simulator-only latent hazard truth yielded TP=541, FP=0, FN=0, TN=967 (conditional sensitivity and specificity both 100%).
- **30,000/30,000 input sensor-fault flags exactly matched injected fault truth (100%).**

The last result confirms the principal scientific limitation: the evidence policy receives an oracle-perfect fault indicator. The zero false-safe/false-alarm counts apply only to the KNOWN subset of this synthetic generator and must not be generalized to real homes, physical sensors, or unseen fault diagnostics. The 74.87% abstention rate is material and must be reported, not hidden.


The cross-paper experimental protocol specifies at least **10 independent seeds** for initial synthetic studies. The audited workflow used five seeds; therefore it meets the workflow's local five-seed minimum but does **not** meet the broader protocol's 10-seed requirement. A 10-seed confirmatory run must follow, not precede, correction and protocol freeze of the H02 fault-diagnostic and sensor-coverage model.

## 5. Gate disposition

| Gate | Status | Evidence / reason |
|---|---|---|
| A. Research design | HOLD | H02 configuration still has unresolved TBD protocol fields; physical sensor coverage assumptions need redesign/justification. |
| B. Implementation | HOLD | Synthetic generator and semantic contract execute, but injected-fault observability and sensor-coverage model are not yet scientifically adequate for the canonical claim. |
| C. Experiments | HOLD | Five-seed synthetic baselines were executed and archived; canonical three-state, fault-detection, fair rule-baseline, coverage-risk and independent scenario evaluations remain incomplete. |
| D. Full manuscript | HOLD | Existing manuscript is a working draft and reports superseded baseline figures/claims. |
| E. Scientific/reproducibility audit | HOLD | Artifact provenance and hashes verified; scientific validity, independent GT, external rights and physical validity are not established. |
| F. Journal submission readiness | BLOCKED | Novelty clearance, protocol freeze, independent/physical evidence as appropriate, full experiment scope, verified references and final manuscript audit remain open. |

**H02 overall: HOLD. Do not advance to N01 under the founder's strict dependency rule.**

## 6. Required correction before rerunning confirmatory H02 experiments

1. Replace oracle-perfect `sensor_fault` inputs with an explicitly defined observable sensor-health diagnostic estimate; keep injected fault truth only in the evaluation reference. Test both missed faults and false fault alarms.
2. Define physically defensible sensor coverage per hazard family. Do not let every sensor detect every hazard unless the sensor model explicitly justifies it.
3. Specify when disagreement is meaningful. Compare like-for-like estimates of the same hazard or explicitly model coverage/unknown modality states; do not label different hazard-family signals as contradictions.
4. Freeze a three-state evidence policy and predeclare false-safe cost, false-alarm cost, minimum evidence coverage, risk–coverage/selective-risk metrics, independent scenario groups, seeds and statistical comparisons.
5. Compare at minimum: per-sensor thresholds, naive OR/majority, exact deterministic evidence-rule baseline, and a learned baseline using only deployable observables. Keep all splits identical and prevent test-set tuning.
6. Add tests that fail if injected fault truth is directly exposed as an input, if the sensor coverage model is violated, or if the manuscript/configuration disagrees with the executed generator revision.
7. Update the manuscript only after the corrected protocol and new experiments are executed; retain the old evidence as historical/superseded rather than deleting it.

## 7. Repository governance

PR #451 is still a Draft PR with 204 commits and 67 changed files relative to `main`. Its scope is substantially broader than the H02 title. No merge was performed. A successful workflow does not justify merging this divergent branch.

**Evidence boundary:** This audit concerns generated synthetic records and software execution only. No real home sensor, physical hazard, physical robot, consumer product or certified alarm was tested.

## 7. Latest validation addendum — 2027-01-02

- Latest validated PR HEAD: `9c6069b58c32d987ea7924a366ec34988f8006d5`; the H02 generator and semantic implementation remain unchanged from original generator-evidence commit `45a17b321aba82561a42d959e64078ad8bc5225c`.
- Latest workflow [53196269010](https://github.com/Pui89/PUI89-Research/actions/runs/53196269010) completed **SUCCESS** with all 16 steps. The targeted pytest step reported **21 passed**. Full all-12 five-seed orchestration completed and uploaded artifact ID `18422859589`.
- Latest artifact SHA-256 was independently recomputed: `33e894c29a774d0eafe1aa8244f40a61fed9c49b743d24f23efd9bdf05e078fe`. Re-extracted H02 per-seed results exactly matched the original 6,000-record dataset.
- PR #451 remains OPEN / DRAFT / UNMERGED. At this validation snapshot it contains 225 commits and 71 changed files relative to `main`; no merge was performed.
- This latest CI success validates software, audit tests and reproducible synthetic execution. It does not change H02's scientific HOLD disposition.
