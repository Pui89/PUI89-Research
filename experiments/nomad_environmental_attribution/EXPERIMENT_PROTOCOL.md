# Candidate Experiment Protocol — Motion/Environment/Fault Attribution

**Protocol version:** 0.3.0  
**Status:** PROPOSED; not executed; synthetic-only  
**G1:** HOLD / HIGH COLLISION RISK  
**Canonical topic status:** not a canonical AI NOMAD topic; do not call this N02.

## 1. Falsifiable question

Under a declared synthetic sensor-response model, can observable motion and redundant sensor-channel evidence distinguish environmental change, motion-correlated measurement artifact, sensor fault and insufficient evidence better than non-motion-aware and non-fault-aware baselines, without increasing missed supported environmental events?

This question is deliberately limited to a synthetic benchmark. It does not claim real-world hazard detection.

## 2. Hypotheses

- H1: A motion-conditioned baseline reduces false environmental-event attribution on motion-artifact episodes compared with a raw threshold baseline.
- H2: A disagreement/fault-aware abstention rule reduces confident misattribution on injected sensor-fault episodes compared with a fusion-only baseline.
- H3: Under the same maximum sample budget, observable-only adaptive sampling retains event recall and detection delay relative to fixed-rate sampling. The synthetic schedule is implemented, but no execution results exist and no tolerance has yet been pre-registered.
- H0: The proposed method does not improve the corresponding primary outcome over the simpler baseline.

## 3. Controlled factors

| Factor | Initial levels | Ground-truth source |
|---|---|---|
| External environment event | absent / present; low, medium, high synthetic magnitude | simulator scenario state |
| Luggage motion | stationary / low / medium / high; controlled trajectory | generated trajectory state |
| Motion coupling | none / weak / moderate / strong | declared toy sensor-response equation |
| Sensor condition | nominal / bias / drift / dropout / stuck / delay | injected fault schedule |
| Sensor channels | paired channel A/B with documented response asymmetry | simulator configuration |
| Evidence completeness | complete / missing / contradictory | generated sensor availability and latent scenario |
| Randomness | fixed seed per episode | generator seed |

Do not interpret these toy levels as calibrated physical units.

## 4. Required baselines

1. **B0 — raw threshold:** classify anomaly from channel A only.
2. **B1 — paired-channel rule:** use channel disagreement and channel magnitude, no motion.
3. **B2 — motion-conditioned rule:** use motion and paired-channel evidence.
4. **B3 — fault-aware abstention:** add missing/contradictory evidence and UNKNOWN.
5. **B4 — adaptive sensing:** implemented as a temporal toy simulation; compare fixed-rate and observable-only adaptive sampling under the same maximum sample cap. This is a sample-count proxy, not measured energy.

The prototype now contains four hand-authored transparent rules (B0–B3). They are comparison baselines, not trained models.

## 5. Ground-truth integrity

- Generate labels from the latent simulator scenario and deterministic event schedule.
- Never expose ground-truth columns to prediction functions.
- Never use model predictions to generate or repair labels.
- Use UNKNOWN when the simulator marks the evidence unobservable or contradictory.
- Preserve the simulator version, seed, episode ID, sensor configuration, units, timestamp and label-rule version.
- Keep synthetic labels separate from any future physical measurements.

## 6. Split strategy

Split by complete `scenario_id` episode, never random rows or adjacent windows. The implemented utility assigns each episode deterministically to 70/15/15 train/validation/test buckets using SHA-256 and a fixed seed. The manifest records the source dataset SHA-256; comparison fails if the dataset bytes differ or a row references an episode absent from the manifest. This is a reproducibility scaffold only: it does not yet hold out independently parameterized trajectories, response coefficients or fault schedules.

## 7. Primary metrics

- Attribution macro-F1 and per-class precision/recall.
- False environmental attribution on motion-artifact episodes.
- Missed supported environmental-event rate.
- Sensor-fault recall and false sensor-fault rate.
- UNKNOWN coverage and selective risk.
- Calibration (Brier score/ECE) only after a probabilistic model exists.
- Detection delay only for generated temporal sequences with explicit onset times.
- Energy per decision only after measured hardware current/voltage traces or a validated power model exist.

Report all metrics by condition and include confidence intervals over independent episodes. Do not report accuracy alone.

## 8. Pre-registered stop criteria

Stop or redesign if:
- A baseline cannot distinguish classes because the synthetic observables do not make them identifiable.
- Improvement depends on leaking latent fields or random frame-level splits.
- Motion compensation reduces false alarms only by increasing missed supported events beyond the predeclared bound.
- UNKNOWN handling hides difficult examples without reporting coverage.
- The result does not beat simple rules on held-out episodes.
- The closest-work review shows no defensible distinction from gas classification in motion or existing baggage sensor patents.

## 9. Implementation status

| Component | State |
|---|---|
| Deterministic toy generator | IMPLEMENTED (code committed; execution not yet verified) |
| Transparent rule baseline | IMPLEMENTED (code committed; execution not yet verified) |
| JSONL output and metrics | IMPLEMENTED (code committed; execution not yet verified) |
| Unit tests | IMPLEMENTED (code committed; not run) |
| Episode-level split utility | IMPLEMENTED (deterministic scenario_id manifest; runtime not yet verified) |
| B0/B1/B2 separate baselines | IMPLEMENTED (transparent hand-authored rules; runtime not yet verified) |\n| Episode-cluster bootstrap confidence intervals | IMPLEMENTED (500 deterministic resamples; runtime not yet verified) |
| B4 adaptive sampling simulation | IMPLEMENTED (temporal toy simulator; runtime not yet verified) |\n| Temporal episode split manifest | IMPLEMENTED (SHA-256-bound 70/15/15; runtime not yet verified) |\n| Temporal held-out split reporting | IMPLEMENTED (train/validation/test summaries; runtime not yet verified) |\n| Measured electrical energy / hardware power profile | NOT IMPLEMENTED |
| Physical sensor model calibration | NOT IMPLEMENTED |
| Real-world data collection | NOT APPROVED / NOT IMPLEMENTED |
| Training | NOT IMPLEMENTED |
| Independent validation | NOT IMPLEMENTED |

## 10. Next maximum-speed tasks

1. Run unit tests locally without enabling GitHub Actions.
2. Execute the implemented split and comparison tools; inspect held-out per-class errors and verify the frozen dataset hash.
3. Add temporal sequences with explicit event onset/offset and episode-level temporal integrity checks.
4. Execute the temporal B4 simulation; compare event recall, false alarms, delay and actual sample count under the fixed maximum sample cap.
5. Revisit held-out scenario design so motion trajectories, response coefficients and fault schedules are independently varied.
6. Reassess G1 against the closest gas-in-motion publication and baggage patent claims before expanding the scientific claim.


## 11. Added comparison implementation (code state only)

- Added `src/baselines.py` with B0 raw threshold, B1 paired-channel, B2 motion-conditioned, and B3 fault-aware rules.
- Added `src/split.py` with deterministic SHA-256 episode assignment (70/15/15 buckets), a frozen JSON manifest containing the dataset SHA-256, and a fail-closed check that all three partitions exist.
- Added `src/compare.py` to verify the dataset SHA-256 and evaluate every baseline on train, validation and test partitions using macro recall, false environmental attribution on motion-artifact episodes, missed supported environmental-event rate, confusion matrices, and deterministic 95% percentile confidence intervals from episode-cluster bootstrap (complete episodes resampled as clusters).
- Extended unit tests for deterministic split generation, registered baselines, frozen-manifest comparison, and rejection of an unlisted episode, and rejection of modified dataset bytes.
- Important: all four baselines are manually authored rules; no training or tuning procedure is implemented. The split utility is a reproducibility/leakage-control scaffold, not evidence of model generalization.
- Runtime execution, test results, independent review, physical calibration and novelty clearance remain NOT YET VERIFIED.


## 12. Temporal and B4 implementation (code state only)

- Added `src/temporal.py`: deterministic episode generator with event onset/offset, motion bursts, paired observable channels, missing readings and injected sensor-fault episodes. Labels and event timing are audit-only.\n- Added `src/temporal_split.py`: frozen episode-level 70/15/15 split manifest bound to the source temporal dataset SHA-256.\n- Extended `src/adaptive_sampling.py` to report fixed/adaptive metrics separately on train, validation and test when given the frozen manifest; it rejects modified data bytes and unlisted episodes.
- Added `src/adaptive_sampling.py`: fixed-rate comparator and online adaptive sampler. The adaptive policy selects the next interval using only the current sampled motion and channel values; it does not read latent labels, onset/offset, or future rows.
- Added event-window scoring, false-positive episode rate, pre-event false-alarm rate, mean detection delay and sample-count fraction.
- Added tests for deterministic temporal generation, complete time steps, invalid short sequences, sample-budget caps and required metrics.
- The initial B4 diagnostic result in the verification report predates the new temporal split integration and is aggregate-only. The new split-aware reporting code is committed but has not been run. The adaptive sampler may use fewer than the cap; therefore compare both actual sample fraction and performance, not just the nominal budget.
- The sample count is only a compute/energy proxy. No watts, joules, battery life, thermal behavior, sensor response or physical product performance are established.
