# AI NOMAD Candidate — Synthetic Environmental Attribution Benchmark

**Status:** executable research prototype / synthetic-only; not a product detector  
**Gate:** candidate only; G1 remains HOLD; not canonical N02  
**Dependencies:** Python 3.10+ standard library only

## Run

From the repository root:

```bash
python experiments/nomad_environmental_attribution/src/benchmark.py --samples 2000 --seed 89 --out /tmp/nomad_attribution.jsonl
python experiments/nomad_environmental_attribution/src/evaluate.py /tmp/nomad_attribution.jsonl
python -m unittest discover -s experiments/nomad_environmental_attribution/tests -v
```

## What is implemented

- Deterministic synthetic sequence generation with a fixed seed.
- Four controlled causes: environmental change, motion-correlated measurement artifact, sensor fault, and nominal state.
- Explicit UNKNOWN cases for missing/ambiguous evidence.
- Separate latent ground-truth fields and observable feature fields.
- A transparent threshold baseline and confusion/coverage metrics.
- Standard-library-only execution; no network, API, cloud, GPU, purchase or external dataset.

## Scientific limitations

This is a **toy benchmark harness**, not a validated physical sensor model. Its equations and thresholds are declared simulation assumptions. It does not establish real-world sensor response, hazard detection capability, safety, energy consumption, or novelty. In particular, a pair of sensor channels is used as a simplified observability assumption; actual sensor placement, airflow, response time, cross-sensitivity, calibration and motion coupling require sensor-specific characterization.

Do not interpret the labels as real chemical identity or safe/unsafe air. No hazardous gas or substance is required or permitted for these simulations.

## Label policy

Ground truth is emitted only from the simulator's latent scenario state and deterministic event schedule. The baseline receives only observable feature columns. It never receives `gt_class`, `scenario_id`, `fault_injected` or `environment_event`. No human annotation, manual label correction or pseudo-labels are used.

## Next evidence gates

1. Replace toy response equations only after selecting and documenting real sensor datasheets and lawful, commercial-use data rights.
2. Calibrate a motion-coupling model from safe, non-hazardous bench measurements.
3. Freeze train/validation/test splits by episode and generator seed.
4. Compare raw thresholds, motion-conditioned baseline, fault-aware baseline and adaptive sampling.
5. Measure actual current draw on available hardware before making energy claims.
6. Complete full-text patent-family and literature claim charts before any novelty conclusion.


## Episode split and baseline comparison (new prototype layer)

Generate data, freeze an episode-level split manifest, then compare four transparent rules:

```bash
python experiments/nomad_environmental_attribution/src/benchmark.py --samples 4000 --seed 89 --out /tmp/nomad_attribution.jsonl
python experiments/nomad_environmental_attribution/src/split.py /tmp/nomad_attribution.jsonl --seed 89 --out /tmp/nomad_split.json
python experiments/nomad_environmental_attribution/src/compare.py /tmp/nomad_attribution.jsonl /tmp/nomad_split.json
```

- B0: channel-A raw threshold.
- B1: paired-channel rule without motion.
- B2: motion-conditioned paired-channel rule.
- B3: fault-aware abstention (the existing evaluator rule).
- Split assignment is deterministic by `scenario_id` (70/15/15 hash buckets); the manifest records the input file SHA-256, and comparison rejects changed data bytes or episodes absent from the frozen manifest.
- Metrics include macro recall, false environmental attribution on motion-artifact cases, missed supported environmental-event rate, confusion matrices, and 95% percentile confidence intervals from episode-cluster bootstrap (resampling complete scenario episodes, not rows) per split.

These are hand-authored rules, not trained models. The split is for leakage-aware evaluation scaffolding; it does not imply model fitting or generalization evidence. Run unit tests separately.

## Temporal benchmark and B4 adaptive sampling simulation

Generate temporal episodes and compare fixed-rate sampling with a causal, observable-only adaptive schedule:

```bash
python experiments/nomad_environmental_attribution/src/temporal.py --episodes 200 --steps 120 --seed 89 --out /tmp/nomad_temporal.jsonl
python experiments/nomad_environmental_attribution/src/temporal_split.py /tmp/nomad_temporal.jsonl --seed 89 --out /tmp/nomad_temporal_split.json
python experiments/nomad_environmental_attribution/src/adaptive_sampling.py /tmp/nomad_temporal.jsonl --budget-fraction 0.35 --split-manifest /tmp/nomad_temporal_split.json
```

The adaptive schedule uses only the current sampled motion and channel evidence to choose the next sampling interval. It never reads event onset, event labels, fault labels, or future rows. The fixed-rate comparator uses evenly spaced samples under the same per-episode maximum sample cap. The temporal split utility freezes train/validation/test membership by complete episode and binds the manifest to the exact dataset SHA-256; the evaluator reports each split separately.

Reported metrics:
- Event-episode recall (detections inside the generated event window).
- False-positive episode rate on episodes without an event.
- Pre-event false-alarm rate.
- Mean detection delay among detected event episodes.
- Actual samples used and sample fraction.

This is a synthetic sampling/compute-budget proxy, **not measured electrical energy**. The temporal generator's response equations are toy assumptions and do not model validated sensor physics. Do not use the results to claim hazard detection, product safety, or real-world power savings.


## Verification report

See [VERIFICATION_REPORT_20261219.md](VERIFICATION_REPORT_20261219.md) for the local mirror smoke-test results and synthetic benchmark diagnostics. Important: the isolated mirror passed 15 tests, but direct execution of the exact branch checkout remains NOT YET VERIFIED because the environment could not resolve GitHub for a clone. B4 adaptive sampling did not match fixed-rate event recall in the initial diagnostic run; do not claim a performance or energy improvement.
