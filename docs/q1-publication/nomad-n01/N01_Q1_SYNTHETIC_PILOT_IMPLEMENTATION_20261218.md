# PUI89 AI NOMAD N01 — Q1 Synthetic Pilot Implementation

**Date:** 18 December 2026  
**Canonical topic:** N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Status:** IMPLEMENTED — reduced-order synthetic data generator and unit tests only.  
**Research gates:** G1 novelty = HOLD; G2–G8 = NOT ASSESSED. No training, benchmark, physical test, independent validation, Q1 readiness or novelty clearance is claimed.

## 1. Research target

Reconstruct operational luggage handling events from time-aligned inertial and contact telemetry, and estimate impact exposure. Impact exposure is not a physical-damage label. Damage inference remains out of scope until an independent physical damage ground-truth protocol exists.

## 2. Falsifiable pilot hypothesis

A temporal event-reconstruction method using synchronized IMU and contact telemetry will improve event macro-F1 and event-boundary timing over transparent threshold/rule baselines under sensor noise, missing samples and delayed/asynchronous streams, while preserving UNKNOWN/abstention rather than forcing unsupported labels.

This is a hypothesis to test, not a result or established novelty claim.

## 3. Implemented artifact

experiments/nomad_n01_v0/generate_synthetic.py

- Standard-library-only Python generator; no paid API, cloud/GPU, Kaggle, external dataset or human annotation.
- 40 Hz, 8-second episodes with scripted rolling, lifting, set-down, impact, vibration and stacking-contact events.
- Reduced-order source-state templates, payload mass, luggage orientation, sensor mounting yaw, IMU/contact noise, bias, timestamp offsets and sensor dropouts.
- Event labels are emitted from the scripted source event schedule, not from sensor readings or AI predictions.
- Impact impulse exposure is generated from declared payload mass and a source velocity-change parameter; it is not a damage estimate. The event-level impulse is repeated on rows belonging to the impact window for convenient event-level evaluation; do not sum the repeated label across rows.
- Writes CSV plus a JSON manifest containing seed, split counts and SHA-256 hashes.

**Important physical limitation:** this is a deterministic reduced-order signal generator, not a validated rigid-body or contact-dynamics simulator. Its generated data can test software plumbing and controlled algorithm behaviour only. It cannot establish real luggage physics, real sensor response, damage, airline handling performance or product safety.

## 4. Split and leakage controls

Episodes are assigned by configuration group:
- Train: payload 4/8 kg and orientation 0/90 degrees.
- Validation: payload 4/8 kg and orientation 180/270 degrees.
- Test: payload 12/16 kg, held-out payload masses.

All frames from an episode stay together. Do not randomly split adjacent frames. Freeze the test set and thresholds before final evaluation. Report per-split episode counts, class balance, unknown/missingness rates and every exclusion.

## 5. Minimum baseline-first experiment

1. Validate generator schema, deterministic replay, label independence and split disjointness.
2. Establish transparent baselines: event-window rules and IMU/contact threshold detector.
3. Add a classical model only after baseline outputs and leakage checks are frozen (e.g. Random Forest using episode-grouped features).
4. Evaluate temporal models only if CPU/runtime budgets permit; compare TCN/temporal CNN against the same episode-disjoint splits.
5. Ablate IMU-only vs IMU+contact, nominal vs delayed streams, and clean vs dropout/noisy streams.
6. Run counterfactual sweeps for payload, orientation, impact direction/magnitude and sensor placement.
7. Report event macro-F1, per-class precision/recall, onset/offset error, impact impulse MAE only where defined, calibration, UNKNOWN coverage, robustness by condition, runtime and memory.

No deep model should be trained before the generator, labels, split and baseline are independently checked.

## 6. Acceptance and falsification rules

- The proposed method must beat a transparent baseline on predeclared primary outcomes with uncertainty intervals; otherwise do not claim improvement.
- Report worst-condition performance, not only pooled accuracy.
- Missing or stale sensor data must remain explicitly invalid; no silent interpolation.
- UNKNOWN must not be converted into a negative class.
- If event definitions cannot be independently tied to source-state rules, or if results depend on leakage between configurations, stop and redesign.
- If full-text G1 review finds the same task/contribution, narrow or stop before expensive experiments.

## 7. Evidence ledger

| Artifact / activity | State | Evidence |
|---|---|---|
| Canonical N01 scope alignment | DOCUMENTED | Canonical registry and research protocol on source branch |
| Reduced-order generator | IMPLEMENTED | generate_synthetic.py on this branch |
| Unit tests | IMPLEMENTED; local run pending | test_generate_synthetic.py |
| Generated pilot dataset | NOT COMMITTED | Generate locally; retain CSV and manifest with hashes |
| Full-text closest-work review (G1) | HOLD | Not completed |
| GT physical validity | NOT VALIDATED | Reduced-order generator only |
| Baseline benchmark | NOT RUN | No model results |
| Training / ablation / robustness | NOT RUN | No experiment logs |
| Independent reproduction | NOT RUN | No independent reviewer or clean-room reproduction |
| Physical luggage testing | NOT RUN | No physical measurements or damage GT |
| Q1 submission readiness | NOT CLEARED | No novelty clearance or validated results |

## 8. Reproduction commands

From repository root:

```bash
python -m unittest discover -s experiments/nomad_n01_v0 -p 'test_*.py' -v
python experiments/nomad_n01_v0/generate_synthetic.py --episodes 64 --seed 8901 --output /tmp/n01_synthetic_pilot.csv
```

The CSV and adjacent .manifest.json are generated locally and intentionally not committed as dataset evidence. Record the exact command, Python version, generator SHA-256, dataset SHA-256 and output manifest for every run.

## 9. Next gate

The next decisive action is a full-text closest-work review for luggage handling-event recognition, inertial event segmentation, baggage impact/handling monitoring, wearable/IMU time-series event detection and contact/impact impulse estimation. G1 remains HOLD until a cited comparison matrix establishes a defensible gap. In parallel, independently inspect the reduced-order generator assumptions before treating any synthetic result as physics evidence.

## 10. Research integrity and resource constraints

No human annotation, manual label correction or pseudo-labels. No paid API, paid cloud/GPU, paid dataset, purchase, Kaggle or unapproved GitHub Actions. Keep raw generated outputs, failed runs, configuration files, software versions and hashes. AI agents may draft code and critique methods; they cannot supply experimental results or replace independent verification.

## 11. Generator review correction

A source review found that event-offset flags were not assigned to the final active sample because the original comparison checked the exclusive event end against the preceding sample. The generator now marks the last active sample by comparing its next sample time to the event end. A regression test requires exactly one onset and one offset marker per scripted event. This is a code-level correction; the test suite still requires execution in a permitted local environment.

## 12. Transparent rule-baseline implementation

The file experiments/nomad_n01_v0/baseline_rules.py adds a deterministic, per-sample threshold baseline. It reads sensor fields only; it does not read event_gt, timestamps or event schedule to produce predictions. The ordered rules distinguish impact, stacking contact, set-down, lifting, vibration, rolling and idle, and emit UNKNOWN when both sensor modalities are invalid.

Run after generating a CSV:

```bash
python experiments/nomad_n01_v0/generate_synthetic.py --episodes 64 --seed 8901 --output /tmp/n01_synthetic_pilot.csv
python experiments/nomad_n01_v0/baseline_rules.py --input /tmp/n01_synthetic_pilot.csv --split train --output /tmp/n01_train_baseline.json
python experiments/nomad_n01_v0/baseline_rules.py --input /tmp/n01_synthetic_pilot.csv --split validation --output /tmp/n01_validation_baseline.json
python experiments/nomad_n01_v0/baseline_rules.py --input /tmp/n01_synthetic_pilot.csv --split test --output /tmp/n01_test_baseline.json
```

The baseline reports per-class precision/recall/F1, macro-F1, accuracy, UNKNOWN prediction count and a confusion matrix. Thresholds are provisional: tune only on train/validation, freeze before test evaluation, and do not claim the current threshold outputs as benchmark results until commands are actually run and logs retained. This is per-sample classification, not temporal event-boundary reconstruction.

### Additional tests

The file test_baseline_rules.py checks abstention, rule precedence, wheel-based rolling, and independence from ground-truth fields. The complete local test command is:

```bash
python -m unittest discover -s experiments/nomad_n01_v0 -p 'test_*.py' -v
```


## 13. Current implementation boundary

Code has been committed to the research branch only. No GitHub Actions workflow was created or run. The connected GitHub interface did not provide a permitted local execution session, so tests are recorded as implemented but NOT YET VERIFIED. Do not treat the baseline metrics as results until the reproduction commands have been executed and raw outputs plus manifests retained.

## 14. Episode-level event-segment evaluation

The file experiments/nomad_n01_v0/event_metrics.py converts the per-sample rule predictions into contiguous event segments within each episode. It performs one-to-one greedy maximum-IoU matching only within the same episode and event class, then reports event precision/recall/F1 and onset/offset MAE for matched events. IDLE and UNKNOWN are not scored as event classes; an unobserved true event therefore contributes a false negative. The default minimum segment IoU is 0.10 and is an explicit scoring convention that must be predeclared and sensitivity-checked.

Run the event-level evaluation:

```bash
python experiments/nomad_n01_v0/event_metrics.py --input /tmp/n01_synthetic_pilot.csv --split train --output /tmp/n01_train_event_metrics.json
python experiments/nomad_n01_v0/event_metrics.py --input /tmp/n01_synthetic_pilot.csv --split validation --output /tmp/n01_validation_event_metrics.json
python experiments/nomad_n01_v0/event_metrics.py --input /tmp/n01_synthetic_pilot.csv --split test --output /tmp/n01_test_event_metrics.json
```

This evaluates temporal segmentation produced by the simple rule baseline; it does not yet implement a learned temporal model. Event matching, threshold selection and split-specific reporting must be reviewed before publication use.
