# Paper 03 — Safety-aware robotic harvesting and fault recovery

**Status: Public research draft. Safety model, implementation, and experiments are not yet verified.**

## Title
**Thai:** การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสวนมะพร้าวจำลอง

**English:** Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments

## Structured abstract draft
**Background:** Robotic harvesting in cluttered orchards couples motion planning, collision, actuation, sensing, and recovery risks. Task completion alone is not an adequate objective.

**Objective:** Propose a synthetic-orchard evaluation framework for safety-aware harvest planning, fault detection, safe stopping, and controlled recovery.

**Methods:** A parameterized orchard and robot model will represent obstacles, target bunches, robot configuration, motion constraints, and fault scenarios. A safety supervisor will monitor explicit constraints and choose among continue, slow, stop, retreat, or recovery. Fault injection will be deterministic and traceable. Recovery is allowed only when preconditions and safe-state checks pass.

**Evaluation:** Planned measures include task completion, collision/contact events, minimum clearance, constraint violations, emergency-stop response, fault-detection delay, safe-stop success, recovery success/time, and unsafe-restart rate.

**Contribution sought:** A reproducible synthetic test protocol for evaluating the interaction between harvesting plans, safety constraints, and fault recovery. No safety certification or real-world risk reduction is claimed.

## Research questions
1. How should harvest plans encode geometric, kinematic, and operational safety constraints?
2. Can deterministic fault injection evaluate safe-stop and recovery behavior across repeatable orchard scenarios?
3. What trade-offs arise among task completion, path efficiency, clearance, and conservative stopping?
4. Under which fault and environmental conditions must the system reject recovery and remain safe?

## System model
Specify the robot and harvesting mechanism before experiments. Include kinematic chain, joint/velocity limits, actuator and braking abstractions, tool geometry, collision/exclusion zones, sensor coverage and latency assumptions, communication/control assumptions, orchard geometry, target constraints, and emergency-stop/safe-state definitions. Simulation results cannot be generalized to unspecified hardware.

## Safety architecture
1. Mission planner proposes an action.
2. State/environment estimator supplies timestamped state and uncertainty.
3. Safety monitor checks invariants, clearance, limits, and data validity.
4. Supervisor authorizes continue, constrained motion, stop, retreat, or recovery.
5. Event logger records inputs, decisions, faults, and state transitions.

The safety monitor must be able to veto planner commands. Invalid or stale state, violated constraints, or uncertain recovery preconditions must trigger a defined safe response.

## Fault and recovery protocol
Predefine fault classes, including target-localization loss/inconsistency, unexpected obstacle/contact, actuator saturation/stall, encoder/state-estimation inconsistency, communication delay/loss, power interruption/low energy, and planner timeout/invalid trajectory.

For each fault, specify trigger conditions, severity, expected detection, safe-state action, recovery preconditions, retry limits, and terminal failure behavior. Not every fault is recoverable. Unsafe restart is a critical failure.

## Experimental design and metrics
Compare a declared baseline planner with the safety-supervised method under matched scenes and seeds. Predefine scenario groups and fault injections. Report task completion, path length/time, collision/contact counts, minimum-clearance distribution, invariant violations, fault-detection rate/delay, safe-stop success, recovery success/duration, unsafe-restart rate, and abstention/mission-abort rate.

Use repeated seeds, paired comparisons where appropriate, uncertainty intervals, and a predeclared statistical analysis plan. Report every scenario class, including failures.

## Reproducibility and limitations
Release simulator configuration, robot model, safety invariants, fault definitions, state-machine specification, scenarios, seeds, logs, metric scripts, and hashes when available. Synthetic experiments establish behavior only within modeled assumptions. They do not establish machinery/functional-safety/electrical/agricultural-equipment compliance or replace hazard analysis and physical validation.

## Results
**Not yet available.** No collision rates, recovery rates, response times, risk reduction, or statistical significance claims are reported.

## Conclusion
To be completed after safety-model review, implementation testing, and preregistered experiments.

## References
To be completed after a documented literature search and full-text appraisal. No references are fabricated in this draft.
