# Five-Seed Synthetic Portfolio and Exploratory Baseline Results — 30 December 2026

> **Version boundary:** The 72,000-record artifact and 60 GPT-side baseline fits documented below were produced from the earlier generator revision, before the C01/S01 oracle-separation and V02 coverage changes on the current PR #446 branch. Treat the metrics as historical results for that earlier source snapshot only. They are not baseline results for generator v0.6.0 or the current PR #446 branch. The updated generator and runner require a new CI run before current-source metrics can be reported.


## Evidence provenance

- GitHub Actions workflow run: [52580785009](https://github.com/Pui89/PUI89-Research/actions/runs/52580785009) — **SUCCESS**.
- Run name: PUI89 Q1 12-Topic Synthetic Portfolio Pipeline.
- Uploaded evidence artifact ID: `18169008137`.
- Artifact SHA-256 digest: `f88c357cc7f1f4679c2dfe7a3d931a16868eef741333017f574e03bed3d623af`.
- Artifact size: 34,146,292 bytes.
- Seeds: 8901, 18901, 28901, 38901, 48901.
- Records: 1,200 per topic per seed × 12 topics × 5 seeds = **72,000 synthetic records**.
- Each seed contains 14,400 records and its structural/semantic/hash/group-split audit reported PASS.
- Governance, 12-dossier structure, 12-topic experiment-config preflights, 72-workstream planning, and 72-workstream evidence-readiness screening completed.

Portfolio status emitted by the pipeline: `FIVE_SEED_SYNTHETIC_EVIDENCE_GENERATED_DOSSIER_STRUCTURE_PASS_NOT_Q1_READY`.

## Exploratory CPU baseline execution performed by GPT

The CI workflow intentionally did not authorize model fitting (`classical_baseline_authorized=false`). GPT therefore downloaded and hash-verified the five-seed CI artifact, then ran a local CPU-only implementation of the repository's standardized nearest-centroid baseline procedure over the 5 × 12 topic datasets. This is a separate exploratory analysis, not a CI-produced model artifact. The S02 target mapping was corrected to the actual canonical GT field `robot_fault_type`; the previous baseline code incorrectly looked for `robot_anomaly`, which does not exist in the S02 GT value.

- Model runs completed: **60** (12 topics × 5 seeds).
- Algorithm: standardized numeric features + one-hot categorical features + nearest-centroid classification.
- Training/test data: existing synthetic train/test splits in the verified artifact; sequence-group split isolation checked.
- UNKNOWN labels were excluded from supervised fitting/scoring and reported separately.
- No deep-learning training, neural weights, checkpoint, external API, paid service or GPU was used.
- These metrics measure agreement with procedural synthetic ground truth only.

## Five-seed test summary

Mean and population standard deviation across the five independent generator seeds.

| Topic | Mean accuracy | Accuracy SD | Mean macro-F1 | Mean known test records | Mean test-label coverage |
|---|---:|---:|---:|---:|---:|
| C01 | 0.8631 | 0.0269 | 0.6918 | 169.2 | 90.47% |
| C02 | 1.0000 | 0.0000 | 1.0000 | 166.2 | 87.79% |
| S01 | 0.8123 | 0.0188 | 0.6417 | 175.6 | 95.63% |
| S02 | 0.6730 | 0.0157 | 0.6680 | 111.2 | 65.95% |
| H01 | 1.0000 | 0.0000 | 1.0000 | 175.2 | 100.00% |
| H02 | 0.8719 | 0.0332 | 0.8347 | 75.0 | 41.29% |
| N01 | 0.8238 | 0.0508 | 0.8188 | 175.8 | 100.00% |
| N02 | 0.2634 | 0.0144 | 0.2483 | 161.0 | 88.72% |
| V01 | 0.8562 | 0.0249 | 0.7975 | 127.0 | 71.14% |
| V02 | 1.0000 | 0.0000 | 1.0000 | 3.8 | 2.23% |
| M01 | 0.8365 | 0.0448 | 0.6862 | 126.0 | 71.45% |
| M02 | 0.5548 | 0.0305 | 0.5395 | 134.0 | 74.37% |

## Interpretation and mandatory caveats

1. **C02 and V02 are not meaningful high-score results.** C02's known labels are positive-only localization-valid examples, so accuracy/F1=1.0 is not a valid two-class discrimination result. V02 averages only 3.8 known test records per seed and 2.23% test-label coverage; the score is statistically uninformative.
2. **V02 is now fail-closed in the all-topic runner.** Its mean known test-label coverage is only 2.23% (about 3.8 known test records per seed), so the runner blocks V02 supervised baseline fitting until the generator provides adequate, representative known-label coverage. This is a data-coverage gate, not a model-performance fix.
3. **H01's perfect score is synthetic-only.** Its simple synthetic motion/thermal channels are easily separable; no radio multipath, diverse room layout, privacy attack or physical sensor test has been demonstrated.
4. **S01 and H02 scores largely reflect the generator's deterministic rules.** The current S01 inputs expose terrain quantities used directly by the threshold label. H02's label is derived from exposed hazard flags and sensor-availability logic. These results are rule-reconstruction, not independent hazard/traversability evidence.
5. **M02 is weak (macro-F1 0.5395).** Its simplified yaw-residual rule and current observations are inadequate evidence for two-wheel dynamics or safety.
6. **N02 is weak (macro-F1 0.2483).** This is a useful negative result: the current simplified thermal pilot and features do not support reliable degradation-state classification.
7. **C01, S02, N01, V01 and M01 remain exploratory.** They need stronger simulators, more realistic sensor/scene variation, stronger baselines, ablations, calibration and independent holdout design.
9. The five-seed split is a repeatability check over generated scenarios, not a held-out physical device, orchard, room, terrain, road, rider, luggage design, or site. It does not establish sim-to-real transfer.
10. The 72-workstream screen found all 12 primary topic lanes blocked by missing independent rights, provenance, privacy, dataset-hash and GT-method evidence. The other 60 cells are adaptation/transfer review lanes, not executed experiments.

## Next required work

- Keep C01/S01 observation-vs-latent-GT fixes in review; do not merge without code review and a new run.
- Replace the S02 baseline target mapping with `robot_fault_type` (source fix included in this PR branch).
- Redesign V02 generation to produce adequate known test coverage without weakening the declared abstention policy.
- Add valid negative/positive C02 localization outcomes, and separate detection/observability metrics from localization validity.
- Remove direct rule-label shortcuts for S01/H02/M02 and independently validate their sensor observation models.
- Improve N02 thermal model identifiability and feature design before another baseline.
- Complete file-level rights, claim-level literature/patent review, independent GT and physical validation.

**Decision:** The five-seed synthetic generator/audit pipeline passed, and 60 exploratory classical baseline runs were computed by GPT. This is not deep-learning training, Q1 novelty clearance, scientific validation, physical validation, product safety evidence, or publication readiness. All 12 topics remain research candidates; G1 remains HOLD.


## 7. Fast Track source remediation after the reported baseline

The all-topic runner branch now incorporates the C01 and S01 observation/latent-GT separation proposed in PRs #445 and #444:

- C01: exact `appearance_score` and latent material parameters are retained only under `ground_truth.simulator_latent_truth_audit_only`; inputs contain noisy camera-feature observations.
- S01: exact terrain properties are retained only under `ground_truth.simulator_latent_truth_audit_only`; inputs contain noisy terrain estimates.
- Structural and semantic validators now reject those latent values appearing in model inputs; generator regression tests check the separation.
- C01/S01 are therefore eligible for exploratory CPU baselines in the runner branch. This does not validate rendered vision, terrain contact physics, or physical performance.

The source, test and guide files were read back after commit. These latest changes have not yet been run in CI; do not treat the regression tests as passed. V02's generator and coverage contract have been revised; new coverage and baseline results are pending CI. The runner requires at least 30 known test labels and two classes before fitting. C02 remains blocked for positive-only labels. N02 is now routed to the simulator's degradation_state class for exploratory CPU baselines; residual and energy values are not used as its classification label.


## 8. Additional Fast Track runner safeguards

The runner now supports N02 classification using only the simulator's `degradation_state` class as the target; the residual and fan-energy values remain diagnostics and are not used as class labels. V02's generator was adjusted to retain asynchronous timestamp/quality variation while increasing the expected fraction of records with at least three sufficiently fresh modalities. The generator contract test requires at least 30% known-label coverage on its fixed seed.

To prevent a superficially successful but statistically tiny test partition, the runner now requires at least 30 known test records and at least two test classes before fitting a baseline. This is a minimal execution guard, not a power analysis or a substitute for confidence intervals and grouped external holdouts.

These are source and test additions only. Their runtime status remains NOT YET CI-VERIFIED until the dedicated workflow executes on the current branch.
