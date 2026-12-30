# Paper 03 — Safety-aware robotic harvesting and fault recovery

**Document type:** Expanded system-level manuscript protocol / draft  
**Evidence status:** PROPOSED. No implemented safety controller, fault-injection run, physical test or certification is claimed.  
**Approved relationship:** C02-S system-level sub-study integrating C02 localization and C02-R reachability. It is not a new canonical topic ID or a thirteenth research topic.

## Title

**Thai:** การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสวนมะพร้าวจำลอง

**English:** Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments

## Abstract

**Background:** Harvest planning in a cluttered orchard involves target uncertainty, geometric constraints, obstacles, actuator and sensor faults, and recovery decisions. Task completion alone is insufficient to characterize system behavior.

**Objective:** Specify a synthetic-orchard evaluation framework for safety-constrained harvest planning, fault detection, safe stopping, retreat and guarded recovery.

**Methods:** A declared robot/orchard model will define geometry, kinematics, operating limits, safety invariants and safe states. A safety supervisor will independently check planner proposals and may authorize constrained motion, stop, retreat, recovery or terminal abort. Faults will be injected deterministically, and recovery will require explicit preconditions and valid state estimates.

**Evaluation:** Planned measures include collision/contact events, invariant violations, minimum clearance, safe-stop success, fault detection delay, recovery success/time, abort rate and unsafe-restart rate.

**Results:** Not available. No safety performance or risk-reduction result is claimed.

**Conclusion:** The proposed protocol evaluates behavior only within a declared synthetic model. It does not establish physical machinery safety, regulatory compliance or certification.

## Keywords

Robotic harvesting; safety-aware planning; fault injection; fault recovery; safe stop; synthetic orchard; safety supervisor; deterministic ground truth.

## 1. Introduction

A harvesting system must do more than produce a path to a target. It must detect invalid state estimates, respect kinematic and geometric constraints, respond to faults and avoid restarting when recovery conditions are not satisfied. Safety decisions should be independently auditable and must not depend solely on the mission planner.

This paper defines a synthetic-only protocol for evaluating safety-aware planning and recovery. It is a system-level sub-study under the Founder-approved coconut C02 workstream. It integrates target localization and reachability outputs but evaluates safety behavior separately. No physical safety or risk-reduction claim follows from simulation alone.

## 2. Literature review and research gap

The review must cover: (i) agricultural robot hazard scenarios; (ii) motion planning in cluttered orchards; (iii) safety supervisors and runtime assurance; (iv) fault detection and fault-tolerant control; (v) safe-stop and recovery state machines; (vi) deterministic fault injection and simulation-based safety evaluation; and (vii) relevant machinery/robotics safety standards, interpreted without claiming compliance.

**Search protocol:** search scholarly and standards sources using combinations of “agricultural robot safety”, “robotic harvesting collision avoidance”, “runtime assurance safety supervisor”, “robot fault recovery state machine”, “safe stop manipulator”, “fault injection robotics simulation”, and “orchard robot motion planning”. Record exact queries, date, inclusion/exclusion, full-text appraisal and claim-level comparison. Standards must be cited from authoritative publishers and edition/version recorded.

**Research gap status:** NOT ESTABLISHED. The proposed contribution is a reproducible fault-injection and recovery evaluation protocol with explicit unsafe-restart accounting. Novelty requires a completed comparison with closest prior methods.

## 3. Objectives and research questions

1. Define robot/orchard operating assumptions, safety invariants and safe states.
2. Specify a supervisor that can veto planner commands.
3. Create deterministic fault scenarios with traceable injection conditions.
4. Evaluate safe-stop, retreat, guarded recovery and terminal-abort behavior.
5. Quantify unsafe restart and failure cases rather than reporting task completion alone.

## 4. Materials and methods

### 4.1 System boundary and declared model

Specify the robot base, boom/manipulator kinematics, link/tool geometry, joint and velocity limits, actuator/braking abstractions, payload assumptions, sensor coverage/latency, communication assumptions, power state, orchard geometry, target constraints and collision model. State every simplification. Conclusions must not extend beyond this model.

### 4.2 Safety invariants and safe states

Define machine-checkable invariants before experiments, such as:
- Joint positions and velocities remain within declared limits.
- Robot links/tool maintain required clearance from forbidden geometry.
- Planner commands are rejected when state is stale, invalid or inconsistent.
- Motion is inhibited when safety-critical localization or calibration is unavailable.
- A stop/retreat/recovery transition is permitted only when its preconditions are satisfied.
- No automatic restart follows an unresolved fault or uncertain state.

For each invariant specify input signals, threshold, evaluation period, failure response, logging fields and test cases. Thresholds must be justified by the declared model and not presented as certified limits.

### 4.3 Safety architecture

The proposed architecture comprises:
1. Mission planner proposes a trajectory/action.
2. State estimator supplies timestamped state and uncertainty.
3. Safety monitor evaluates invariants, data validity, limits and collision margins.
4. Supervisor authorizes continue, constrained motion, stop, retreat, guarded recovery or terminal abort.
5. Event logger stores inputs, decision, reason code, fault state and transition history.

The safety monitor must be able to veto planner output. Failure or timeout of the monitor itself must lead to a declared safe response.

### 4.4 Fault catalogue and deterministic injection

Predefine fault classes and injection parameters:
- Target localization loss, jump or inconsistent pose.
- Unexpected obstacle or contact.
- Joint/actuator stall, saturation or response delay.
- Encoder/state-estimator inconsistency.
- Sensor dropout, stale timestamp, drift or contradictory modalities.
- Communication delay/loss.
- Power interruption or low-energy condition.
- Planner timeout, invalid trajectory or collision-check failure.

Each injection record must include fault ID, onset condition, severity, duration, affected component, seed, expected detection, safe response, recovery preconditions and terminal behavior. Include single and selected compound faults only where the combined scenario is justified.

### 4.5 Recovery state machine

Define explicit states: NORMAL, DEGRADED, STOPPING, SAFE_STOP, RETREAT_CHECK, RETREATING, RECOVERY_CHECK, RECOVERING, RESUME_CHECK, ABORT and FAULT_LATCHED. Specify allowed transitions, guards, timeouts, retry limits and audit events. A fault may be non-recoverable; the system must remain stopped or abort when preconditions fail. Unsafe restart is a critical failure even if the task later completes.

### 4.6 Experimental design

Compare a declared baseline planner without the proposed supervisor against the safety-supervised method under matched scenes, seeds and fault injections. Include nominal, boundary, sensor-fault, actuator-fault, obstacle/contact and communication-fault scenarios. Freeze scenario definitions and metrics before confirmatory runs. Report all failed and aborted episodes.

### 4.7 Equipment, computer and software

No physical robot, safety-rated controller or instrument is claimed as used. For each actual run record:
- Computer make/model, CPU, RAM, GPU/VRAM, operating system, drivers and storage.
- Simulator and physics engine versions; robot description/model format; planner, kinematics and collision library versions.
- Runtime, package lockfile, configuration hashes, seeds, time step, solver settings and log format.
- Hardware and sensor provenance if physical equipment is ever introduced; apply the non-China-origin restriction and file-level rights review.
- Any physical test instrumentation, calibration and safety procedures only if actually used.

The protocol is designed for a zero-cost local synthetic workflow. Do not list candidate tools as tools used until run logs prove execution.

### 4.8 Evaluation metrics

Primary safety metrics: unsafe-restart rate; safety-invariant violation count; collision/contact events; minimum clearance; safe-stop success; fault-detection rate and delay; recovery success and duration; terminal-abort rate; and false recovery authorization. Secondary task metrics: completion rate, path length/time and planner timeout. Report per fault class, severity, scene and seed. Define denominators and censoring for aborted runs.

### 4.9 Statistical analysis

Predeclare independent unit (episode/scene/seed), paired comparisons, confidence intervals, effect sizes and treatment of repeated episodes. Include uncertainty intervals for rare critical events and explicitly state when sample size is insufficient. Do not claim zero risk from observing zero failures in a finite simulation set.

## 5. Experimental results

**Status: NOT RUN / NOT AVAILABLE.** No collision rate, fault-detection delay, recovery rate, risk reduction or statistical significance is available. Required outputs include scenario coverage, state-transition traces, invariant violations, safe-stop and recovery outcomes, unsafe-restart cases, baseline comparisons and confidence intervals. All results must link to raw event logs and exact configuration hashes.

## 6. Figures and tables

Planned figures:
1. System architecture showing planner, state estimator, safety monitor, supervisor and event logger.
2. Safety-invariant monitoring and command-veto sequence.
3. Fault injection and recovery state machine with guarded transitions.
4. Example synthetic orchard scenarios and hazard/clearance zones.
5. Outcome plots for safe-stop, recovery, abort and unsafe restart generated only from actual run data.

Planned tables: robot/system assumptions; safety invariants; fault catalogue; recovery transition guards; simulator/software environment; scenario matrix; baseline and supervised outcomes; all failure cases. Figures must be generated from version-controlled source or actual simulator exports; no illustrative graph may be presented as experimental evidence.

## 7. Discussion

Interpret safety and task performance together. A higher task-completion rate cannot compensate for unsafe restart or invariant violations. Discuss conservative stopping, false alarms, recovery rejection, stale-state handling, model fidelity and fault coverage. Separate simulated supervisor behavior from physical machinery safety. Compare with literature only after source-level review.

## 8. Limitations

A synthetic model cannot capture every mechanical failure, flexible structure, environmental disturbance, human interaction, sensor imperfection or actuator behavior. Safety invariants and thresholds are model assumptions, not certified limits. Simulation does not replace hazard analysis, risk assessment, safety-rated hardware, independent engineering review or controlled physical testing.

## 9. Conclusion

**Pending implementation and experiments.** The intended contribution is a reproducible synthetic evaluation protocol for safety-aware harvesting plans and guarded fault recovery. Final conclusions require implementation, fault-injection tests, full failure reporting, independent review and, for any physical safety claim, appropriately controlled instrumented validation.

## 10. Declarations

Authors/affiliations, contributions, funding, competing interests, permissions, data/code availability and acknowledgements must be completed from verified facts and author approval. Do not claim standards compliance, ethics approval or institutional authorization without documentary evidence.

## 11. References

**Pending source-level literature and standards review.** Cite only verified publications and authoritative standards with exact edition, DOI/URL and claim-level appraisal. No references are fabricated.

## 12. Supplementary materials

Planned: system model; invariant catalogue; state-machine specification; fault-injection schema; scenario and seed manifests; simulator configuration; environment lockfile; event-log schema; metric scripts; failure traces; and SHA-256 manifests.
