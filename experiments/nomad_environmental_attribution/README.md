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
- Metrics include macro recall, false environmental attribution on motion-artifact cases, missed supported environmental-event rate, and confusion matrices per split.

These are hand-authored rules, not trained models. The split is for leakage-aware evaluation scaffolding; it does not imply model fitting or generalization evidence. Run unit tests separately.