# H02 Synthetic Evaluation Runbook

**Product:** AI HOME  
**Topic:** H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Status:** IMPLEMENTED — EXECUTION NOT YET VERIFIED

## Offline run

From the repository root, with Python 3.10+:

```bash
PYTHONPATH=src python scripts/run_h02_synthetic_evaluation.py --repeats 10 --seed 89 --out artifacts/h02
```

The command uses only the Python standard library and the PUI89 H02 simulator/evaluator. It writes:
- `synthetic_records.jsonl`: generated scenario records with simulator-state GT and record hashes.
- `evaluation_report.json`: aggregate tri-state metrics and explicit limitations.

## Included scenario classes

Nominal/no hazard, supported fire, failed smoke sensor, shared power failure, camera occlusion, and stale sensor cluster.

## Interpretation rules

- `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED`, and `UNKNOWN` remain separate outputs.
- UNKNOWN is reported as abstention; it is not counted as a correct negative.
- Thresholds are illustrative wiring-test values, not validated alarm thresholds.
- All GT is synthetic simulator state. No human annotation, manual correction, or AI pseudo-label is used.
- The output is not a trained model result, physical experiment, safety certification, or real-world performance claim.

## Test command

```bash
PYTHONPATH=src python -m unittest discover -s tests -p 'test_h02*.py' -v
PYTHONPATH=src python -m unittest discover -s tests -p 'test_safety_supervisor.py' -v
```

Tests are authored but must be run in an offline local environment before recording PASS. Do not use GitHub Actions for this step.

## Gate status

G1 novelty: HIGH COLLISION RISK / HOLD.  
G2 model/data rights: HOLD.  
G3 synthetic pipeline: IMPLEMENTED; execution and output inspection pending.  
G4 protocol: NOT FROZEN.  
G5 model experiments: NOT RUN.  
G6 independent/physical validation: NOT RUN.
