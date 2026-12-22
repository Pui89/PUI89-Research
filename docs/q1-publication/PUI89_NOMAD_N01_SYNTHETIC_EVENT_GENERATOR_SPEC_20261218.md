# N01 Synthetic Handling-Event Generator — v1 Specification

**Date:** 18 December 2026  
**Status:** IMPLEMENTED SPECIFICATION / code implementation proposed in companion script; NOT YET EXECUTED OR TESTED  
**Canonical topic:** N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data

## Purpose and scope

Provide a zero-cost, standard-library-only, deterministic starter dataset generator for luggage handling-event reconstruction. This v1 is a **kinematic signal synthesizer**, not a validated rigid-body physics engine and not a physical luggage simulator. Its signals are analytically scripted approximations designed to test the data pipeline, label integrity, temporal segmentation and fault-handling software. They must not be described as realistic measured sensor data.

## Events and channels

Event classes: `IDLE`, `LIFT`, `TILT`, `PULL_OR_ROLL`, `SET_DOWN`, `IMPACT`, `UNKNOWN`.

Each episode produces a CSV time series with:
- `timestamp_s`
- `accel_x_mps2`, `accel_y_mps2`, `accel_z_mps2`
- `gyro_x_rps`, `gyro_y_rps`, `gyro_z_rps`
- `contact_flag`, `impact_impulse_proxy_ns`
- `event_label`, `episode_id`

An event CSV records scheduled onset/offset boundaries and event parameters. Labels are generated from the known scripted event schedule, never from an AI prediction, human annotation or pseudo-label.

## Determinism and data integrity

- Explicit integer seed controls all stochastic variation.
- CSV files use stable column order, UTF-8, newline normalization and fixed decimal formatting.
- Manifest records generator version, seed, sample rate, episode count, file paths, SHA-256, row counts and split assignments.
- Splits are assigned by whole episode, never by adjacent windows. No episode may occur in more than one split.
- Ambiguous transition regions may be labelled `UNKNOWN`; they are not forced into a neighbouring class.

## Fault injection

The initial generator supports configurable additive sensor noise and deterministic dropout windows. More realistic bias, drift, jitter, saturation, axis misalignment and correlated sensor faults are later extensions, not claimed in v1.

## Limitations and research controls

1. This generator does not solve the physics-constrained novelty contribution. It creates reproducible synthetic fixtures to enable implementation and pipeline testing.
2. `impact_impulse_proxy_ns` is a scripted proxy, not a calibrated physical impulse measurement.
3. No damage inference is supported.
4. No physical validation, external dataset rights clearance, model training, novelty PASS or Q1 readiness is implied.
5. Before scientific experiments, replace or supplement the kinematic synthesizer with a documented rigid-body/contact simulator, validate equations and units, and conduct collision audit against prior work.
6. Record generator version and configuration for every dataset. Do not mix this v1 output with physical ground truth.

## Execution

Run locally with Python 3.10+ and no third-party packages:

```bash
python scripts/nomad_n01/generate_synthetic_events.py --output-dir /tmp/nomad_n01_demo --episodes 30 --seed 8901
python -m unittest discover -s tests/nomad_n01 -v
```

The commands above are instructions only. Unless execution logs are separately retained, execution and tests remain NOT YET VERIFIED.
