# Coconut AI Three-Paper Workstream — Prework, Gap and Gate Audit

**Audit date:** 2027-01-02  
**Repository baseline:** \`Pui89/PUI89-Research\`  
**Source branch HEAD:** \`1e52c97970a57a4b3f9b9958df65853e8d0b4b79\`  
**Prework branch:** \`research/coconut-three-paper-prework-20270102\`  
**Evidence class:** Repository audit + targeted external literature/journal-source screen  
**Execution boundary:** No new Coconut experiments are authorized by this record while H02 → N01 gates remain HOLD.

## 1. Executive status

| Paper package | Existing assets/evidence found at baseline | Current scientific status | Main unresolved blockers |
|---|---|---|---|
| C01 — appearance-group classification | Working manuscript in \`papers/q1_12_topic_parallel/C01.md\`; 6,000 synthetic 96×96 RGB images, five seeds, 1,200 object groups, group-disjoint split; image-only HSV/RBF-SVM and nuisance holdouts; benchmark evidence file | Synthetic benchmark executed; G1 novelty HOLD; G6 NOT PASSED | No real coconut images; taxonomy is a generator-defined four-group score, not independently validated; stylized renderer/sim-to-real gap; no systematic review or independent taxonomy review |
| C02 — 3D localization and geometric uncertainty | Working manuscript in \`papers/q1_12_topic_parallel/C02.md\`; five-seed structured four-view projection experiment; geometry and uncertainty figures; group-max conformal comparator | Synthetic baseline executed; G1 HOLD; NOT submission-ready | Known correspondences and fixed calibration; no detector or orchard imagery; calibration uncertainty and correspondence failures not modeled end-to-end; conformal test coverage below 95% in two seeds; no physical camera validation |
| C03 package label — safety-aware planning and fault recovery | No independent C03 manuscript or topic-specific evidence file found in the inspected baseline tree; canonical workstream maps Paper 03 to subordinate C02-S | Research design / novelty HOLD; no C03 experiments verified | Direct recent coconut digital-twin + IK/SAC + retry/recovery prior art; C02-S/C02-R separation needs formalization; no independent simulator, fault matrix, GT, baselines or evidence package found |

**Dependency gate:** H02 scientific acceptance is HOLD. Its ten-seed 36,000-record evidence is synthetic software evidence and the manuscript explicitly states that important baseline/risk–coverage/physical validity gaps remain. N01 is also HOLD because its existing generator creates event-conditioned feature vectors rather than time-series episodes. Accordingly, no new C01/C02/C03 experimental execution is claimed or initiated by this prework. Literature review, novelty analysis, manuscript audit and protocol design are non-dependent and may proceed.

## 2. Authoritative scope mapping — preserve the 12-topic invariant

The canonical registry version 1.3 states that C01 anchors Paper 01, C02 anchors Paper 02 plus subordinate C02-R reachability, and C02-S is the system-level safety-aware planning/fault-recovery sub-study for Paper 03. C02-R and C02-S are subordinate work packages under C02, not additional active topic IDs.

Therefore:

- The Founder-facing package may retain the three-paper labels C01, C02 and C03.
- The internal canonical identifier for Paper 03 must remain **C02-S**, with **C03** recorded only as the third-paper package label / manuscript shorthand.
- Do not add a thirteenth canonical topic ID or silently rewrite the registry.
- C02 localization results cannot serve as reachability evidence; C02-R cannot serve as C02-S safety evidence.
- C02-S must have its own simulator, scenario ground truth, fault injection, planner/recovery baselines, metrics, logs, seeds and analysis.
- C02/C02-R outputs may be integrated as explicitly noisy upstream inputs in a separate end-to-end integration experiment, but the C02-S standalone safety benchmark must not use their metrics as its own outcomes.

## 3. C01 audit — current evidence and scientific limits

Repository evidence record \`C01_IMAGE_BENCHMARK_EVIDENCE_20270101.md\` documents:

- 6,000 procedural RGB images at 96×96.
- Five deterministic seeds: 18901, 28901, 38901, 48901 and 8901.
- Four balanced operational appearance groups; 1,200 object groups with five views each.
- Group-disjoint 3,600 / 1,200 / 1,200 train/validation/test split.
- Image-only HSV histogram + RBF-SVM pooled accuracy 68.92% and macro-F1 68.21%; group-bootstrap confidence intervals recorded.
- Synthetic nuisance holdouts: unseen background accuracy 51.51%, high occlusion 55.43%, extreme viewpoint 63.99%, high illumination 61.15%.
- Latent-parameter and exact generator-rule comparators are not image-only deployment baselines.
- The evidence is synthetic only; no real coconut photographs are present.

The current C01 manuscript correctly restricts the task to operational external-appearance groups, not biological maturity, freshness, quality, cultivar, harvest readiness or defect grading. Preserve this boundary.

### Novelty finding

The existing G1 screen already records coconut maturity/appearance classification and harvesting vision prior art. A further directly relevant 2026 study was verified:

Suneetha, B. S. Rashmi and H. M. Nandini (2026), “A Hybrid Deep–Texture Feature Fusion Framework for Coconut Maturity Classification Using MobileNetV2 and Local Binary Patterns,” *Indian Journal of Science and Technology*, 19(38), 2639–2648, DOI: 10.17485/IJST/v19i38.1293. It uses 3,050 coconut images and visual appearance/texture cues for three maturity stages. This does not make C01 identical, but it makes any broad claim that coconut appearance/texture classification is new untenable.

The defensible contribution hypothesis remains a transparent, reproducible, group-disjoint synthetic benchmark for four narrowly defined operational appearance groups and explicit nuisance-domain holdouts. This is not yet cleared novelty: the four-group taxonomy is generator-defined, not expert-validated, and the renderer is stylized.

### Required C01 closure

1. Freeze the four operational group definitions in observable visual terms; document decision boundaries and counterexamples.
2. Conduct a systematic literature and public-dataset review, with databases, dates, exact queries, screening rules and a PRISMA-style record.
3. Audit whether the 4-group score represents a meaningful observable taxonomy rather than arbitrary bins of latent parameters.
4. Independently assess renderer realism and quantify appearance-domain mismatch.
5. Acquire or obtain permission for an independently sourced, rights-cleared real coconut image set under documented acquisition conditions; do not use images whose commercial/research rights are unknown.
6. Lock group-level train/validation/test splits before any real-image model tuning. Avoid identity, orchard, camera and capture-session leakage.
7. Compare image-only baselines; retain latent-parameter rules only as oracle/reference analyses.
8. Add external-domain evaluation and calibration/abstention only where supported by data.
9. Re-run all required seeds after the final protocol is frozen.
10. Keep G1 HOLD until novelty and taxonomy validity are independently defensible.

## 4. C02 audit — current evidence and scientific limits

Repository evidence record \`C02_SYNTHETIC_5SEED_EVIDENCE_20270101.md\` documents five seeds with 1,200 structured records each, known four-view pinhole projections, known correspondences and fixed calibration. The current manuscript reports mean 3D error about 0.0708 m and a group-max conformal comparator with mean group coverage 95.56%, but two of five seeds remain below 95%; its mean radius is 24.4% wider than the empirical selector.

The evidence explicitly states that this is a simple synthetic comparator, not a reproduction of the cited visibility-aware conformal method. The present system is not an end-to-end image localization pipeline: it does not include image detection, real orchard imagery, physical camera calibration, or correspondence matching under realistic occlusion.

### Newer prior art verified

- Hu et al. (2026), “Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions,” *Computers and Electronics in Agriculture*, 241, 111221, DOI: 10.1016/j.compag.2025.111221. This work reports calibrated dual-RGB-D fusion, matching under occlusion, and greenhouse validation. It is a strong methodological comparator.
- Zhao et al. (2026), “Adapting SAM3 for 3D fruit counting with cross-view contrastive learning and Hough voting,” *Computers and Electronics in Agriculture*, 255, 112325, DOI: 10.1016/j.compag.2026.112325. It combines multi-view evidence, 3D voting and uncertainty-weighted representation for partly occluded fruit, with synthetic and real-crop evaluation and public code/data.
- Liu et al. (2025), “A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting,” *Computers and Electronics in Agriculture*, 237, 110634, DOI: 10.1016/j.compag.2025.110634.

These works materially raise the bar. Generic multi-view localization, triangulation, occlusion handling or uncertainty calibration cannot be claimed as novel.

### Required C02 closure

1. Complete full-text, claim-level comparison against the closest multi-view fruit localization, calibration and uncertainty methods.
2. Implement realistic image/depth observation generation or narrow the paper explicitly to a geometric benchmark; do not imply image-based detection.
3. Model calibration perturbation, correspondence mismatch, missing views, depth bias/noise, occlusion and camera-pose uncertainty.
4. Separate target geometry/pose ground truth from all observations and predictions.
5. Add meaningful baselines: single-view geometry, multi-view least-squares, robust estimation under outliers, depth-based baseline where applicable, and a fair uncertainty calibration comparator.
6. Evaluate coverage, interval/set size, localization error, failure/abstention and group-conditional performance; report seeds where target coverage fails.
7. Increase independent scene groups sufficiently for stable uncertainty estimates and predeclare sample-size rules.
8. If claiming coconut-specific localization, justify coconut geometry/cluster characteristics and test against relevant non-coconut transfer cases.
9. Physical camera/field validation remains an external requirement for a field-robotics deployment claim; synthetic-only claims must be explicit.
10. Keep G1 HOLD until a genuinely differentiated contribution is demonstrated.

## 5. Paper 03 / C02-S — immediate novelty collision

A directly relevant coconut paper was published online on 6 December 2026:

Thimmaiah, P. and M. Poobalasubramanian (2026), “A Hybrid Digital-Twin Framework Integrating Kinematics-Aware Control and Reinforcement Learning-Based Fine-Motion Refinement for Autonomous Coconut Harvesting,” *Journal of Field Robotics*, DOI: 10.1002/rob.70385.

Its published abstract describes a simulated coconut orchard/digital twin with trees, branches and coconut clusters; staged harvesting; Soft Actor–Critic fine-motion refinement; hybrid inverse-kinematics stabilization; trajectory reset/reorientation/retry recovery; and reported 95% cutting-stage success in its test setup. This is a direct and recent collision with a broad C03 title involving simulated coconut-orchard planning and fault recovery.

**Immediate consequence:** C03 cannot claim novelty merely for a coconut-orchard digital twin, robotic path planning, IK/RL planning, trajectory reset, retry or generic recovery. A generic simulation paper is not enough.

### Candidate distinct contribution — hypothesis only, not cleared

A defensible C02-S/C03 paper may be possible only if reframed as an independently designed **fault-injection safety-assurance benchmark and recovery-policy evaluation**, rather than another harvesting controller/digital twin. The distinct research question should be:

> Under controlled perception, calibration, sensing, actuation and communication faults in a simulated coconut-orchard manipulator task, which supervisory safety and recovery policies preserve collision constraints, correctly enter safe-stop/abort states, and recover task progress without using simulator-oracle information unavailable to the robot?

This candidate contribution must be rejected or redesigned if full-text comparison shows it is already covered by Thimmaiah & Poobalasubramanian or other closest prior art.

### Required C02-S/C03 independence

- Build an independent orchard/robot/fault simulator and independent scenario-level ground truth.
- Use C02/C02-R only as upstream research outputs in an optional separately labelled integration experiment.
- Do not reuse C02 localization error or C02-R reachability as C03 safety outcomes.
- Do not feed true future occupancy, true fault labels, future branch motion or simulator state into the planner/controller.
- The simulator may retain hidden truth for scoring only; deployable observations must include realistic noise, delay, missing data and uncertainty.
- Define continuous collision checking or a conservative swept-volume method; discrete waypoint-only checks are insufficient for a safety claim.
- Distinguish collision avoidance, safety constraint satisfaction, task completion, recovery success and physical safety. A simulated collision-free trajectory is not a safety certification.

## 6. C02-S/C03 predeclared experimental design proposal

### Scenario factors

- Orchard geometry: tree spacing, trunk/branch layout, canopy density, target cluster position and reachable/unreachable cases.
- Geometry uncertainty: branch displacement, map incompleteness, target pose perturbation and calibration drift.
- Perception faults: missing point-cloud sectors, occlusion changes, stale frames, false obstacle regions and target-pose error.
- Sensor/communication faults: dropout, timestamp delay/jitter, packet loss and temporary communication interruption.
- Actuation faults: joint velocity/torque derating, actuator delay, encoder bias and joint lock/stall; use declared safe simulator bounds.
- Dynamic disturbances: branch sway/displacement and moving obstacles with only causal, delayed observations.
- Task state: approach, transit, local replan, retreat, retry, target deferral, safe stop and human-intervention-required.

All fault levels and scenario distributions must be frozen before the confirmatory runs. Do not tune the test distribution after viewing final test outcomes.

### Independent ground truth

The simulator may record true geometry, robot state, collision events, fault injection onset/severity, minimum continuous clearance, task state and whether a recovery action was safe. These values are labels/outcomes only. They must not be passed to the planner, learned model or supervisory policy unless the same signal is explicitly modelled as an available sensor observation.

### Baselines

At minimum, compare under identical scene/fault draws:

1. Nominal planner without fault handling.
2. Planner with retry-only recovery.
3. Planner with reactive re-planning after a fault signal.
4. Supervisory state-machine recovery with safe retreat/stop/abort.
5. A justified sampling-based or optimization-based planner baseline (e.g., RRT-Connect/Bi-RRT and one stronger variant), using identical collision geometry and computation budget.

Do not compare a sophisticated policy against a weaker baseline with different sensing, map knowledge, robot limits or compute budgets.

### Required outcomes

- Collision incidence and collision severity/duration.
- Continuous minimum clearance and near-miss distribution.
- Unsafe-motion rate after injected fault.
- Fault-detection/containment latency.
- Correct safe-stop and safe-abort rate.
- Recovery success conditional on fault type/severity.
- Task completion and target deferral rates.
- Replanning count and recovery attempts.
- Path length, planning time and trajectory execution time.
- Constraint violations for velocity, acceleration, jerk and actuator limits.
- UNKNOWN/insufficient-observation rate.
- Statistical uncertainty across independent scenario groups.

Report safety and productivity separately. Do not hide a collision increase behind a higher task completion rate.

### Split and replication

Split by complete orchard layout/tree geometry and scenario group, not by individual waypoints. Hold out tree layouts, fault combinations and severity bands. Use independent seeds for generator and planner stochasticity; report per-seed and pooled estimates with group-aware confidence intervals. The exact seed count and scenario count must be set by a predeclared precision/power rationale before confirmatory execution.

### Ablations and negative controls

- Remove fault detection.
- Remove uncertainty/staleness checks.
- Remove safe-retreat/stop supervisor.
- Remove continuous swept-volume collision checking.
- Disable recovery and compare to retry-only.
- Permute fault labels or shift fault onset labels as negative controls.
- Inject a fault that is not observable to the robot; expected behavior must be safe abstention/stop, not oracle-perfect recovery.

## 7. Journal fit screen — preliminary only

Quartiles below are **SCImago SJR 2025**, not Clarivate JCR quartiles. Quartile varies by subject category. Final journal selection requires category-specific verification and a current guide-for-authors check immediately before submission.

| Paper | Candidate journal | SJR 2025 evidence | Fit / present blocker |
|---|---|---|---|
| C01 | Computers and Electronics in Agriculture | Q1 in listed agricultural/animal categories; SJR 2.165 | Strong agricultural AI fit, but the guide explicitly treats prototyping on existing datasets as preliminary and asks authors to collect a scientifically rigorous dataset under controlled conditions. Current synthetic-only work is not ready. |
| C01 | Smart Agricultural Technology | Q1 (2025) in Agricultural & Biological Sciences (misc.), AI and Computer Science (misc.); SJR 1.169 | Applied smart-agriculture fit; still needs meaningful agricultural application evidence, rights-cleared data and novelty. |
| C01 | Journal of Biosystems Engineering | Q2 (2025) in Agricultural & Biological Sciences (misc.); SJR 0.466 | Possible alternative after a rigorous agricultural engineering contribution is established; verify current article-type and scope fit. |
| C02 | Computers and Electronics in Agriculture | Q1 (2025); SJR 2.165 | Strong fit for agricultural perception/robotics, but current known-correspondence/fixed-calibration synthetic benchmark falls short of the journal's stated expectation for author-collected controlled datasets. |
| C02 | Biosystems Engineering | Q1 (2025); SJR 1.299 | Potential fit if the contribution advances sensing/geometry for agricultural systems and is supported by sufficiently rigorous data. |
| C02 | Journal of Biosystems Engineering | Q2 (2025); SJR 0.466 | Alternative only if the contribution and methods fit its engineering scope. |
| C03 / C02-S | Journal of Field Robotics | Q1 (2025) in Control and Systems Engineering; SJR 1.141 | Excellent subject fit, but its author instructions state simulation-only results are insufficient; field or appropriate analog experimental validation is necessary. A simulator-only C03 cannot be submission-ready here. |
| C03 / C02-S | Robotics and Autonomous Systems | Q1 (2025) in listed categories; SJR 1.436 | Candidate for a substantial robotics methods paper; verify the relevant category and whether the final evidence is sufficiently general and technically novel. |
| C03 / C02-S | Smart Agricultural Technology | Q1 (2025) in listed categories; SJR 1.169 | Candidate if the work is framed as a practical agricultural robotics/safety system and meets the journal's applied evidence expectations. |

No target is frozen. A journal being Q1 does not make a manuscript Q1 quality or guarantee acceptance. Do not choose a Q3 journal simply to avoid fixing scientific weaknesses.

## 8. Immediate work that is valid before H02/N01 pass

Allowed now:
- systematic literature search and full-text prior-art review;
- public dataset discovery and rights/provenance screening;
- manuscript section and citation audits;
- taxonomy and research-question review;
- independent protocol design and pre-registration draft;
- code/static audit and test-design preparation;
- journal scope/quartile/author-guideline research;
- cover-letter and submission-document templates with unresolved fields clearly marked.

Not allowed to claim as completed now:
- new C01/C02/C03 confirmatory experiments;
- new scientific acceptance or novelty clearance;
- external/physical validation;
- final Q1/Q2/Q3 journal selection without complete category and author-guideline verification;
- submission-ready status.

## 9. Current gate register

| Gate | Status | Evidence / reason |
|---|---|---|
| H02 scientific acceptance | HOLD | Ten-seed synthetic execution exists, but current workflow is not yet complete and independent scientific blockers remain. |
| N01 scientific acceptance | HOLD | Existing evidence is static feature-vector classification, not temporal episode reconstruction. |
| C01 existing synthetic benchmark | EXECUTED / SYNTHETIC ONLY | 6,000-image five-seed benchmark and evidence file exist; no real images or novelty clearance. |
| C01 novelty / journal readiness | HOLD | Taxonomy and sim-to-real gap unresolved; no systematic review or independent taxonomy validation. |
| C02 existing synthetic benchmark | EXECUTED / SYNTHETIC ONLY | Five-seed structured-projection results and uncertainty comparator exist; no physical camera/field evidence. |
| C02 novelty / journal readiness | HOLD | Strong multi-view localization and uncertainty prior art; current pipeline is a restricted geometry benchmark. |
| C03/C02-S implementation and experiments | NOT VERIFIED / NOT EXECUTED | No independent C03 evidence package found in inspected baseline. |
| C03/C02-S novelty | HOLD | Direct 2026 coconut digital-twin, IK/SAC and retry/recovery prior art; distinct contribution must be established. |
| Three-paper submission readiness | NOT READY | No paper passes all A–J completion gates. |

## 10. References verified in this prework screen

1. Suneetha, B. S. Rashmi, and H. M. Nandini. (2026). A Hybrid Deep–Texture Feature Fusion Framework for Coconut Maturity Classification Using MobileNetV2 and Local Binary Patterns. *Indian Journal of Science and Technology*, 19(38), 2639–2648. https://doi.org/10.17485/IJST/v19i38.1293
2. Hu, S., Sun, M., Zhao, C., and Xiong, Y. (2026). Calibration-enhanced multi-view RGB-D vision for robust recognition and 3D localization of strawberries under occlusions. *Computers and Electronics in Agriculture*, 241, 111221. https://doi.org/10.1016/j.compag.2025.111221
3. Zhao, K., Kang, C., Rogiers, S., Ghannoum, O., and Guo, Y. (2026). Adapting SAM3 for 3D fruit counting with cross-view contrastive learning and Hough voting. *Computers and Electronics in Agriculture*, 255, 112325. https://doi.org/10.1016/j.compag.2026.112325
4. Liu, Z., Abeyrathna, R. M. R. D., Sampurno, R. M., Nakaguchi, V. M., and Ahamed, T. (2025). A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting. *Computers and Electronics in Agriculture*, 237, 110634. https://doi.org/10.1016/j.compag.2025.110634
5. Liu, Z., Sampurno, R. M., Abeyrathna, R. M. R. D., Nakaguchi, V. M., and Ahamed, T. (2024). Development of a Collision-Free Path Planning Method for a 6-DoF Orchard Harvesting Manipulator Using RGB-D Camera and Bi-RRT Algorithm. *Sensors*, 24(24), 8113. https://doi.org/10.3390/s24248113
6. Thimmaiah, P., and Poobalasubramanian, M. (2026). A Hybrid Digital-Twin Framework Integrating Kinematics-Aware Control and Reinforcement Learning-Based Fine-Motion Refinement for Autonomous Coconut Harvesting. *Journal of Field Robotics*, Early View, 1–37. https://doi.org/10.1002/rob.70385
7. Wu, Y., Tian, Z., and Ma, W. (2026). Research Status and Challenges of Robot Arms and Motion Path Planning for Ground-Based Fruit and Vegetable Harvesting Robots. *Agronomy*, 16(19), 1915. https://doi.org/10.3390/agronomy16191915
8. Ma, P., Zhu, A., Chen, Y., Tu, Y., Mao, H., Song, J., Wang, X., Su, S., Li, D., and Dong, X. (2024). Multi objective motion planning of fruit harvesting manipulator based on improved BIT* algorithm. *Computers and Electronics in Agriculture*, 224, 109567. https://doi.org/10.1016/j.compag.2024.109567
9. Lin, G., Zhu, L., Li, J., Zou, X., and Tang, Y. (2021). Collision-free path planning for a guava-harvesting robot based on recurrent deep reinforcement learning. *Computers and Electronics in Agriculture*, 188, 106350. https://doi.org/10.1016/j.compag.2021.106350

