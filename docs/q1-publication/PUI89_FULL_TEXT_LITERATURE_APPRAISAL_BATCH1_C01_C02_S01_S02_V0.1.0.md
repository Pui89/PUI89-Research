# PUI89 Full-Text Literature Appraisal — Batch 1 (C01, C02, S01, S02)

**Version:** 0.1.0  
**Review date:** 2026-12-18  
**Status:** Focused full-text appraisal of accessible open papers; not a systematic review and not a novelty confirmation.  
**Coverage:** Coconut Harvest AI (C01, C02) and PUI89 Sentinel (S01, S02).

## 1. Review method and evidence boundaries

This batch reads the accessible full text of the publisher-hosted open-access articles listed below, including methods, data/ground-truth construction, evaluation and limitations where exposed by the publisher page. It also records papers for which only abstracts, metadata or institutional records were accessible. An abstract-only record is never described as full-text reviewed.

Search and appraisal are claim-led: each PUI89 claim is compared with the nearest prior art, then narrowed to a falsifiable contribution. This is a focused collision audit, not a PRISMA systematic review: no claim of exhaustive database coverage, duplicate screening by two reviewers, or complete citation snowballing is made.

### PUI89 research constraints applied

- No human annotation, manual correction or pseudo-labels.
- Allowed operational ground truth only: synthetic scene geometry, simulator state, physics, direct sensor measurements, calibrated geometry, deterministic versioned rules and traceable metadata.
- AI predictions cannot become ground truth. Unsupported evidence is UNKNOWN / ABSTAIN.
- Keep synthetic, simulated and physical evidence in separate strata.
- No China-origin/China-controlled models, weights, hardware, sensors, compute, cloud or platform dependencies. Publications may be studied as literature; this does not approve their datasets, software, hardware or model artifacts for PUI89 use.
- Zero-cost sources and execution only; no paid access, permission requests, Actions, merges or deployments.
- Commercial AI-training rights, provenance, privacy and SHA-256 are assessed at the individual asset/file level before data use.

## 2. Executive result

| Topic | Closest collision found | Preliminary decision | What must change to defend a contribution |
|---|---|---|---|
| C01 — Automatic Coconut Appearance-Stage Classification | Coconut maturity-stage recognition already studied; appearance categories and coconut maturity are not interchangeable | **HOLD / narrow scope** | Restrict claims to four operationally defined visible appearance groups; prove repeatable synthetic geometry/appearance labels and cross-render/domain robustness. Do not claim biological maturity or harvest readiness. |
| C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization | Coconut-cluster detection under leaf occlusion and fruit 3-D localization are established | **HOLD / narrow scope** | Move beyond detection: quantify target-position uncertainty, sensor/geometry consistency, occlusion-conditioned abstention and collision-clearance risk for a ground-based articulated harvester. |
| S01 — Terrain Perception and Uncertainty-Aware Traversability Assessment for a Quadruped Inspection Robot | Synthetic-ground-truth traversability, self-supervision, domain adaptation and quadruped terrain intelligence already exist | **HOLD / major collision** | Do not claim synthetic automatic labels or traversability prediction alone as novelty. Focus on quadruped-specific physical feasibility, uncertainty calibration and conservative decision quality under sensor degradation and terrain shifts. |
| S02 — Balance-Loss Prediction and Recovery-State Assessment for a Quadruped Inspection Robot | Quadruped balance control, fall prediction, fall control and recovery already exist | **HOLD / major collision** | Avoid generic fall prediction/recovery claims. Define an independently measurable, sensor/physics-derived pre-failure state taxonomy and evaluate prediction lead time, false alarms, recovery outcome and residual stability under controlled disturbances. |

No topic is confirmed novel. These decisions are literature-risk assessments, not acceptance predictions.

## 3. C01 — Automatic Coconut Appearance-Stage Classification

### 3.1 Closest prior art

**Parvathi & Tamil Selvi (2021), “Detection of maturity stages of coconuts in complex background using Faster R-CNN model,” Biosystems Engineering 202, 119–132.** DOI: https://doi.org/10.1016/j.biosystemseng.2020.12.002

The publisher/search record reports two coconut maturity stages (tender and mature bunches), real farm images, augmentation and a Faster R-CNN/ResNet-50 detector. The reported detection score is 99% in the accessible record. The full publisher text was not openly available in this review; therefore its detailed split design, label protocol, statistical uncertainty and exact score definition remain **NOT APPRAISED IN FULL TEXT**.

**Divyanth et al. (2022), “Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting,” Foods 11(23), 3903.** DOI: https://doi.org/10.3390/foods11233903

Full publisher text was accessible. The study defines two classes by occlusion (non-occluded and leaf-occluded), uses a commercial plantation image collection and manually annotated bounding boxes, and reports 900 manually acquired/augmented images. It uses an attention-guided Faster R-CNN; reported test mAP is 0.886 and weighted mIoU is 0.827, with per-class AP values reported in the paper. This is direct evidence that coconut visual classification/detection and occlusion-aware categorization are already established. Its human bounding-box annotation is not compatible with PUI89's no-human-annotation policy, but the scientific collision remains relevant.

**Shi et al. (2025), “Advances in Object Detection and Localization Techniques for Fruit Harvesting Robots,” Agronomy 15(1), 145.** DOI: https://doi.org/10.3390/agronomy15010145

Full review text was accessible. It surveys roughly 120 works on fruit detection and 3-D localization, describes RGB/RGB-D/LiDAR methods, and identifies dataset scarcity, occlusion, lighting, generalization, localization error and real-time constraints. It explicitly cites the 2021 coconut maturity-stage study and 2022 coconut cluster occlusion study. It is a broad review, not a coconut-specific new benchmark.

### 3.2 What is already known

- Coconut maturity-stage detection is not a new task.
- Coconut cluster detection under leaf occlusion is not a new task.
- Fruit detection, segmentation, RGB-D localization and LiDAR-assisted 3-D positioning are established harvesting-robot methods.
- A change of detector, backbone, attention block or number of visible classes is not, by itself, a defensible research novelty.
- A visual appearance class must not be equated with biological maturity or harvest readiness without independent biological reference measurements.

### 3.3 Defensible PUI89 scope

Keep the approved title: **Automatic Coconut Appearance-Stage Classification**. Define the four groups as operational visual appearance bands, not maturity labels. Specify measurable attributes (e.g., visible colour distribution, shape/geometry and surface appearance) and the deterministic/synthetic rule that assigns each sample. If a group boundary cannot be determined from available measurements, assign UNKNOWN.

Potential contribution to test—not yet established:

1. A deterministic, versioned appearance taxonomy that is reproducible from controlled synthetic scene parameters.
2. A synthetic ground-truth generation and quality-audit pipeline that keeps appearance labels separate from biological maturity.
3. Robustness analysis across illumination, viewpoint, occlusion, rendering conditions and background variation.
4. Calibration/abstention analysis for ambiguous or out-of-distribution appearances.

### 3.4 Required falsification tests

- Compare the proposed four-band taxonomy against simpler colour/geometry thresholds and standard image-classification baselines.
- Change lighting, camera white balance, exposure, viewpoint, background, occlusion and material parameters independently.
- Test whether the same physical appearance parameters produce consistent labels across renderer seeds and scene configurations.
- Measure class-wise precision/recall/F1, macro-F1, balanced accuracy, calibration error, selective risk/coverage and UNKNOWN rate.
- Perform leave-one-render-condition-out and leave-one-scene-family-out evaluation; never split near-duplicate renders across train/test.
- Demonstrate that no output is interpreted as biological maturity or harvest readiness.

### 3.5 Decision

**HOLD.** The broad coconut classification/maturity concept overlaps existing work. Continue only with the narrow four-group appearance task and synthetic deterministic ground truth. Novelty depends on showing that the protocol, evidence quality and robustness analysis add something not already present in coconut maturity/occlusion detection studies.

## 4. C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization

### 4.1 Closest prior art

**Divyanth et al. (2022), Foods 11(23), 3903.** DOI: https://doi.org/10.3390/foods11233903

Full text confirms coconut cluster detection with explicit non-occluded/leaf-occluded classes and a robotic-harvesting motivation. The authors state that detection can support harvest strategy and cutting-position localization, but their reported experiment is detection/occlusion classification rather than a complete independently validated 3-D robotic localization and safe-reach pipeline.

**Shi et al. (2025), Agronomy 15(1), 145.** DOI: https://doi.org/10.3390/agronomy15010145

Full text reviews 3-D fruit localization with RGB-D, laser ranging, terrestrial laser scanning, RGB/SLAM/LiDAR combinations and reports examples of millimetre-scale positioning errors in specific fruit systems. These are not directly transferable performance claims for coconut clusters or PUI89's machine geometry.

**Parvathi & Tamil Selvi (2021), Biosystems Engineering 202, 119–132.** DOI: https://doi.org/10.1016/j.biosystemseng.2020.12.002

The accessible publisher record establishes existing coconut maturity detection, but the complete paper was not available for full-text appraisal.

### 4.2 What is already known

- Coconut cluster detection and occlusion classification have already been demonstrated.
- 3-D fruit localization with depth cameras, LiDAR and camera-pose estimation is established in harvesting robotics.
- The phrase “uncertainty-aware localization” is not novel without a clearly differentiated uncertainty model, independent reference, decision use and comparative evidence.
- Detection accuracy does not establish accurate range, world-coordinate localization, collision-free reachability or successful harvesting.

### 4.3 Defensible PUI89 scope

Narrow C02 to **evidence-grounded target localization and safe-reach assessment for a ground-based articulated coconut harvester**. Distinguish these outputs:

1. image-space target detection;
2. range estimate;
3. world-frame target position;
4. uncertainty/covariance and sensor-consistency status;
5. occlusion and visibility status;
6. manipulator reachability and collision-clearance status;
7. action state: PROCEED / HOLD / ABSTAIN.

The potential contribution is the integrated, auditable transformation from a detected coconut cluster to a physically reachable target decision, with explicit uncertainty and safe abstention—not a new detector alone.

### 4.4 Ground truth and experiments

- Synthetic scene geometry and simulator object transforms provide exact target position, surface geometry, occlusion and collision clearance for simulation-only experiments.
- Calibrated camera/robot transforms and direct range measurements may be used only after independent calibration and sensor integrity checks.
- Never use model predictions as the target-position ground truth.
- Report 3-D position error by axis and distance, orientation error where relevant, uncertainty calibration/coverage, occlusion-stratified performance, false-safe reach decisions, abstention rate, collision/clearance violations and end-to-end latency.
- Test viewpoint, illumination, foliage occlusion, cluster density, range, camera calibration drift, sensor dropout and geometry perturbations.
- Keep simulated reachability separate from any future physical arm test.

### 4.5 Decision

**HOLD.** Detection and fruit localization are established. A narrower integrated uncertainty-to-reachability protocol may be worth testing, but it is not yet demonstrated to be novel. The study must include a strong baseline and falsification tests showing the value of uncertainty-aware abstention and geometric reachability checks.

## 5. S01 — Terrain Perception and Uncertainty-Aware Traversability Assessment for a Quadruped Inspection Robot

### 5.1 Closest prior art — full-text reviewed

**Vecchio et al. (2024), “Terrain traversability prediction through self-supervised learning and unsupervised domain adaptation on synthetic data,” Autonomous Robots 48, article 4.** DOI: https://doi.org/10.1007/s10514-024-10158-4

Full publisher text was accessible and inspected across introduction, related work, model, synthetic data, training and evaluation sections.

Key details:
- It predicts traversability from RGB images as regression over vertical image bands.
- It combines synthetic supervised training, self-supervised feature learning and unsupervised domain adaptation to real unlabelled images.
- The synthetic data are generated in MIDGARD; engine-generated labels use object flags, simulated rays/collisions and a robot-specific slope threshold.
- The paper describes 2,271 automatically annotated RGB frames from a 3,600 m² synthetic meadow scene.
- Its label logic marks obstacles such as rocks, trees and branches as non-traversable and applies a slope threshold of 25° in its experiments.
- It includes simulated and on-field navigation evaluation and explicitly penalizes over-optimistic traversability estimates because these can cause collisions or overturning.

This is a very close collision with PUI89's proposed synthetic automatic ground truth and traversability assessment. The contribution cannot be “automatic synthetic labels for terrain traversability” or “synthetic-to-real traversability prediction” alone.

**Wellhausen et al. (2021), “Rough Terrain Navigation for Legged Robots using Reachability Planning and Template Learning.”** ETH Research Collection, open accepted manuscript. Full-text file is listed as open access, but its rights metadata states “In Copyright — Non-Commercial Use Permitted.” It may be studied as literature, but the paper's code/data/artifacts are not automatically eligible for commercial PUI89 reuse.

The record describes reachability-based planning for legged robots, using reachability and body volumes to represent robot morphology and environmental contact constraints. This reinforces that legged-robot-specific geometric feasibility is established.

**Muhamad, Kim & Park (2024), “Robust Traversability Prediction Using Multiple Costs for Quadruped Robot in Random Terrains,” IEEE Access 12, 32507–32517.** DOI: https://doi.org/10.1109/ACCESS.2024.3371579

The accessible record indicates multi-cost traversability prediction for quadruped robots. Full-text appraisal remains pending; this is a high-priority collision record.

### 5.2 What is already known

- Synthetic scene labels for traversability using geometry, collision rays and slope constraints are established.
- Self-supervised learning and synthetic-to-real domain adaptation for traversability are established.
- Conservative loss functions that penalize overestimating traversability have been published.
- Legged-robot reachability and body-clearance constraints are established.
- Quadruped traversability prediction using multiple terrain costs has been reported.

### 5.3 Defensible PUI89 scope

Do not claim generic traversability prediction, synthetic ground-truth generation, domain adaptation or quadruped reachability as new.

Potential narrower contribution: **uncertainty-calibrated, quadruped-specific physical-feasibility assessment under degraded sensing**, where the model must distinguish:
- geometric traversability;
- foothold/support feasibility;
- body-clearance feasibility;
- slope/step/roughness constraints;
- friction or contact uncertainty (only if supported by valid simulator physics or direct measurements);
- unknown or unobserved terrain.

A robot-specific decision should return PROCEED / HOLD / DEGRADED / STOP with the evidence and uncertainty that triggered it. The decision protocol itself is only a hypothesis until compared against strong baselines.

### 5.4 Required falsification tests

- Compare geometry-only, multi-cost, reachability-only and proposed uncertainty-aware methods.
- Test rocks, gravel, loose soil, vegetation, steps, slopes, narrow footholds, wet/low-friction surfaces and uneven man-made surfaces as separate condition families.
- Apply sensor dropout, depth noise, LiDAR sparsity, camera blur, calibration drift and partial occlusion.
- Evaluate false-safe rate, false-stop rate, traversability calibration, Brier score or suitable regression calibration, risk-coverage, worst-condition performance, clearance margin and contact/support constraint violations.
- Use held-out terrain families and simulator seeds; prevent scene-template leakage.
- Use exact simulator geometry and physics state as synthetic ground truth; do not treat model estimates or pseudo-labels as truth.
- Separate any future physical robot trial from simulation metrics.

### 5.5 Decision

**HOLD / major collision.** This is the strongest collision found in this batch. Continue only if PUI89 can demonstrate a quadruped-specific and independently testable advance beyond synthetic traversability, domain adaptation, multiple terrain costs and reachability planning.

## 6. S02 — Balance-Loss Prediction and Recovery-State Assessment for a Quadruped Inspection Robot

### 6.1 Closest prior art

**Sun et al. (2022), “Balance Control of a Quadruped Robot Based on Foot Fall Adjustment,” Applied Sciences 12(5), 2521.** DOI: https://doi.org/10.3390/app12052521

Full publisher text was accessible. The method uses trunk pitch/roll feedback, predicts foot positions, adjusts touchdown locations and uses diagonal-leg landing-time differences/flight rate to improve dynamic balance. The reported validation is simulation-based. This directly overlaps generic posture-based balance correction and touchdown adjustment.

**Sun et al. (2024), “Fall prediction, control, and recovery of quadruped robots,” ISA Transactions 151, 86–102.** DOI: https://doi.org/10.1016/j.isatra.2024.05.039

Publisher full text was not openly accessible in this review. The publisher and institutional records describe fall prediction, a fall controller/contact-sequence generation and reinforcement-learning-based recovery. The institutional record reports up to 95% fall-prediction accuracy approximately 395 ms in advance and a recovery framework. These numbers are recorded as publisher/institutional metadata, not independently reproduced or fully appraised here.

**Xiao et al. (2025), “Learning stable bipedal locomotion skills for quadrupedal robots on challenging terrains with automatic fall recovery,” npj Robotics 3, article 22.** DOI: https://doi.org/10.1038/s44182-025-00043-2

Open-access record found, but full article retrieval was not completed in this batch. This is another close collision for automatic recovery and challenging-terrain locomotion.

### 6.2 What is already known

- Posture-feedback balance control and foot-placement adjustment are established.
- Fall prediction, fall-control switching and learned recovery have been published.
- Automatic fall recovery on challenging terrain is an active research direction.
- “Predict a fall and recover” is not a defensible novelty statement by itself.

### 6.3 Defensible PUI89 scope

Narrow S02 to **sensor/physics-grounded balance-loss state estimation and recovery-quality assessment** rather than generic fall detection or recovery control.

Define explicit state labels from simulator/robot state, for example:
- STABLE;
- DISTURBED_BUT_RECOVERABLE;
- SUPPORT_MARGIN_CRITICAL;
- BALANCE_LOSS_IMMINENT;
- FALLING;
- CONTACT/IMPACT;
- RECOVERY_IN_PROGRESS;
- RECOVERED;
- RECOVERY_FAILED;
- UNKNOWN.

Each state must have deterministic, versioned thresholds or physics-derived criteria. These are operational engineering states, not clinical or biological labels. If the available sensor/physics state cannot support a label, output UNKNOWN.

### 6.4 Required falsification tests

- Compare posture-threshold, contact/force/IMU feature, model-based stability and learned sequence baselines.
- Evaluate prediction lead time, event precision/recall, false alarms per operating hour, missed falls, state-transition delay and UNKNOWN/abstention rate.
- Measure recovery success, time-to-stable, impact/contact severity, residual body oscillation and post-recovery locomotion quality.
- Apply controlled pushes, slip events, foothold loss, slope changes, uneven support, sensor delay/dropout and actuator saturation in simulation.
- Use simulator ground-truth state and force/contact variables as labels; preserve a separate held-out evaluation record.
- Do not claim physical safety or real-world fall prevention from simulation alone.

### 6.5 Decision

**HOLD / major collision.** Generic fall prediction and recovery are already published. Continue only if PUI89 can establish a new state-assessment/evaluation protocol, a meaningful sensor/physics-grounded early-warning advantage or a reproducible recovery-quality metric that survives comparison against published baselines.

## 7. Cross-topic conclusions and action list

1. **C01:** freeze the four visible appearance groups and the deterministic definition; explicitly remove biological maturity/harvest-readiness claims.
2. **C02:** write the target-to-world-frame-to-reachability uncertainty chain; detection alone is insufficient.
3. **S01:** rewrite the novelty hypothesis after comparing against Vecchio et al. (2024), quadruped multi-cost traversability and reachability planning.
4. **S02:** rewrite the novelty hypothesis after full-text access to Sun et al. (2024) and Xiao et al. (2025), if accessible without payment; do not request access or contact authors.
5. For every topic, create a claim-to-source table and a falsification matrix before selecting a model.
6. Only use a source's dataset/code/weights after separate file-level rights, origin/control, privacy, provenance and SHA-256 screening. Literature access does not confer reuse rights.
7. Do not start model training or claim validation until the approved data and independent evaluation references pass the existing PUI89 gates.

## 8. Bibliography and access status

1. Parvathi, S. & Tamil Selvi, S. (2021). Detection of maturity stages of coconuts in complex background using Faster R-CNN model. *Biosystems Engineering*, 202, 119–132. https://doi.org/10.1016/j.biosystemseng.2020.12.002 — **publisher abstract/record only; full text not appraised**.
2. Divyanth, L.G. et al. (2022). Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting. *Foods*, 11(23), 3903. https://doi.org/10.3390/foods11233903 — **full publisher text appraised**.
3. Shi, X. et al. (2025). Advances in Object Detection and Localization Techniques for Fruit Harvesting Robots. *Agronomy*, 15(1), 145. https://doi.org/10.3390/agronomy15010145 — **full publisher review text appraised**.
4. Vecchio, G. et al. (2024). Terrain traversability prediction through self-supervised learning and unsupervised domain adaptation on synthetic data. *Autonomous Robots*, 48, article 4. https://doi.org/10.1007/s10514-024-10158-4 — **full publisher text appraised**.
5. Wellhausen, L. et al. (2021). Rough Terrain Navigation for Legged Robots using Reachability Planning and Template Learning. ETH Research Collection — **repository record and abstract inspected; full accepted manuscript not yet appraised in this batch; rights metadata says non-commercial use permitted**.
6. Muhamad, F., Kim, J.-S. & Park, J.-H. (2024). Robust Traversability Prediction Using Multiple Costs for Quadruped Robot in Random Terrains. *IEEE Access*, 12, 32507–32517. https://doi.org/10.1109/ACCESS.2024.3371579 — **record/abstract inspected; full text not appraised**.
7. Sun, W. et al. (2022). Balance Control of a Quadruped Robot Based on Foot Fall Adjustment. *Applied Sciences*, 12(5), 2521. https://doi.org/10.3390/app12052521 — **full publisher text appraised**.
8. Sun, H. et al. (2024). Fall prediction, control, and recovery of quadruped robots. *ISA Transactions*, 151, 86–102. https://doi.org/10.1016/j.isatra.2024.05.039 — **publisher abstract and institutional metadata inspected; full text not appraised**.
9. Xiao, E. et al. (2025). Learning stable bipedal locomotion skills for quadrupedal robots on challenging terrains with automatic fall recovery. *npj Robotics*, 3, article 22. https://doi.org/10.1038/s44182-025-00043-2 — **open-access record found; full text not appraised in this batch**.

## 9. Review completion record

| Review item | Status |
|---|---|
| Four topic scopes checked against closest prior art | Implemented |
| Publisher full text read | Divyanth 2022; Shi 2025; Vecchio 2024; Sun 2022 |
| Abstract/metadata-only records explicitly marked | Parvathi 2021; Sun 2024; Xiao 2025; Muhamad 2024 |
| Dataset/software rights approval | NOT PERFORMED |
| Systematic-review protocol / exhaustive search | NOT PERFORMED |
| Independent second reviewer | NOT PERFORMED |
| Novelty established | NO |
| Experiments/training/physical validation | NOT PERFORMED |
| Q1 quartile / journal fit verification | NOT PERFORMED |

**Bottom line:** Four topic-level collision appraisals have been implemented. Two especially close overlaps are confirmed at the full-text level: synthetic traversability ground truth (S01) and quadruped balance control (S02). C01/C02 also face established coconut maturity/occlusion detection and 3-D fruit localization prior art. Keep all four topics on HOLD until the narrower hypotheses survive further literature comparison and experimental falsification.


## Canonical topic registry correction — 18 December 2026

**Naming authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` on branch `feat/master-gap-execution-control-20261216`. The registry, not legacy headings or older protocol drafts, controls all topic IDs, product ownership and working titles. This audit's earlier topic labels are descriptive/legacy labels only and must not override that registry.

In particular, the earlier N01/N02 wheel–terrain discussion in this initial scan is **deprecated for the current AI NOMAD topic IDs**. It must not be cited as the current N01/N02 research definition or used to define their datasets, ground truth, experiments or manuscript claims. Current AI NOMAD topics are N01 luggage handling-event reconstruction and N02 privacy-preserving travel-environment perception. The wheel–terrain literature may remain background literature only if a separately approved topic later adopts that scope.

Use the canonical titles below in all new material. Any older title in this document is a search shorthand, not a replacement for the canonical title.

| ID | Canonical working title |
|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | Privacy-Preserving Context-Aware Travel Environment Perception |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

This correction changes taxonomy alignment only. It does not establish novelty, rights clearance, completed experiments, validation or Q1 acceptance.
