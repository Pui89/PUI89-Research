# Paper 02 — Coconut-bunch 3D localization and robotic reachability

**Status: Public research draft. Implementation and experiments are not yet verified.**

## Title
**Thai:** การสร้างข้อมูลอ้างอิงสามมิติสำหรับการระบุตำแหน่งทะลายมะพร้าวและการประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว

**English:** Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment

## Structured abstract draft
**Background:** Robotic harvesting requires more than image detection: 3D position, orientation, uncertainty, and relationship to the robot workspace must be represented consistently.

**Objective:** Propose a deterministic synthetic-orchard framework for generating 3D ground truth for coconut-bunch localization and evaluating geometric reachability.

**Methods:** Parameterized orchard scenes will define tree, trunk, frond, bunch, fruit, and robot geometry. Ground-truth poses will be generated from scene-graph transforms and checked independently. Reachability will be evaluated against a documented robot kinematic model, joint limits, collision geometry, and safety margins.

**Evaluation:** Planned measures include 3D position/orientation error, detection/localization metrics where applicable, reachable-target classification, false-reachable rate, collision-check consistency, and sensitivity to occlusion and scene perturbations.

**Contribution sought:** A reproducible method for simulator-grounded 3D labels and a transparent geometric reachability benchmark. No robot capability or field performance is claimed.

## Research questions
1. Can a scene graph produce deterministic 3D bunch pose labels in a declared world coordinate frame?
2. Can transform chains be independently checked across world, tree, bunch, camera, and robot-base frames?
3. How accurately can candidate perception methods recover bunch pose under held-out orchard geometry and occlusion?
4. How reliably can a kinematic/collision-aware evaluator distinguish reachable from unreachable targets for a specified robot model?

## Scene and coordinate specification
Version the world-frame convention, handedness, units, transform composition order, and frames for tree, trunk, canopy, bunch, fruit, camera, robot base, tool, and end effector. Record mesh units, origin, scale, geometry provenance, robot kinematic chain, joint limits, collision geometry, uncertainty representation, and safety margins. Every label must include its frame ID and transform provenance.

## Deterministic ground-truth generation
Generate bunch center, pose, extent, and constituent fruit geometry from scene parameters and transforms. Store source transform chains and machine-checkable records. Validate transform round trips, units, handedness, bounding boxes, mesh consistency, seed reproducibility, and independent recomputation. Use UNKNOWN or invalid-state handling where appropriate. The rendered image is not the source of 3D truth.

## Localization and reachability evaluation
For localization, report 3D translation error, orientation error, detection precision/recall, success within predeclared tolerances, and performance by occlusion, distance, scale, and viewpoint. Use scene/tree-held-out splits.

For reachability, evaluate inverse-kinematic feasibility under joint limits, tool-pose constraints, collision clearance, and declared safety margins. Report reachable-target recall, false-reachable and false-unreachable rates, minimum clearance, and computation time. Geometric reachability is not equivalent to operational safety or harvest success.

Robustness tests should vary tree spacing, trunk geometry, bunch location, canopy obstruction, robot-base placement, sensor pose, and model uncertainty, including boundary cases near joint limits and collision surfaces.

## Reproducibility and limitations
Release scene schemas, coordinate definitions, geometry metadata, robot configuration, deterministic generator, validation scripts, test vectors, split manifests, logs, and hashes when available. Synthetic geometry does not establish real-orchard distributions, physical robot accuracy, boom structural safety, or field harvesting success. Conclusions apply only to the specified model and modeled environment.

## Results
**Not yet available.** No localization errors, reachable-target rates, collision-clearance results, or statistical comparisons are claimed.

## Conclusion
To be completed after deterministic implementation, independent geometry checks, and preregistered evaluation.

## References
To be completed after a documented literature search and full-text appraisal. No references are fabricated in this draft.
