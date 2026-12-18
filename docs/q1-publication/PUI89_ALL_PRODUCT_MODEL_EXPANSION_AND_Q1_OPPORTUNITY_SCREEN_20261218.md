# PUI89 All-Product Model Expansion and Q1 Research-Opportunity Screen

**Date:** 18 December 2026  
**Repository:** Pui89/PUI89-Research  
**Branch:** research/all-products-model-expansion-q1-20261218  
**Status:** DOCUMENTED / DISCOVERY SCREEN ONLY  
**Portfolio:** six products; Shared AI Core is infrastructure, not a seventh product.

## 1. Purpose

Expand the model and method landscape across all six PUI89 products, then use the new capabilities and newly surfaced prior art to discover research questions that may be suitable for Q1 publication.

This is not a declaration that any candidate topic is novel. The current canonical 12-topic registry remains the naming authority until a separate, evidence-backed scope-change decision is approved. This screen may recommend a new research direction, but must not silently rename or replace a canonical topic.

## 2. Non-negotiable constraints

- Zero-cost first: no paid API, hosted inference, paid cloud/GPU, paid dataset, or purchase.
- No Kaggle.
- No human annotation and no pseudo-labels. Ground truth must come from simulator state, deterministic geometry, physics, sensor measurements, or traceable metadata.
- AI predictions, foundation-model outputs, teacher outputs, and generated pseudo-masks are not ground truth.
- Check code, model weights, training data, dependencies, and remote-code behavior separately.
- China-origin or China-controlled models/weights, hardware, compute, cloud, infrastructure, and platform dependencies are excluded under PUI89 policy. Dataset imagery/video from any country may be considered only after lawful access, commercial-use and AI-training rights, privacy, provenance, and SHA-256 checks.
- No downloads, installations, training, experiments, GitHub Actions, merges, or deployments are authorized by this discovery document.
- Evidence stages remain separate: DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED.
- No novelty claim without close-prior-art full-text review and a falsifiable, distinct contribution.

## 3. Model expansion by product

The model names below are research candidates or literature comparators. Inclusion does not mean license clearance, resource suitability, or approval to download.

### 3.1 Coconut Harvest AI

**Canonical scopes:** C01 appearance-group classification; C02 occlusion-aware 3D localization and geometric reconstruction.

| Candidate | Capability to compare | Intended role | Initial disposition |
|---|---|---|---|
| DINOv3 (small variants first) | General visual representation; transfer to classification and dense features | C01/C02 visual backbone | SCREEN; exact checkpoint terms and size required |
| SigLIP 2 Base | Image-text representation and zero-shot semantic comparison | C01 semantic baseline | SCREEN; verify exact weights/dependencies |
| Perception Encoder Core B16-224 | General visual representation | C01 backbone comparator | SCREEN; verify exact commercial rights |
| Florence-2 Base | Vision-language grounding and localization | C01/C02 auxiliary comparator | SCREEN; verify checkpoint and dependencies |
| SAM 3 / SAM 3.1 | Promptable concept segmentation and video instance tracking | C02 masks/instance proposals; not GT | CONDITIONAL; segmentation output is prediction only; verify custom model terms |
| VGGT | Multi-view camera, depth, point maps and 3D tracks | C02 multi-view geometry comparator | PRIORITY FOR DESK REVIEW; inspect compute and checkpoint license |
| UniDepth V2 | Monocular metric depth and uncertainty output | C02 depth/uncertainty comparator | CONDITIONAL; reported model availability, but check CC BY-NC terms before any commercial-use path |
| Metric3D V2 | Metric depth and surface normals | C02 geometry baseline | CONDITIONAL; verify exact checkpoint terms and camera calibration assumptions |
| Depth Anything 3 Small/Base | Multi-view depth/camera geometry; compact variants | C02 geometry baseline | SCREEN; distinguish commercial-permitted and non-commercial checkpoints |
| SDM-D / MegaFruits | Foundation-model-based fruit detection and segmentation | Prior-art comparator and possible raw-image source | MODEL/WEIGHTS HOLD pending origin and rights; do not use pseudo-masks as GT |

**Important collision:** fruit detection and annotation-free/open-vocabulary fruit segmentation are already active research areas. SDM-D explicitly uses pseudo-labeling/distillation; that methodology is incompatible with PUI89's no-pseudo-label rule. MegaFruits imagery may be considered independently only after dataset rights/provenance review; its origin and annotations do not authorize use of pseudo-labels as PUI89 ground truth.

**Potential discovery directions (not novelty-cleared):**
1. C01: appearance-group decision reliability under physically parameterized surface/illumination/viewpoint shifts, with deterministic synthetic appearance GT and explicit unknown/abstention. Must show a contribution beyond ordinary fruit classification, open-vocabulary detection, and synthetic augmentation.
2. C02: multi-view geometric consistency and uncertainty under partial occlusion, camera-pose perturbation, and view disagreement. Must compare directly with VGGT, DUSt3R/MUSt3R, and current multi-view reconstruction methods.

### 3.2 PUI89 Sentinel

**Canonical scopes:** S01 robot-conditioned terrain traversability; S02 physics-guided separation of terrain vibration and robot anomalies. S02's current formulation has already been rejected in the earlier screen; do not revive it by renaming.

| Candidate | Capability to compare | Intended role | Initial disposition |
|---|---|---|---|
| DAWN | Depth-denoising world model for noisy-depth quadruped locomotion | Depth robustness comparator | HIGH-PRIORITY PRIOR ART; full-text and method comparison needed |
| WM-LOCO | Action-conditioned world model using depth and proprioception for foothold-constrained locomotion | Predictive terrain/foothold comparator | HIGH-PRIORITY PRIOR ART |
| Cross-Terrain VLA | Terrain-conditioned quadruped mobile manipulation; depth and proprioception | Cross-terrain capability comparator | DESK REVIEW; paper says code/benchmark will be released, not yet verified here |
| Perceptive Behavior Foundation Model | Robot-centric terrain adaptation of motion priors | Terrain-conditioned policy comparator | DESK REVIEW |
| APT-RL | Action-pretrained multi-skill locomotion with depth and LiDAR perception | Locomotion robustness comparator | DESK REVIEW; verify code, weights and data |
| QuadKAN / LocoMamba | Efficient multimodal depth-proprioception policy architectures | Compact architecture comparators | SECONDARY; not direct terrain-perception novelty |

**Potential discovery direction (not novelty-cleared):**
- Robot-specific terrain evidence observability: quantify when depth, proprioception, contact and robot configuration provide enough evidence to distinguish traversable from non-traversable local footholds, and when the system must abstain. This must be sharply distinguished from traversability prediction, foothold selection, noisy-depth denoising, and world-model locomotion already reported in 2026.

### 3.3 AI HOME

**Canonical scopes:** H01 identity-free occupancy estimation; H02 fault-aware multimodal home hazard evidence assessment. H02 is currently G1 HOLD / very high collision risk and is not cleared as the first Q1 paper.

| Candidate / method | Capability to compare | Intended role | Initial disposition |
|---|---|---|---|
| UWB radar occupancy models with MC Dropout | Occupancy counting and uncertainty under signal degradation | H01 robustness baseline | DIRECT PRIOR ART; collision screen required |
| Deep ensembles / SNGP | Predictive uncertainty and calibration under corrupted radar signals | H01/H02 uncertainty baselines | BASELINE METHODS; not new topics |
| PointNet + BiGRU radar event counting | Spatiotemporal radar point-cloud occupancy change | H01 alternative sensor baseline | SCREEN; paper published 2026 |
| Dynamic GAT-BiLSTM | Dynamic sensor graph plus temporal anomaly fusion | H02 sensor-dependency baseline | DIRECT PRIOR ART |
| MmUbiSense | mmWave sensing integrated with everyday appliances under vibration | H01 sensing robustness comparator | PRIOR ART; inspect full paper |
| Radar + UWB fusion | Multi-occupant indoor presence estimation | H01 sensor baseline | PRIVACY CONFLICT RISK; do not use identity/tracking output |

**Potential discovery direction (not novelty-cleared):**
- Identity-free occupancy observability under appliance-generated vibration and sensor degradation, where the output is only aggregate occupancy/unknown and no persistent individual tracking is performed. Must separate from radar occupancy counting, multi-occupant tracking, and uncertainty-aware UWB occupancy work.
- H02 should remain on HOLD unless a genuinely distinct, fully supported gap survives the already extensive prior-art collision screen. Do not spend more time renaming its current formulation.

### 3.4 AI NOMAD

**Canonical scopes:** N01 luggage handling-event reconstruction; N02 privacy-preserving travel free-space and dynamic-obstacle perception.

| Candidate | Capability to compare | Intended role | Initial disposition |
|---|---|---|---|
| TSPulse / Granite TSPulse-R1 | Compact pretrained time-series representation | N01 temporal baseline | PRIORITY; exact checkpoint and license gate |
| HART compact | Small pretrained time-series/HAR model | N01 compact baseline | PRIORITY; exact license/checkpoint gate |
| MOMENT-1-small | General time-series foundation model | N01 general baseline | PRIORITY; verify exact model card/revision |
| LIMU-BERT-X | Large-scale real-world courier IMU representation | N01 domain comparator | CONDITIONAL; strong domain relevance; commercial data/weight rights must be checked |
| HALO | Heterogeneous, language-aligned open-set IMU model | N01 sensor-heterogeneity comparator | PAPER-ONLY HOLD until reproducible public weights/code and acceptable rights are confirmed |
| Tartan IMU | Cross-platform inertial positioning | Auxiliary inertial representation comparator | SECONDARY; not a luggage event classifier |
| VGGT / SAM 3 | Visual geometry and concept segmentation | N02 visual baseline | CONDITIONAL; outputs are predictions, not GT |
| Grounded visual-language models | Semantic scene descriptions and obstacle concepts | N02 semantic baseline | SCREEN exact model, origin, weights and license before selection |

**Potential discovery direction (not novelty-cleared):**
- Sensor-conditional event observability for luggage: establish which handling events are distinguishable from inertial signals alone, which require optional wheel/load/latch channels, and which are fundamentally unobservable under specified noise/fault envelopes. Evaluate whether a system can abstain or return a coarser event class without leaking simulator-only state. This is more defensible than simply comparing new IMU foundation models, but still needs full-text comparison against parcel rough-handling, courier IMU event recognition, open-set HAR, and sensor-fault literature.

### 3.5 PUI89 AI Global SUV

**Canonical scopes:** V01 road/water-hazard perception; V02 asynchronous multimodal risk with fault-aware abstention.

| Candidate | Capability to compare | Intended role | Initial disposition |
|---|---|---|---|
| Alpamayo 2 Super | Large VLA/reasoning model for multi-camera driving | Literature/model comparator | DESK REVIEW ONLY; 34B scale is not zero-cost CPU-first |
| AutoE2E | Open camera-first end-to-end driving with published checkpoints/evaluation assets | Reproducible driving baseline | PRIORITY FOR RIGHTS/RESOURCE REVIEW; not a water-depth model |
| OpenDriveVLA | Spatially grounded driving VLA using 2D/3D visual features and ego state | VLA comparator | DESK REVIEW; check model/data license |
| SEAL | Vision-language cooperative driving under long-tail weather | Adverse-condition prior art | DIRECT PRIOR ART for weather robustness |
| VLM-CASE | VLM-conditioned safety envelopes under weather/road conditions | Risk reasoning prior art | DIRECT PRIOR ART; distinguish from V02 |
| UniDepth V2 / Metric3D V2 | Metric depth and geometry | Road/water geometry baselines | CONDITIONAL; license and calibration gate |
| Depth Anything 3 Small/Base | Multi-view geometry and depth | Low-cost geometry baseline | SCREEN exact checkpoint terms and resource use |

**Critical collision:** A December 2026 paper estimates flood depth from vehicle images using SAM 3 and a retrieval framework, with synthetic and real-image evaluation. This is a direct collision for generic vehicle-image flood-depth estimation. A new SUV topic cannot simply repeat flood depth from road images.

**Potential discovery direction (not novelty-cleared):**
- Cross-sensor water/road boundary observability under asynchronous camera-depth/range measurements and camera calibration drift, with explicit uncertainty and abstention. Need demonstrate a distinct problem beyond existing flood-depth retrieval, adverse-weather VLM reasoning, and asynchronous sensor fusion. Avoid any claim of safe wading depth or vehicle capability.

### 3.6 AI Step-Through Scooter

**Canonical scopes:** M01 rider-view floodwater depth and two-wheel mobility hazard assessment; M02 physics-guided two-wheel stability anomaly detection. M02's current formulation was previously rejected; do not revive by title change.

| Candidate / method | Capability to compare | Intended role | Initial disposition |
|---|---|---|---|
| Honda VLM-Based ARAS | VLM semantic hazard reasoning, segmentation risk maps, pothole/puddle attributes, motorcycle-aware planning | M01 direct prior-art comparator | VERY HIGH COLLISION; direct task overlap |
| SAM 3 / SAM 3.1 | Open-vocabulary segmentation | Road/water/pothole segmentation baseline | CONDITIONAL; not metric depth or GT |
| UniDepth V2 / Metric3D V2 | Metric depth and surface geometry | Rider-view depth baseline | CONDITIONAL; checkpoint license/calibration |
| Depth Anything 3 Small/Base | Multi-view/monocular geometry | Lightweight visual baseline | SCREEN exact checkpoint and device budget |
| AutoE2E / OpenDriveVLA | Driving perception/action representation | Vehicle-domain transfer comparator only | SECONDARY; car-to-motorcycle transfer cannot be assumed |
| HALO / TSPulse | IMU temporal representations | Scooter dynamics auxiliary baseline | CONDITIONAL; not a substitute for two-wheel physics GT |

**Critical collision:** Honda's 2026 motorcycle ARAS work already combines VLM reasoning, segmentation-derived dense risk maps, puddle slipperiness/size/depth semantics and motorcycle-specific risk-aware planning. Generic motorcycle hazard maps or VLM-based puddle risk scoring are therefore not a defensible new topic.

**Potential discovery direction (not novelty-cleared):**
- Rider-view geometric observability limits for water/road interfaces under pitch, roll, camera mounting changes, reflections and moving water surfaces, with explicit metric-depth uncertainty and a conservative unknown output. Must be differentiated from the December 2026 vehicle-image flood-depth retrieval work and Honda's motorcycle ARAS risk maps.

## 4. Cross-product model families to compare

| Family | Candidates | Strongest product fit | Caution |
|---|---|---|---|
| Visual representation | DINOv3, SigLIP 2, PE-Core | Coconut, SUV, Scooter, Sentinel, HOME | Exact checkpoints, license and CPU cost vary |
| Open-vocabulary segmentation | SAM 3 / 3.1 | Coconut, SUV, Scooter, NOMAD | Predictions are not ground truth; custom license and compute |
| 3D geometry / depth | VGGT, UniDepth V2, Metric3D V2, Depth Anything 3 | Coconut C02, NOMAD N02, SUV, Scooter, Sentinel | Metric scale, calibration, camera intrinsics, checkpoint terms |
| Time-series / IMU | TSPulse, HART, MOMENT-small, LIMU-BERT-X, HALO | NOMAD, Sentinel, Scooter, HOME | Domain transfer, weights availability, data rights |
| Robotics/world models | DAWN, WM-LOCO, Cross-Terrain VLA, APT-RL | Sentinel | Many are policies/world models, not drop-in perception models; high compute |
| Driving VLA | Alpamayo 2 Super, AutoE2E, OpenDriveVLA, SEAL | SUV; limited Scooter transfer | Large model resource demands; training-data and license gates |
| Radar/ambient sensing | UWB radar uncertainty models, PointNet-BiGRU, GAT-BiLSTM, MmUbiSense | HOME | Privacy and identity leakage; sensor availability; direct prior art |

## 5. Candidate Q1 discovery queue — not approved topics

These are research-question directions to investigate, not replacements for the canonical registry and not novelty-cleared titles.

| Product | Candidate research direction | Why investigate | Main collision to defeat | Initial priority |
|---|---|---|---|---|
| Coconut | Appearance-group reliability under physically parameterized domain shifts and abstention | Synthetic GT can be exact and low-cost | Fruit detection, open-vocabulary classification, synthetic augmentation | MEDIUM |
| Coconut | Multi-view geometric consistency under occlusion and camera-pose uncertainty | New 3D foundation models create measurable disagreement tests | VGGT, DUSt3R/MUSt3R, multi-view reconstruction | MEDIUM |
| Sentinel | Robot-conditioned terrain evidence observability and abstention | Can define physically grounded failure/unknown cases | DAWN, WM-LOCO, foothold prediction, traversability | LOW-MEDIUM |
| HOME | Identity-free occupancy observability under appliance vibration and radar degradation | A privacy-first measurable task with sensor physics | UWB uncertainty, mmWave occupancy, multi-occupant tracking | LOW-MEDIUM |
| NOMAD | Sensor-conditional luggage event observability and coarsened abstention | Explicit sensor sufficiency may be a narrower contribution than model novelty | Courier IMU, parcel handling, open-set HAR | MEDIUM; first to investigate |
| SUV | Water/road boundary observability under asynchronous sensing and calibration drift | Could isolate a failure mode not solved by image retrieval alone | 2026 flood-depth retrieval, VLM weather/risk models | LOW |
| Scooter | Rider-view water geometry uncertainty under pitch/roll and reflections | Two-wheel camera pose and water geometry create distinct measurement constraints | Honda ARAS, 2026 vehicle flood-depth estimation | LOW |

**Portfolio decision:** do not force one topic per product or preserve a 12-topic count. The NOMAD sensor-observability direction is the first bounded candidate for a deeper G1 review, not an appointed first paper. Other directions remain discovery leads until exact task-level prior art is checked.

## 6. Model screening rubric

Score each candidate only after exact repository/checkpoint identification.

1. Scientific fit: solves the target task, not just a related task.
2. Checkpoint availability: public, reproducible, versioned weights.
3. License: code, weights, training data, and dependencies checked separately; commercial use permitted where required.
4. Origin/control: no excluded China-origin or China-controlled model/weight/infrastructure dependency.
5. Compute: CPU-first or genuinely free runtime feasible; measure before scaling.
6. Reproducibility: documented preprocessing, metrics, seeds, model revision, and evaluation code.
7. Ground-truth compatibility: no dependence on pseudo-labels or human annotation.
8. Baseline fairness: compare at matched input, compute budget, split, and calibration protocol.

A model is not approved merely because its source code is public or its paper says “open.”

## 7. Evidence and literature sources discovered in this screen

### Coconut / visual and geometric models
- DINOv3 official announcement: https://ai.meta.com/blog/dinov3-self-supervised-vision-model/
- SAM 3 overview: https://docs.ultralytics.com/models/sam-3
- VGGT: https://arxiv.org/abs/2503.11651
- UniDepth V2: https://arxiv.org/abs/2502.20110
- Metric3D repository: https://github.com/yvanyin/metric3d
- SDM-D fruit detection, Pattern Recognition (2026): https://doi.org/10.1016/j.patcog.2025.112799
- MegaFruits dataset page: https://agroboticsresearch.github.io/MegaFruits.github.io/

### Sentinel / legged robotics
- Cross-Terrain VLA / QuadArmBench: https://arxiv.org/abs/2612.21441
- WM-LOCO: https://arxiv.org/abs/2609.02542
- Perceptive Behavior Foundation Model: https://arxiv.org/abs/2606.08059
- DAWN: https://www.alphaxiv.org/abs/2609.29092
- QuadKAN: https://doi.org/10.1016/j.knosys.2026.116837
- APT-RL Science Robotics 2026 overview: https://www.youtube.com/watch?v=VRMCNnEkTI0

### HOME / ambient sensing
- UWB occupancy uncertainty under signal degradation (2026): https://doi.org/10.1016/j.dsp.2026.106444
- Event-based radar people counting (2026): https://doi.org/10.3390/s26196270
- MmUbiSense (2026): https://doi.org/10.1145/3832030
- GAT-BiLSTM smart-home anomaly detection (2026): https://doi.org/10.1016/j.ins.2026.123789
- Radar + UWB multi-occupant tracking: https://www.sciencedirect.com/science/article/pii/S0952197625008723

### NOMAD / inertial time series
- HALO: https://arxiv.org/abs/2608.27233
- Tartan IMU: https://arxiv.org/
- MOMENT: https://github.com/moment-timeseries-foundation-model/moment
- TSPulse: https://arxiv.org/
- LIMU-BERT-X: https://github.com/
- HART: https://github.com/

The last three links above are discovery pointers only and must be replaced with exact paper/repository/checkpoint URLs during the next source-verification pass. Do not infer license status from these generic links.

### SUV / driving
- Alpamayo 2 Super overview: https://www.youtube.com/watch?v=VeYZ-MrJv3A
- AutoE2E model page: https://huggingface.co/AutowareFoundation/auto_e2e
- OpenDriveVLA AAAI 2026: https://ojs.aaai.org/index.php/AAAI/article/download/38386/42348
- VLM-CASE: https://arxiv.org/abs/2607.05180
- SEAL (2026): https://doi.org/10.1016/j.aap.2026.108748
- Flood depth from vehicle images (December 2026): https://doi.org/10.1016/j.ijdrr.2026.106541

### Scooter / motorcycle
- Honda VLM-Based Advanced Rider Assistance System: https://arxiv.org/abs/2605.27948
- Honda Research Institute project page: https://usa.honda-ri.com/w/vlm-based-advanced-rider-assistance-system-for-motorcycle-safety

## 7.1 Additional Hugging Face model discovery — 18 December 2026

A second targeted Hugging Face model-card screen surfaced the following candidates. These are additions to the comparison pool, not approvals to download or use.

| Hugging Face model | Model-card facts | Product fit | Decision |
|---|---|---|---|
| [nvidia/Kumo-Anomaly](https://huggingface.co/nvidia/Kumo-Anomaly) | Diffusion-based multivariate time-series anomaly detection; about 8M parameters; Apache 2.0 stated by NVIDIA | NOMAD N01, Sentinel S02 (as baseline only), HOME H02, Scooter M02 | PRIORITY DESK REVIEW; anomaly score is not event GT or a fault diagnosis |
| [nvidia/Cosmos-Reason2-2B](https://huggingface.co/nvidia/Cosmos-Reason2-2B) | 2B physical-AI reasoning VLM; NVIDIA Open Model License states commercial use is allowed | Sentinel, HOME, NOMAD, SUV, Scooter | CONDITIONAL comparator; not a sensor-grounded classifier; output cannot be GT |
| [nvidia/Cosmos3-Edge](https://huggingface.co/nvidia/Cosmos3-Edge) | 4B multimodal world model for text/image/video/action; OpenMDW 1.1; model card says commercial and non-commercial use | Sentinel, SUV, HOME, NOMAD | HIGH-CAPABILITY DESK COMPARATOR; likely not zero-cost CPU-first; measure before any use |
| [ibm-granite/granite-timeseries-tspulse-r1](https://huggingface.co/ibm-granite/granite-timeseries-tspulse-r1) | 1M-parameter time-series representation model; Apache 2.0; GPU-free inference stated on model card | NOMAD, Sentinel, Scooter, HOME | PRIORITY CPU-FIRST BASELINE; exact input normalization and channel handling must be tested |
| [EnergyFM/energy-tspulse](https://huggingface.co/EnergyFM/energy-tspulse) | Domain-specific TSPulse for smart-meter data; Apache 2.0 model-card label | HOME electricity-use anomaly/occupancy auxiliary baseline | CONDITIONAL; verify underlying training-data rights and domain-transfer limits |
| [qualcomm/Depth-Anything-V3](https://huggingface.co/qualcomm/Depth-Anything-V3) | Qualcomm-optimized Depth Anything V3; repository license label Apache 2.0 but points to original trained-model license | Coconut C02, NOMAD N02, SUV V01, Scooter M01, Sentinel | CONDITIONAL; mirror license is not proof that original weights inherit Apache 2.0 |
| [qualcomm/Segment-Anything-Model-3](https://huggingface.co/qualcomm/Segment-Anything-Model-3) | Qualcomm-optimized SAM 3; model card says “other” license | Coconut, SUV, Scooter, NOMAD | CONDITIONAL; check original SAM 3 terms; segmentation masks remain predictions, never GT |
| [Forgis/saturn-1m](https://huggingface.co/Forgis/saturn-1m) / [saturn-10m](https://huggingface.co/Forgis/saturn-10m) | Compact physical-system time-series representations (0.97M / 10.6M parameters); CC BY-NC-SA 4.0 | NOMAD, Sentinel, Scooter, HOME | REJECT FOR PUI89 COMMERCIAL PATH; non-commercial license conflicts with intended commercial use |
| [UBTECH-Robotics/Thinker-WM](https://huggingface.co/UBTECH-Robotics/Thinker-WM) | Unified RGB/depth/action world model; CC BY-NC-SA 4.0; developer is UBTECH | Sentinel, NOMAD | EXCLUDE: China-origin/control exclusion and non-commercial license |
| [tencent/Hy-Embodied-VLM-1.0](https://huggingface.co/tencent/Hy-Embodied-VLM-1.0) | Embodied VLM / MoE, approximately 3B activated parameters | General physical-AI comparator | EXCLUDE: China-origin/control exclusion |
| [ACERobotics/kairos-4B-robot-RoboTwin2.0](https://huggingface.co/ACERobotics/kairos-4B-robot-RoboTwin2.0) | 4B cross-embodiment world-action model; Apache 2.0 model-card label | Sentinel, NOMAD | EXCLUDE pending origin/control clearance; ACERobotics/associated model provenance indicates China-origin risk under PUI89 policy |
| [nvidia/Alpamayo-1.5-10B](https://huggingface.co/nvidia/Alpamayo-1.5-10B) | 10B autonomous-driving VLA; weights under OpenMDW-1.1 non-commercial terms, despite Apache 2.0 code | SUV | REJECT FOR PUI89 COMMERCIAL PATH unless a separate commercial license is granted |

### New Q1 implications from this Hugging Face screen

1. **NOMAD / cross-product sensor research:** Kumo-Anomaly and TSPulse create a useful small-model baseline pair: one for anomaly scoring and one for learned time-series representations. A distinct contribution must be about sensor-conditional event observability, cross-context transfer, or calibrated abstention—not “using a new foundation model.”
2. **Sentinel:** Kumo-Anomaly can serve only as an anomaly baseline. It does not replace physics-based terrain/contact labels or distinguish terrain excitation from robot faults by itself.
3. **HOME:** Kumo-Anomaly and Energy-TSPulse may provide baselines for electricity/sensor streams. They do not solve identity-free occupancy or multimodal hazard evidence without additional sensors and GT.
4. **Coconut / SUV / Scooter / NOMAD visual perception:** Qualcomm's Depth Anything V3 and SAM 3 exports may help with device-oriented comparisons, but the original checkpoint license and commercial rights must be verified; a Qualcomm mirror's license label is not enough.
5. **Shared Physical-AI models:** Cosmos Reason2-2B and Cosmos3-Edge are useful cross-product research comparators. Their generated explanations, masks, actions, and world predictions must never be used as ground truth. Cosmos3-Edge is 4B and should remain a paper/desk comparator until free local runtime is measured.

### Exclusions and rights caution

- Saturn's compact size does not override its CC BY-NC-SA 4.0 non-commercial license.
- Thinker-WM, Hy-Embodied-VLM and Kairos are not carried forward under PUI89's China-origin/control exclusion. Public availability and Apache license labels do not override origin policy.
- Alpamayo 1.5's source code is Apache 2.0, but its weights are non-commercial under OpenMDW-1.1; do not conflate code and weight licenses.
- Model-card license fields, original checkpoint terms, training-data rights, code, dependencies and origin/control must each be checked independently.

## 8. Limitations of this screen

- This is a focused discovery and abstract/official-page screen, not a systematic review. The added Hugging Face entries are model-card desk checks only.
- Several 2026 works need full-text appraisal; some model repositories/checkpoint licenses and exact weights were not verified.
- Search-result dates and preprint status must be confirmed from publisher/author records before manuscript claims.
- The exact origin/control status of every checkpoint and dependency has not been cleared.
- Compute cost and CPU feasibility have not been measured.
- No source in this document establishes a Novelty PASS.

## 9. Current status and next gate

- Six-product model expansion: DOCUMENTED.
- Candidate research directions: PROPOSED / DISCOVERED.
- Full-text collision appraisal: NOT COMPLETE.
- Exact checkpoint/license/provenance audit: NOT COMPLETE; the model-card findings above are preliminary.
- Data rights approval: NOT COMPLETE.
- Downloads/installations: NOT DONE.
- Training/experiments: NOT DONE.
- Validation: NOT DONE.
- Q1 topic appointment: NONE.
- Novelty PASS: NONE.

**Next bounded action:** perform full-text, task-level collision review on the NOMAD sensor-conditional observability candidate and one strongest alternative only. Stop if both are already substantially covered. Do not open broad model-download or training work until a candidate passes G1 and its rights/resource gates.
