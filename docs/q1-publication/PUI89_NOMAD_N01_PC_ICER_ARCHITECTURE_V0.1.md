# PC-ICER Perception Architecture — N01 implementation v0.1

Canonical topic remains N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data.
Architecture candidate: Physics-Constrained Interaction-State and Causal Event Reconstruction (PC-ICER).
Status: IMPLEMENTED RULE-BASED REFERENCE PROTOTYPE; NOT VALIDATED; NOT A NOVELTY PASS.

## Implemented
- Deterministic states: supported rest, supported motion, lifted/airborne, tipping/rotation, impact-contact and UNKNOWN.
- Conservative cause hypotheses using external-force and contact evidence.
- Abstention when required observations are missing or contradictory.
- Contiguous temporal segmentation.
- Unit tests for states, causal abstention, UNKNOWN and segmentation.

## Scientific limitations
The rule scores are heuristic margins, not calibrated probabilities. Cause hypotheses are not proof of unique real-world causation. This is a deterministic reference baseline, not a trained AI model and not validated on physical luggage.

## Input CSV schema
time_s, contact, normal_force_n, vz_mps, speed_mps, pitch_rate_rps, accel_norm_mps2, external_force_norm_n, sensor_valid

These values are simulator-observable. A field unavailable in deployment may be used as simulator-side supervision/evaluation metadata only, never as an inference-time feature. Ground truth must be generated independently from simulator states and deterministic event rules. Predictions must never become labels.

## Run
python scripts/nomad_n01/pc_icer_perception.py --input path/to/simulator_trace.csv --output predictions.csv --segments segments.json

PYTHONPATH=scripts/nomad_n01 python -m unittest discover -s tests/nomad_n01 -p 'test_pc_icer_perception.py'

## Next gates
1. Connect the planar simulator to emit this trace schema and separate applied external force from contact impulse.
2. Add 3-D orientation transforms, centre-of-mass variation and sensor-frame observations.
3. Validate contact mechanics, energy behavior, timestep convergence and event-boundary ground truth.
4. Add temporal alignment disturbances and missing/bias/saturation channels.
5. Compare deterministic reference with RF, TCN and GRU under episode-held-out and nuisance-condition-held-out splits.
6. Define and implement a new learned method only after reference baselines and literature/patent claim review.
7. Calibrate uncertainty using held-out validation data; heuristic scores must not be called probabilities.
8. Report event onset/offset error, event IoU, macro-F1, calibration, selective risk/coverage, false-confident rate, latency and memory.

## Evidence gate
| Gate | Status |
|---|---|
| Rule-based interaction perception | IMPLEMENTED |
| Unit tests | ADDED; execution not yet recorded |
| Simulator integration | NOT IMPLEMENTED |
| Physics validation | NOT VERIFIED |
| Real sensor validation | NOT DONE |
| Learned PC-ICER model | NOT IMPLEMENTED |
| Ablation/statistical evaluation | NOT DONE |
| Novelty/patent assessment | HOLD |
| Q1 readiness | NOT READY |

No performance or novelty claims until gates pass. No human annotation and no pseudo-labels; unsupported states remain UNKNOWN.
