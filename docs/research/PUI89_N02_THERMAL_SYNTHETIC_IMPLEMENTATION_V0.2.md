# AI NOMAD N02 — Thermal Implementation V0.2

**Canonical topic:** Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage

**Status:** IMPLEMENTED IN SOURCE / TESTS AUTHORED, NOT YET RUN / NOT PHYSICALLY VALIDATED. N02 remains a research workstream; novelty clearance and physical claims require independent evidence.

## Added in V0.2

- One-step nominal thermal-model residuals for compute, heat sink and enclosure nodes.
- Missing observation handling: residuals become UNKNOWN and predictor continuity resets.
- Sustained-window residual screening for cooling-degradation anomalies.
- Rule-based thermal control baseline with normalized fan command and workload cap.
- Critical-temperature override that maximizes fan command and reduces workload.
- Transparent objective proxy for comparing fan effort and workload throttling; it is not measured electrical energy.

## Evaluation boundary

The detector is a screening baseline, not a trained classifier. The controller is a heuristic, not a safety-rated controller. Tests that copy simulator states into observed channels validate deterministic pipeline plumbing only; they do not establish sensor accuracy, fault-detection performance, energy savings, physical plausibility or generalization.

## Run locally

From repository root:

    python -m unittest tools.shared_ai_core.n02_thermal.test_simulator tools.shared_ai_core.n02_thermal.test_detection_control -v

Python standard library only. No install, dataset download, network, paid service, cloud/GPU or GitHub Actions is required.

## Next validation gates

1. Execute unit tests and record exact environment/output.
2. Run timestep and numerical-stability screening for the forward-Euler simulator.
3. Define train/validation/test splits by episode and operating condition; prohibit leakage.
4. Add controlled fault/no-fault scenario matrix and ablations.
5. Screen parameter sensitivity and uncertainty; report UNKNOWN where observability is insufficient.
6. Obtain lawful physical temperature/power measurements before any physical-fidelity or energy-saving claim.
7. Complete claim-level literature and patent review before asserting novelty.
