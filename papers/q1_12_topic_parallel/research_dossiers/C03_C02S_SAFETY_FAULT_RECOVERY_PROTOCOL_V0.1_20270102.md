# Paper 03 Research Protocol — C02-S / C03 Safety-Aware Planning and Fault Recovery

**Status:** PRE-REGISTRATION DRAFT / NOVELTY HOLD / NO EXPERIMENTS EXECUTED  
**Package label:** C03 (third Coconut AI full paper)  
**Canonical work-package ID:** C02-S (subordinate study under C02; not a new canonical topic)  
**Repository baseline:** \`1e52c97970a57a4b3f9b9958df65853e8d0b4b79\`

## 1. Working title

**Safety-Aware Robotic Planning and Fault Recovery in a Simulated Coconut Orchard: A Fault-Injection Benchmark and Supervisory Recovery Evaluation**

This is a proposed title only. It must not be treated as a novelty claim or as a frozen canonical topic title.

## 2. Scope and non-claims

The study evaluates planning, fault containment, safe stopping, recovery and task deferral in a declared simulated coconut-orchard manipulator task.

It does not establish:
- physical harvesting success;
- real-world robot safety or certification;
- reachability from C02-R;
- localization accuracy from C02;
- successful stem cutting or fruit detachment;
- safe manipulation of real coconut bunches;
- autonomous operation without human supervision.

The simulator must be treated as an experimental instrument. The model receives only causal, available observations. Hidden simulator truth is reserved for ground-truth scoring.

## 3. Novelty collision and required distinction

The 2026 *Journal of Field Robotics* article by Thimmaiah and Poobalasubramanian (DOI 10.1002/rob.70385) already presents a coconut-harvesting digital twin, staged task flow, IK/SAC control, trajectory reset/reorientation and retry-based recovery. Generic coconut orchard simulation, IK/RL motion planning and retry recovery are therefore not novelty claims.

The candidate distinction is a predeclared, independently reproducible safety/fault-assurance benchmark comparing supervisory policies under controlled, independently injected faults, with continuous collision/swept-volume checks, explicit safe-stop/abort states and scenario-group statistical evaluation. G1 remains HOLD until full-text claim-level comparison confirms that this is materially distinct and useful.

## 4. Research questions

- **RQ1:** How do perception, calibration, sensing, actuation and communication faults affect collision constraints and task completion in a fixed, declared simulated coconut-orchard task?
- **RQ2:** Does a supervisory state-machine recovery policy reduce unsafe motion and improve safe fault containment compared with no-recovery, retry-only and reactive-replanning baselines?
- **RQ3:** What trade-offs arise between task completion, recovery success, safe abort, minimum clearance and computation cost across held-out orchard layouts and fault severities?
- **RQ4:** Under unobservable or ambiguous faults, does the system abstain/stop safely rather than using hidden simulator information?

## 5. Hypotheses (to be frozen only after novelty and design review)

- **H1:** A supervisory policy with fault-state monitoring and safe retreat/stop/abort logic will reduce unsafe-motion incidence versus retry-only and no-recovery baselines under the same fault scenarios.
- **H2:** The supervisory policy will increase safe containment/abort success under faults that cannot be reliably diagnosed from available observations.
- **H3:** Any safety improvement may incur a measurable task-completion or time penalty; this trade-off must be reported rather than hidden.
- **H4:** Performance will degrade under held-out orchard geometries and combined fault conditions; the size and pattern of this degradation will be quantified.

Hypotheses are not results. They must be predeclared before confirmatory test execution.

## 6. System boundary and causal information flow

### Hidden simulator state (ground truth only)
- exact tree, trunk, branch and foliage geometry;
- exact robot joint positions/velocities/torques;
- exact target pose and target motion;
- injected fault identity, onset, duration and severity;
- true collision events and continuous minimum clearance;
- task success/failure and recovery outcome.

### Deployable observations (policy inputs only)
- noisy and delayed joint encoder estimates;
- declared camera/depth or point-cloud observations with missing sectors;
- timestamps and sensor health indicators available to the controller;
- controller-reported actuator current/torque/velocity estimates;
- communication/watchdog state and observed packet timing;
- planner's own path/clearance estimates from the available map.

Never expose hidden state, future occupancy, future branch displacement, injected fault labels or exact collision truth to the planner. If a fault is not observable, the expected safe behavior is to stop, retreat only when justified, defer the target or request human intervention.

## 7. Simulator specification

The simulator must explicitly declare:
- rigid-body manipulator geometry and joint limits;
- actuator velocity, acceleration, torque and delay bounds;
- orchard trunk/branch/canopy geometry and collision representations;
- target cluster placement and task waypoints;
- sensor placement, field of view, sampling, noise, delay and dropout;
- collision/contact engine and continuous or conservative swept-volume checking;
- integration step, solver settings and deterministic seed handling;
- planner compute budget and hardware/software environment.

Do not use an arbitrary generic arm as evidence of a coconut harvesting system. If no validated coconut-harvester geometry exists, label the robot a generic declared manipulator test platform and limit claims accordingly.

## 8. Fault-injection matrix

| Fault family | Examples | Ground truth retained for scoring | Policy-visible evidence |
|---|---|---|---|
| Perception | missing point-cloud sector, false obstacle region, stale image/depth, target-pose bias | exact missing/false region and injected onset | only observed frame/map and age/quality metadata |
| Calibration | camera-to-base drift, joint zero offset | true transform and drift magnitude | estimated calibration residual/health only |
| Sensing | dropout, bias, noise increase, timestamp jitter | injected fault parameters | corrupted samples, timestamps, health flags derived from available signals |
| Actuation | joint speed/torque derating, delay, encoder bias, stall | exact actuator fault and physical state | observed tracking/current/velocity residuals |
| Communication | packet loss, delayed commands, watchdog timeout | exact injected packet schedule | received packets, age and watchdog state |
| Environment | branch displacement/sway, target movement | true geometry and motion | delayed/noisy observations only |
| Combined | predeclared pairwise or selected multi-fault combinations | all hidden injection metadata | causal observations only |

Fault severity levels, occurrence probabilities and combination rules must be justified and frozen before the confirmatory test set is run. Do not tune them after seeing final outcomes.

## 9. Planning and recovery policies

All policies must receive the same observations, robot limits, map, scene and compute budget.

1. **P0 — No recovery:** nominal planner; safe low-level emergency stop may remain as an invariant interlock, but no task-level recovery logic.
2. **P1 — Retry-only:** retry the failed motion/target under a fixed retry budget; no deliberate fault diagnosis or recovery-condition change.
3. **P2 — Reactive replan:** replan from the latest available observation after a detected fault/constraint violation.
4. **P3 — Supervisory recovery:** state-machine policy with observation verification, safe retreat when verified clear, replan, target defer, safe stop and human-intervention-required states.

Planner comparison should include a justified sampling-based baseline (e.g., Bi-RRT/RRT-Connect) and one stronger alternative (e.g., RRT* / Informed RRT* or a suitable optimization-based planner). Use identical collision checking, constraints, observation availability and computation budgets. Do not claim an algorithm is superior based on unmatched settings.

## 10. Metrics

### Safety and containment
- collision incidence per episode and per motion;
- collision duration/penetration or a justified severity proxy;
- continuous minimum clearance;
- unsafe-motion incidence after fault onset;
- constraint violations (joint position, velocity, acceleration, jerk, torque);
- correct safe-stop, safe-abort and safe-deferral rates;
- fault-detection and containment latency.

### Recovery and task performance
- recovery success conditional on fault type and severity;
- task completion and target deferral;
- number of replans and retries;
- time to safe state and time to recover;
- path length and execution time;
- planning time and compute consumption.

### Reliability and uncertainty
- UNKNOWN/insufficient-observation coverage;
- unsafe action rate conditional on UNKNOWN;
- performance on held-out orchard layouts, fault combinations and severity bands;
- per-scenario and per-seed confidence intervals.

Report safety and productivity separately. Do not collapse them into one score unless a predeclared utility function with justified costs is also reported.

## 11. Data splits, seeds and statistics

- Split by complete orchard/tree-layout groups, not waypoints or individual frames.
- Keep all episodes from the same scene geometry and correlated fault family in one split.
- Hold out orchard geometries, fault combinations and at least selected severity bands.
- Freeze generator seeds, planner seeds and scenario manifest before final evaluation.
- Set sample size using a predeclared minimum detectable effect or precision target for collision/unsafe-event rates. Rare safety events need substantially more episodes than ordinary accuracy metrics.
- Report per-seed and pooled metrics with scenario-group bootstrap or suitable hierarchical intervals.
- Use paired comparisons on identical scenario/fault draws.
- Correct for multiple comparisons where multiple planners/policies are compared.
- Report all failures and excluded runs with reasons; never silently discard planner timeouts or collision episodes.

## 12. Ablations and negative controls

- remove fault monitor;
- remove observation-age/staleness check;
- remove safe-retreat verification;
- remove supervisory stop/abort state;
- replace continuous swept-volume checks with waypoint checks only (diagnostic unsafe comparator, never the proposed safe method);
- remove replanning;
- disable recovery;
- shuffle/permutate fault labels;
- inject a fault that is not observable from the policy's inputs.

Negative controls should show that the system does not obtain oracle-perfect fault detection or future-state awareness.

## 13. Reproducibility requirements

Store:
- source commit and clean-checkout instructions;
- simulator version and configuration;
- robot and orchard geometry files;
- scenario/fault manifests;
- random seeds and seed derivation;
- command lines and environment;
- per-episode raw logs and outcome records;
- metric calculation scripts;
- figures/tables source;
- SHA-256 manifest;
- independent test report.

No results section can be populated until these runs have actually executed and the artifacts have been inspected.

## 14. Gate status

| Gate | Status |
|---|---|
| Scope mapped to canonical C02-S | DOCUMENTED |
| Novelty collision review | HOLD — direct 2026 coconut digital-twin/recovery prior art |
| Research questions and hypotheses | PROPOSED |
| Simulator implementation | NOT TESTED / NOT VERIFIED |
| Fault injection and independent GT | NOT TESTED / NOT VERIFIED |
| Planner/recovery baselines | NOT TESTED / NOT VERIFIED |
| Experiments | NOT EXECUTED |
| Statistical analysis | NOT EXECUTED |
| Full manuscript | NOT STARTED |
| Journal readiness | NOT READY |

## References

1. Thimmaiah, P., and Poobalasubramanian, M. (2026). A Hybrid Digital-Twin Framework Integrating Kinematics-Aware Control and Reinforcement Learning-Based Fine-Motion Refinement for Autonomous Coconut Harvesting. *Journal of Field Robotics*. https://doi.org/10.1002/rob.70385
2. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., and Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors*, 24(24), 8113. https://doi.org/10.3390/s24248113
3. Ma, P., et al. (2024). Multi objective motion planning of fruit harvesting manipulator based on improved BIT* algorithm. *Computers and Electronics in Agriculture*, 224, 109567. https://doi.org/10.1016/j.compag.2024.109567
4. Lin, G., et al. (2021). Collision-free path planning for a guava-harvesting robot based on recurrent deep reinforcement learning. *Computers and Electronics in Agriculture*, 188, 106350. https://doi.org/10.1016/j.compag.2021.106350
5. Wu, Y., Tian, Z., and Ma, W. (2026). Research Status and Challenges of Robot Arms and Motion Path Planning for Ground-Based Fruit and Vegetable Harvesting Robots. *Agronomy*, 16(19), 1915. https://doi.org/10.3390/agronomy16191915
