# N01 — Ten-Seed Temporal Trajectory Baseline Evidence

**Date:** 2027-01-02  
**Disposition:** SYNTHETIC-ONLY DEVELOPMENT EVIDENCE — SCIENTIFIC HOLD; NOT Q1-READY.

## Scope of repair

The prior N01 paper used one event-conditioned feature vector per record and did not demonstrate a temporal episode. The repository already contained a correlated trajectory generator; this repair corrected its ground-truth semantics and added a reproducible sequence/frame baseline evaluator.

The `stationary` sequence class is now the no-handling-event reference state. Its frame labels are all `background`, and its onset/offset are null. Previously, a stationary interval was marked as an active event even though the motion-only sensor model emitted only background-level signals. The temporal validator now checks that stationary semantics and verifies that active event frame intervals agree with the declared onset/offset.

## Local execution protocol

- Ten deterministic seeds: 8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901, 98901.
- 600 trajectories per seed; 6,000 trajectories total.
- 120 frames per trajectory at 20 Hz; 720,000 frames total.
- One complete trajectory is the split group; frozen 70/15/15 train/validation/test partitions; 90 test trajectories per seed.
- 25 features extracted only from observable IMU/contact streams; event label, event onset/offset, payload metadata and ground-truth fields excluded.
- Nearest-centroid, Gaussian Naive Bayes and majority-class baselines.
- 20 cryptographic training-label permutations per seed.
- Fixed 0.25 synthetic frame-activity threshold; threshold not calibrated to physical hardware.
- Gaussian feature-noise and global-shift stress tests.
- Group bootstrap: 5,000 replicates per seed.

## Results

| Metric | Mean | SD across seeds | 95% seed-level t interval |
|---|---:|---:|---:|
| Nearest-centroid sequence accuracy | 97.67% | 1.77 pp | 96.40–98.93% |
| Nearest-centroid macro-F1 | 97.50% | 2.05 pp | 96.04–98.97% |
| Gaussian Naive Bayes accuracy | 100.00% | 0.00 pp | 100.00–100.00% |
| Majority accuracy | 15.89% | 3.55 pp | 13.35–18.43% |
| Frame precision | 100.00% | 0.00 pp | 100.00–100.00% |
| Frame recall | 77.73% | 1.72 pp | 76.50–78.96% |
| Frame F1 | 87.46% | 1.10 pp | 86.68–88.25% |
| Event-sequence detection recall | 100.00% | 0.00 pp | 100.00–100.00% |
| Onset MAE | 45.1 ms | 5.2 ms | 41.4–48.8 ms |
| Offset MAE | 65.5 ms | 4.3 ms | 62.4–68.5 ms |

### Negative control

Nine of ten seed-level gates passed. Seed 18901 is **HOLD**: permutation mean accuracy was 19.11%, just above the configured majority-reference-plus-10-percentage-point bound of 18.89%. The gate was not relaxed and the failed seed was retained. Overall N01 experiment status is **HOLD**.

### Stress tests

Nearest-centroid mean accuracy was 98.11% at Gaussian feature-noise sigma 0.25, 95.56% at sigma 0.5 and 89.67% at sigma 1.0. A global +1 training-standard-deviation feature shift reduced accuracy to 81.78%. These are synthetic feature-space perturbations only.

## Interpretation and remaining blockers

The perfect Gaussian Naive Bayes score and very high nearest-centroid score indicate overly separable event templates in the current generator. They are not evidence of real luggage-event performance. Frame precision is perfect only under the current synthetic threshold; recall is 77.73%, so active frames are missed. The 20 Hz time base constrains temporal resolution.

Still missing:
- independently implemented event simulator and cross-generator validation;
- payload mass and orientation physically coupled to sensor responses;
- asynchronous per-sensor clocks, packet dropout and sensor-fault cases in the correlated trajectories;
- leave-payload-band-out and leave-orientation-domain-out tests;
- matched IMU-only/contact-only/late-fusion and threshold baselines;
- physical luggage trials, calibrated IMU/contact/impact references and separate damage inspection;
- independent human review, claim-level novelty and patent review.

## Provenance

- Local JSON evidence report SHA-256: `8f636708a88c327ee56685ec4c9eacad455de1e9beb6421d65cd9d7f04f420ab` (57,404 bytes).
- Repository generator repair commit: `5d3d1c8f2ac550428ef02ce03fe2a24917653dd4`.
- Repository temporal tests commit: `605b364db3b9ff3bc67800bec5e7040b7a98c2c2`.
- Repository evaluator script commit: `7f7dd26b76cf0ce2b09a03ad28ae995536312511`.
- Repository evaluator tests commit: `e05595ab718cbbdc3bc78829fc497676699f0291`.
- Updated N01 manuscript commit: `2319921f8b4eb85aa20eaac1bd37a13c1e1e5f8d`.
- Full local test suite after N01/H02/N02 repairs: **154 passed**, 14 multiprocessing deprecation warnings, 3 subtests passed; `compileall` passed.
- The local execution used the matching deterministic algorithm; the committed compact repository CLI has not yet been run by GitHub CI. The updated N01 PDF/DOCX rebuild is pending.

**Final status:** N01 temporal synthetic baseline implemented and evaluated; negative-control gate HOLD; scientific validity and Q1 readiness NOT ESTABLISHED.
