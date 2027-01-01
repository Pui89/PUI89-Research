# PUI89 Q1 — 12-Topic A–F Gate Matrix
**Audit date:** 2027-01-02  
**Working branch:** `gpt/h02-n01-full-execution-20270102`  
**Baseline source:** Run 53157554240 / artifact 18408502665 (five seeds, 1,200 records per topic per seed)  
**Integrity audit:** `PUI89_12_TOPIC_ARTIFACT_INTEGRITY_AUDIT_20270102.md`

## Gate definitions

- **A — Design:** canonical question, estimands, practical significance threshold, frozen protocol and analysis plan approved.
- **B — Implementation:** canonical-scope generator, sensor/physics forward model, target construction, baselines and evaluation implemented and contract-tested.
- **C — Verified experiments:** canonical-scope experiments executed with immutable raw outputs, manifests, statistical analysis, ablations, robustness and negative controls.
- **D — Complete manuscript:** all required paper sections are results-bearing, evidence-aligned, critically referenced, and contain no unresolved placeholders or unverified bibliography claims.
- **E — Scientific and reproducibility audit:** independent audit of methods, novelty, references, statistics, claims, rights and reproduction passed.
- **F — G6 Professor Review Ready:** complete release bundle assembled and all preceding gates passed.

**Status vocabulary:**  
- `PARTIAL`: substantive work exists, but the gate is not complete.  
- `HOLD`: a specific canonical-scope blocker prevents completion.  
- `NOT PASSED`: acceptance criteria have not been met.  
A successful workflow, complete file hash audit or five-seed baseline alone does not constitute G6.

## Per-topic gate assessment

| Topic | A Design | B Implementation | C Verified experiments | D Full manuscript | E Independent audit | F G6 | Current decisive blockers |
|---|---|---|---|---|---|---|---|
| C01 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | HOLD | NOT PASSED | Four-group external-appearance taxonomy is not expert/field validated; real-image external test absent; closest coconut vision literature and novelty claim unresolved. Synthetic image benchmark and OOD results exist. |
| C02 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | HOLD | NOT PASSED | Known-correspondence pinhole triangulation only; no image detector/real orchard imagery/physical calibration. Group-max conformal comparison remains limited by 19–20 calibration groups and one seed below 95% group coverage. G1 novelty HOLD due direct 2025–2026 overlap. |
| H01 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | HOLD | NOT PASSED | Five-seed synthetic occupancy baseline exists; no real-home measurements or external occupancy ground truth; privacy threat model/consent and sensor transfer functions remain incomplete; bibliography not fully verified. |
| H02 | PARTIAL | HOLD | HOLD | PARTIAL | HOLD | NOT PASSED | All five-seed records set `cross_sensor_conflict=false`; the baseline does not predict UNKNOWN; no same-hazard contradictory-modality cases or three-state risk–coverage/false-safe evaluation. Only 39.9% mean KNOWN test coverage. G1 novelty HOLD. |
| M01 | PARTIAL | HOLD | HOLD | PARTIAL | HOLD | NOT PASSED | Current generator is a scalar synthetic depth/flow abstraction, not a rider-view image/depth system; no refraction, reflection, turbidity, waves, calibrated camera or real flood reference. Synthetic thresholds are not safety limits. |
| M02 | PARTIAL | HOLD | HOLD | PARTIAL | HOLD | NOT PASSED | Simplified yaw equation and feature-space fault injection; no validated two-wheel dynamics, tyre/contact/rider-load model or physical stability evidence. Conditional classification is modest and variable. |
| N01 | PARTIAL | HOLD | HOLD | PARTIAL | HOLD | NOT PASSED | Current five-seed baseline is static event-conditioned feature classification. The canonical time-aligned temporal reconstruction, sequence episodes, multiple event boundaries, clock drift/jitter and event-boundary evaluation remain unimplemented/unexecuted. |
| N02 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | HOLD | NOT PASSED | Single-node synthetic RC baseline exists, but spatial thermal physics, physical fan model, hardware validation and the full energy-aware fan/load control evaluation remain incomplete; novelty HOLD. |
| S01 | PARTIAL | HOLD | HOLD | PARTIAL | HOLD | NOT PASSED | Current model approximates a threshold-defined traversability rule; robot geometry/gait/contact/terrain deformation and physical Sentinel trials are absent. Low macro-F1 relative to accuracy indicates class imbalance/uneven performance. |
| S02 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | HOLD | NOT PASSED | Synthetic source-separation simulator and results exist, but physical dynamic validation and full claim-level novelty review are absent. Classifier accuracy is below the majority-class baseline in all five seeds. |
| V01 | PARTIAL | HOLD | HOLD | PARTIAL | HOLD | NOT PASSED | Scenario-level states, not continuous driving trajectories or time-synchronized camera/radar/wheel streams; TTC regression is unstable across seeds; no road/water physical validation. |
| V02 | PARTIAL | PARTIAL | PARTIAL | PARTIAL | HOLD | NOT PASSED | Existing simple synthetic fusion baseline has only 27.5% mean KNOWN test coverage; UNKNOWN is an eligibility rule, not a fully audited selective predictor. Full false-safe/risk–coverage analysis, real asynchronous fault behavior and physical validation remain open. |

## Portfolio-wide evidence verified in this audit

- 60 of 60 JSONL files passed SHA-256 comparison against the run manifest.
- 72,000 of 72,000 synthetic records parsed and matched expected counts.
- Record IDs were unique; no scenario group crossed train/validation/test partitions.
- Ground-truth policy/provenance checks in the independent artifact audit found no structural issue.
- The existing baseline reports record five-seed negative-control gate PASS for all 12 topics. This is not a substitute for topic-specific scientific negative controls beyond those recorded in the reports.
- All 12 manuscript Results sections now include the existing five-seed evidence; seven manuscripts were updated in this branch to replace proposal-only abstract/results text with evidence-aligned baseline results.
- No new GitHub Actions run was started for this audit. Local artifact-audit tests passed 4/4.
- No physical validation, field dataset test, systematic novelty clearance, independent academic audit or G6 package is asserted.

## Immediate execution priorities

1. **H02:** implement same-hazard conflicting sensor observations, independent three-state prediction (SUPPORTED_HAZARD / SUPPORTED_NO_HAZARD / INSUFFICIENT_EVIDENCE), per-sensor and deterministic-rule baselines, false-safe cost, selective risk–coverage, calibration, and correlated fault/OOD tests.
2. **N01:** replace record-level one-vector event labels with timestamped multi-channel episodes and event boundaries; add offset/drift/jitter, contact/IMU dropout and controlled impact/contact simulator outputs; compare temporal baselines under held-out payload/orientation/surface groups.
3. **V02:** investigate low KNOWN coverage and report risk–coverage/false-safe across all records, not only conditional accuracy.
4. **C02/C01/S02:** retain results and negative findings while closing novelty, external-validity and fair-baseline gaps.
5. Continue the remaining topics independently; do not wait for H02/N01.

## Release decision

The Professor Review Queue remains empty. No topic has passed F/G6. The current branch is a research-development branch, not a G6 release branch. No journal submission or publication fee has been authorized.
