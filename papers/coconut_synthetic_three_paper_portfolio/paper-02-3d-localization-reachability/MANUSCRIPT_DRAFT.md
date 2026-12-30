# Paper 02 — Coconut-bunch 3D localization and robotic reachability

**Document type:** Expanded manuscript protocol / draft  
**Evidence status:** PROPOSED. No implemented robot model, localization benchmark, reachability run, or physical validation is claimed.  
**Canonical anchor:** C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction.  
**Approved extension:** C02-R geometric reachability, authorized by Founder scope amendment dated 30 December 2026; not a new topic ID.

## Title

**Thai:** การสร้างข้อมูลอ้างอิงสามมิติสำหรับการระบุตำแหน่งทะลายมะพร้าวและการประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว

**English:** Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment

## Abstract

**Background:** Robotic harvesting requires target pose estimation in three dimensions. A localization result alone does not establish whether a specified robot can reach the target while respecting joint limits and collision constraints.

**Objective:** Specify a deterministic synthetic-orchard framework for 3D coconut-bunch ground truth and a separately evaluated, robot-model-specific geometric reachability study.

**Methods:** Parameterized orchard scenes will define tree, trunk, canopy, bunch, fruit, camera and robot geometry. Target poses will be generated from known scene-graph transforms. Independent transform checks will verify units, handedness and frame composition. A declared robot model will evaluate inverse-kinematic feasibility, tool-pose constraints, joint limits and collision clearance.

**Evaluation:** Planned measures include 3D translation/orientation error, reprojection error, uncertainty coverage, false-reachable rate, false-unreachable rate, minimum clearance, joint-limit margin and solver failure rate across held-out scenes and boundary cases.

**Results:** Not available. No geometry benchmark or reachability experiment is claimed as executed.

**Conclusion:** The proposed protocol separates localization evidence from reachability evidence. Conclusions will apply only to the declared synthetic scenes and robot model.

## Keywords

Coconut bunch; 3D localization; geometric reconstruction; synthetic orchard; automatic ground truth; robot kinematics; reachability; collision checking.

## 1. Introduction

A harvesting robot must estimate target geometry and determine whether its tool can approach a target within the robot's kinematic and geometric limits. Two distinct questions are involved: where is the target, and can this particular robot reach it? They require separate ground truth and separate metrics.

This study defines a simulator-grounded workflow that creates target poses from known scene transforms and evaluates reachability for a fully declared robot model. It does not claim that geometric feasibility implies successful cutting, structural adequacy, actuator capability or safe operation.

## 2. Literature review and research gap

The review must cover: (i) 3D localization of fruit and crop targets; (ii) orchard mapping and occlusion-aware perception; (iii) camera calibration, coordinate transforms and uncertainty propagation; (iv) robotic harvesting manipulators and workspace analysis; (v) inverse kinematics and collision-aware motion planning; and (vi) simulator-grounded geometric benchmarks.

**Search protocol:** search scholarly databases and publisher sources using combinations of “coconut bunch 3D localization”, “orchard fruit 3D detection”, “agricultural robot localization”, “robotic harvesting reachability”, “manipulator workspace collision checking”, “synthetic orchard ground truth”, and “camera coordinate transform uncertainty”. Record exact queries, dates, screening decisions, full-text access and claim-level comparison.

**Research gap status:** NOT ESTABLISHED. A potential contribution is the traceable coupling of deterministic 3D bunch-pose labels with an independently specified reachability evaluator. Novelty requires comparison with the closest existing orchard-robotics and manipulator-workspace methods.

## 3. Objectives and research questions

1. Generate deterministic bunch pose, extent and constituent geometry in a declared world frame.
2. Verify transform chains independently across world, tree, bunch, camera and robot-base frames.
3. Evaluate localization under held-out orchard geometry, viewpoint and occlusion.
4. Evaluate model-specific reachability with explicit joint, tool-pose and collision constraints.
5. Quantify false-reachable outcomes and sensitivity near workspace boundaries.

## 4. Materials and methods

### 4.1 Study design and scene model

Create parameterized orchard scenes with tree spacing, trunk geometry, fronds/canopy, bunch position, bunch orientation and fruit geometry. Define scene distributions and held-out scene families before evaluation. Record mesh units, origin, scale, geometry source, transforms and configuration hashes.

### 4.2 Coordinate frames and conventions

Declare a right- or left-handed convention, axis directions, unit system, transform notation and composition order. Define world, orchard, tree, trunk, bunch, fruit, camera, robot-base, link, tool and end-effector frames. Record camera intrinsics/extrinsics and calibration assumptions. Validate transform round trips and independent recomputation with known test vectors.

### 4.3 Deterministic 3D ground truth

Generate bunch center, orientation, extent, mesh and constituent fruit poses from scene-graph transforms. Each record must include target ID, source transform chain, frame ID, units, geometry reference, camera pose, visibility/occlusion state, uncertainty assumptions, seed, generator version and hashes. Rendered RGB is not the source of 3D truth. Fully unobservable targets must be UNKNOWN rather than assigned an invented pose.

### 4.4 Localization methods and baselines

Define geometric baselines such as calibrated depth centroid, point-cloud clustering or multi-view triangulation when the required sensors are modeled. Learned detectors/segmenters may be included only after license, provenance and origin checks. Keep detection/localization evaluation separate from reachability evaluation.

### 4.5 Robot model for C02-R

Specify robot-base pose, link geometry, joint types, kinematic parameters, joint limits, velocity/acceleration constraints if modeled, tool geometry, approach orientation, target grasp/cut pose, collision objects and clearance threshold. State whether the model is planar/spatial and whether the solver is analytic or numerical. A result is valid only for this declared model.

### 4.6 Reachability and collision evaluation

For each target, enumerate allowed tool approach poses. Solve inverse kinematics under joint limits; then check robot links and tool against orchard and self-collision geometry. Use a declared collision method and tolerance. Report solver failures, invalid inputs and indeterminate cases separately. Boundary tests must include targets near joint limits, obstacles and clearance thresholds. A false-reachable classification is a critical error and must be explicitly measured.

### 4.7 Equipment, computer and software

No robot hardware or experiment equipment is claimed as used. Record actual:
- Computer make/model, CPU, RAM, GPU/VRAM, OS, drivers and storage.
- CAD/mesh authoring software, simulator/renderer, kinematics and collision libraries, Python/runtime and exact package versions.
- Coordinate-frame/calibration tools and any physical metrology instruments only if used.
- Robot-model source, license, provenance, configuration version and SHA-256.
- Seeds, worker settings, run time, solver tolerance and hardware utilization.

Use only zero-cost, rights-cleared software and non-China-origin technology dependencies under PUI89 rules. Do not list software as “used” until an execution log proves it.

### 4.8 Evaluation metrics

**Localization:** 3D translation MAE/RMSE, orientation error, reprojection error, detection precision/recall where relevant, success within predeclared tolerances, uncertainty coverage and error stratified by range/occlusion/viewpoint.

**Reachability:** false-reachable rate, false-unreachable rate, reachable-target recall, solver convergence/failure, minimum collision clearance, joint-limit margin, tool-pose residual and computation time. Report UNKNOWN/indeterminate coverage and all invalid cases.

### 4.9 Statistical analysis

Use scene/tree-held-out splits and independent seeds. Predefine paired comparisons and confidence intervals. Treat targets within a scene as clustered observations where appropriate. Report sensitivity to geometry perturbation, calibration error and pose uncertainty. Do not count multiple frames of one target as independent trials.

## 5. Experimental results

**Status: NOT RUN / NOT AVAILABLE.** Required outputs include scene inventory; transform-validation report; localization metrics by condition; reachability confusion matrix; false-reachable case review; clearance distributions; solver-failure analysis; and uncertainty intervals. Every result must link to a robot configuration, scene, seed and raw output. No sample counts or metric values are fabricated here.

## 6. Figures and tables

Planned figures:
1. Synthetic orchard scene with tree, bunch, camera and robot coordinate frames.
2. Coordinate-transform graph and example transform chain.
3. Target-pose ground-truth generation and independent validation workflow.
4. Robot workspace and reachable/unreachable target examples for the declared model.
5. Collision-clearance and reachability performance plots generated from test outputs.

Planned tables: frame conventions; scene parameters; robot model and joint limits; software/hardware environment; localization results; reachability outcomes; false-reachable failure cases. Any illustrative geometry must be marked “conceptual” until generated by the versioned model.

## 7. Discussion

Interpret localization and reachability separately. Low pose error does not guarantee a reachable target, and a reachable pose does not guarantee a collision-free path or safe harvest operation. Discuss frame/calibration errors, mesh fidelity, uncertainty propagation, solver dependence, collision tolerances and the effect of robot-base placement. Restrict conclusions to the tested model and parameter envelope.

## 8. Limitations

Synthetic orchard geometry may not capture real canopy complexity, flexible fronds, wind, fruit motion, soil variation or manufacturing tolerances. A kinematic model does not prove structural strength, actuator torque, braking, stability, tool performance or safe operation. Physical robot trials and independently measured references would be required for those claims.

## 9. Conclusion

**Pending implementation and experiments.** The intended contribution is a reproducible 3D ground-truth protocol plus a separately evaluated reachability method for a declared robot model. Final claims require independent geometry checks, locked evaluation and full reporting of false-reachable cases.

## 10. Declarations

Authors/affiliations, contributions, funding, conflicts, permissions, data/code availability and acknowledgements must be completed from verified facts and author approval. No author identity or institutional affiliation is assumed in this draft.

## 11. References

**Pending source-level literature review.** Include only verified papers, standards and technical references with DOI/URL and claim-level appraisal. No references are fabricated.

## 12. Supplementary materials

Planned: scene schema; coordinate-frame specification; transform test vectors; robot model and kinematic parameters; collision geometry; solver configuration; split manifests; environment lockfile; raw logs; metric scripts; failure cases; and SHA-256 manifests.
