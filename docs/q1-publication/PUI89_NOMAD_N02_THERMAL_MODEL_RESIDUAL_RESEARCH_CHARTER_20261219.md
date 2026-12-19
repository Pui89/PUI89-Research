# N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage

**Product:** PUI89 AI NOMAD  
**Date:** 19 December 2026  
**Status:** PROPOSED / DOCUMENTED — NOVELTY HOLD; NOT IMPLEMENTED, NOT TRAINED, NOT TESTED, NOT VALIDATED  
**Portfolio role:** proposed twelfth topic in the six-product / twelve-topic registry, pending registry review and merge.

## 1. Research problem

A compact smart-luggage enclosure may contain edge-AI compute, a battery, sensors and other heat-generating electronics. Temperature changes can arise from ordinary workload variation, ambient temperature, luggage motion/orientation, enclosure boundary conditions or degradation of the cooling path. A simple temperature threshold may not distinguish these causes.

This study proposes to investigate whether a physics-informed thermal-response model and its residuals can help detect cooling degradation while avoiding false alarms caused by normal workload or ambient changes, and whether the resulting diagnosis can inform energy-aware fan-speed and compute-load control.

## 2. Proposed research question

Under a declared, reproducible portable-luggage thermal envelope, can a thermal-model residual diagnostic distinguish cooling-path degradation from workload- and ambient-driven temperature changes, and can that diagnostic improve energy/temperature trade-offs over threshold, observer-only and conventional control baselines?

## 3. Candidate contribution — hypotheses to falsify

- **H1:** A thermal model conditioned on workload, ambient temperature and operating state produces residual features that separate specified cooling-degradation scenarios from nominal workload changes better than temperature-threshold and temperature-derivative baselines.
- **H2:** Residual-based diagnosis improves fault-detection lead time or false-alarm trade-offs over a thermal observer without residual diagnosis.
- **H3:** A diagnosis-aware fan/load policy reduces simulated energy use or fan duty while satisfying a predeclared thermal constraint, compared with fixed-speed and threshold-triggered policies.

These are hypotheses, not findings. If the baselines perform equivalently, the proposed contribution is not supported.

## 4. Scope and system boundary

Proposed system elements:
1. Passive heat spreader / heat sink as the baseline thermal path.
2. Temperature sensors at declared model nodes.
3. Low-noise variable-speed fan activated only when required.
4. Fan-state or RPM observation where the selected design supports it.
5. A thermal observer producing predicted temperatures and residuals.
6. A fault diagnostic for specified cooling-path degradation modes.
7. An energy-aware supervisory policy that can request fan-speed changes or reduce compute load.

The system remains advisory/supervisory in the research prototype. Hardware-level thermal cut-offs and battery protections must remain independent and authoritative. No claim is made that software can replace certified battery or thermal protection.

## 5. Distinguishing variables and confounders

The experimental design must vary and record separately:
- Compute workload and time-varying heat generation.
- Ambient temperature and boundary conditions.
- Fan command, measured RPM (if available) and assumed/observed airflow.
- Cooling-path resistance or conductance degradation.
- Sensor bias, drift, dropout and timestamp faults.
- Enclosure orientation and motion-related boundary-condition changes, only where the simulator can define them reproducibly.
- Payload and component placement where these alter the thermal network.

A residual is not automatically evidence of a cooling fault. Sensor faults, unmodelled heat sources and incorrect boundary conditions must be represented as competing explanations; otherwise the method may simply detect model mismatch.

## 6. Zero-cost, automatic-ground-truth pathway

Start with a deterministic lumped-parameter thermal network or other transparent simulator that records its exact parameters and equations. Ground truth may be generated only from known simulator state, injected fault schedules, deterministic heat inputs and sensor-generation metadata. Do not use human annotation, manual correction or AI predictions as ground truth.

Synthetic outputs must be labelled SYNTHETIC and must not be represented as measured hardware behaviour. Before any physical claim, obtain independently measured component temperatures, ambient conditions, fan RPM/airflow and electrical power using calibrated instruments and a separately documented protocol. No such measurements are currently available or claimed.

## 7. Required baselines

At minimum compare:
- Fixed fan speed / fixed duty.
- Temperature-threshold fan control.
- Temperature derivative / rate-of-rise rule.
- Thermal RC observer without fault diagnosis.
- Residual-threshold diagnostic.
- Proposed residual-based diagnostic with workload/ambient conditioning.
- Conventional energy-aware controller (e.g. constrained rule-based or model-predictive baseline), if a reproducible implementation is available.

Do not compare only against deliberately weak baselines. Record exact parameter tuning and use identical thermal constraints and scenarios.

## 8. Metrics and decisive experiments

Report:
- Cooling-degradation detection AUROC/AUPRC and per-fault precision/recall.
- False alarms per simulated operating hour and detection delay.
- Confusion between cooling faults, workload shifts, ambient shifts and sensor faults.
- Temperature constraint violations, peak temperature and time above limit.
- Fan energy/duty and total system energy under the same workload.
- Compute throttling duration and task-performance impact.
- Calibration / uncertainty and UNKNOWN behaviour when evidence is insufficient.
- Runtime, memory and CPU cost of the diagnostic.

Use grouped train/validation/test splits by thermal configuration and fault scenario; reserve unseen combinations for OOD evaluation. Include ablations removing workload conditioning, ambient conditioning, fan telemetry and residual features. Predefine safety limits from component specifications before testing; do not invent universal temperature thresholds.

## 9. Novelty and prior-art risk

**G1 Novelty: HOLD / NOT ESTABLISHED.** Thermal modelling, residual-based fault detection, fan control, workload-aware thermal management, energy-aware control and smart-luggage cooling are established neighbouring areas. A new title, a luggage application, or combining diagnosis with control does not establish novelty.

Required before a novelty decision:
1. Search peer-reviewed literature and patents for thermal-model residual diagnosis, cooling degradation, workload/ambient compensation, portable/enclosed electronics, smart luggage and energy-aware fan/load control.
2. Read the closest full texts and compare exact inputs, model structure, residual definition, fault classes, controller, constraints and evaluation.
3. Verify patent families and official independent/dependent claims; record jurisdiction, legal status and priority dates.
4. Build a claim-to-prior-art matrix and identify at least one falsifiable technical distinction not already disclosed or obvious from the closest combinations.
5. Reject or redesign the candidate if the core residual-based diagnosis/control combination is already disclosed.

No patentability, freedom-to-operate or legal opinion is provided.

## 10. Materials and rubber boundary

Natural rubber / natural latex is not a required element of this AI research topic. Do not force a rubber material variable into the method. If a future enclosure or cushioning configuration changes thermal boundary conditions, its properties must be independently measured and entered as explicit model parameters; no thermal insulation or fire-safety performance may be assumed from material identity alone. Material screening is a separate engineering workstream.

## 11. Evidence ledger

| Item | Status |
|---|---|
| Research title and scope | PROPOSED / DOCUMENTED |
| Literature discovery | PARTIAL / NOT SYSTEMATIC |
| Patent claim review | NOT YET VERIFIED |
| Novelty decision | HOLD — NO PASS |
| Simulator implementation for this scope | NOT YET IMPLEMENTED |
| Dataset / synthetic GT | NOT YET GENERATED |
| Model / controller implementation | NOT YET IMPLEMENTED |
| Training | NOT APPLICABLE / NOT RUN |
| Experiments and tests | NOT YET RUN |
| Physical calibration and validation | NOT YET AVAILABLE |
| Q1 readiness | NOT ESTABLISHED |

## 12. Decision rule

Proceed to implementation only after a documented G1 novelty review and a frozen, falsifiable protocol. If no defensible claim-level distinction remains, mark REJECT or redesign; do not keep the topic solely to preserve a twelve-topic count.
