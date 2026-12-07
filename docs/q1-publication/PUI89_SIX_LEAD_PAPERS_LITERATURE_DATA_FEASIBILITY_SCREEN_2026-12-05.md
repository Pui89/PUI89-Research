# Six-Lead Paper Literature & Dataset Feasibility Screen

**Screen date:** 2026-12-05  
**Status:** PRELIMINARY DESK SCREEN — not a systematic review, novelty certification, legal opinion or dataset approval. Search coverage is incomplete and must be expanded before any manuscript claim.  
**Decision rule:** no candidate dataset may be downloaded or used for training until exact asset-level commercial-use and ML-training rights, source authority, provenance, privacy/consent, origin/control and dependencies are verified.

## 1. Executive decision

The six lead topics remain useful portfolio candidates, but their readiness differs:

| Lead | Preliminary literature saturation | Dataset feasibility from current evidence | Decision |
|---|---|---|---|
| C01 Coconut maturity | Medium–high for conventional classification; emerging VLM fruit-quality work | Low–medium; candidate images/labels and exact media rights remain unverified | CONTINUE — narrow gap |
| S01 Sentinel quadruped terrain/slip | High; direct 2025–2026 prior work | Low–medium; quadruped data may be platform-specific and rights pending | REDESIGN BEFORE EXPERIMENT |
| H01 privacy-preserving HOME perception | High for privacy-preserving occupancy; less clear for combined common-area task utility + formal privacy audit | Low; available depth/thermal candidate MIPT is non-commercial; other sources need rights review | CONTINUE — sharpen privacy contribution |
| N01 NOMAD wheel-terrain interaction | High for wheel slip and terrain interaction; uncertainty-aware traversability also active | Medium for transfer research; low for NOMAD-specific validation | REDESIGN BEFORE EXPERIMENT |
| V01 SUV temporal hazard world model | High for temporal multimodal prediction and uncertainty | Medium for transfer-only public data; low for product-specific synchronized data/ground truth | CONTINUE — narrow evidence-conditioning claim |
| M01 scooter flood hazard/depth | High for general road flood depth; lower apparent direct coverage for two-wheel rider viewpoint | Low; no rights-cleared rider-view data with measured water-depth ground truth identified | PROMISING BUT DATA-BLOCKED |

**No lead paper is currently cleared to train.** The best next research action is not model selection or dataset download. It is a focused literature-gap review plus rights/ground-truth feasibility checks. The first paper to prepare a deeper one-page concept brief should be chosen only after that review.

## 2. Lead-by-lead literature screen

### C01 — Grounded and Uncertainty-Aware VLM for Four-Stage Coconut Maturity Assessment

**Relevant prior work found**
- 2024 paper on computer-vision-based mature coconut detection and monitoring: https://doi.org/10.14569/IJACSA.2024.0151175
- 2025 work on coconut maturity classification with CNN/YOLOv8: https://doi.org/10.52465/joiser.v3i2.595
- 2025 *Computers and Electronics in Agriculture* work evaluating large vision-language models for fruit-quality assessment: https://doi.org/10.1016/j.compag.2025.110806
- 2026 coconut maturity-stage detection comparisons using YOLO/DETR/ViT families: https://doi.org/10.1016/j.procs.2026.05.062

**Implication:** “Use AI/VLM to classify coconut maturity” is not a sufficient novelty claim. Existing studies already address coconut maturity classification, and VLM fruit-quality assessment is now an active research direction.

**Potential defensible gap to test:** a four-stage, agronomically adjudicated maturity protocol for Young Green / Mature Green / Yellow / Brown, with grounding to individual fruit, uncertainty calibration and abstention, and group-held-out evaluation across trees/orchards/cultivars/lighting/distance. Confirm whether the four stages are scientifically separable and how maturity ground truth is established independently of visible colour.

**Data feasibility:** the previously inventoried coconut image candidates are not yet approved. The RawRipe two-class candidate and tree-crown imagery do not by themselves establish four-stage maturity labels. A 501-image Drive candidate has unclear rights. The 2024 paper's CC BY 4.0 article licence does not automatically license its embedded source photographs for ML training. No coconut dataset is approved.

**Recommendation:** CONTINUE, but rename the research contribution around expert-grounded four-stage assessment and reliable abstention, not generic VLM classification. First gate: obtain agronomist-approved label definitions and identify a rights-cleared, independently sampled orchard image source.

### S01 — Multimodal Terrain-State Estimation and Slip-Aware Locomotion for a Quadruped Inspection Robot

**Relevant prior work found**
- 2023 quadruped state estimation and traversability mapping for soft uneven terrain, fusing IMU, LiDAR, camera and leg odometry; the paper states that research data are not shared: https://doi.org/10.1002/rob.22175
- 2025 quadruped terrain classification using proprioception: https://doi.org/10.3390/electronics14061231
- 2026 real-time quadruped terrain recognition and slip estimation using proprioceptive sensing and temporal convolutional networks: https://doi.org/10.3390/s26134050
- 2026 ICRA SlipSense uses force-aware multimodal slip detection on a quadruped: https://doi.org/10.1109/ICRA57385.2026.11696041

**Implication:** the current S01 wording overlaps directly with recent terrain recognition, multimodal sensing and slip detection. A generic “multimodal terrain-state estimation + slip-aware locomotion” paper is not sufficiently differentiated.

**Potential redesign:** focus on cross-platform and cross-terrain uncertainty transfer to a low-cost inspection quadruped, or on a clearly specified early-slip event taxonomy and calibrated safe-hold decision under sensor degradation. This must be differentiated experimentally from the recent proprioceptive TCN and force-sensing work. Do not claim novelty until full-text comparison and citation chaining are complete.

**Data feasibility:** QCAT DyRET and other quadruped datasets in the existing register are transfer leads only; modality, platform, licence, exact file terms and commercial ML permissions remain unverified. Some prior work does not share research data. No dataset is approved.

**Recommendation:** REDESIGN BEFORE EXPERIMENT. Do not start S01 training or write a novelty claim based on multimodal fusion alone.

### H01 — Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas

**Relevant prior work found**
- 2025 free-access paper on privacy-preserving, labeling-free occupancy counting using a time-of-flight depth camera: https://doi.org/10.4218/etrij.2025-0022
- MIPT depth/thermal dataset has approximately 85,000 annotated frames, but its official terms restrict use to non-commercial research: https://cvl.tuwien.ac.at/research/cvl-databases/mipt-dataset/
- Realsee3D access requires a Data Usage Agreement; its official page says commercial use requires separate licensing: https://dataset.realsee.ai/

**Implication:** “privacy-preserving occupancy detection” alone is already published. A privacy claim must be tested against a threat model; depth-only sensing should not be casually described as inherently anonymous or risk-free.

**Potential defensible gap to test:** task utility and measurable privacy leakage for identity-free occupancy + obstacle perception in shared residential lobbies/corridors, with explicit threat model, data minimisation, retention/access controls and tests for re-identification or attribute leakage. Avoid face recognition, resident profiling and enforcement.

**Data feasibility:** MIPT is excluded under PUI89 commercial-use rules. Realsee3D is not cleared for commercial use by its public terms and requires separate licensing. DIML RGB-D is explicitly non-commercial and excluded. HOME candidate data remain rights/privacy HOLD; no dataset is approved.

**Recommendation:** CONTINUE only if the paper is reframed around a measurable privacy-utility evaluation and a lawful data collection path is established. Do not use MIPT or DIML for training.

### N01 — Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant

**Relevant prior work found**
- 2022/2023 open-access work on in-situ outdoor mobile-robot slip estimation using IMU and wheel encoders: https://doi.org/10.1002/rob.22141
- 2025 DRIVE protocol and dataset for slip-state characterization across two UGV platforms and six terrains: https://doi.org/10.1109/TFR.2025.3580397
- 2025 work on uncertainty-aware traversability adaptation for wheeled robots: https://amilearning.github.io/assets/pdf/continual_ral_2025.pdf
- 2026 work on online self-supervised traversability estimation for wheeled robots: https://doi.org/10.1109/aim65483.2026.11658227

**Implication:** wheel slip, terrain interaction and traversability are mature topics with recent data-collection protocols and uncertainty-aware methods. “Learning adaptive wheel-terrain interaction” alone is too broad.

**Potential redesign:** characterize how a compact, upright four-wheel assistant with its own wheelbase, wheel geometry, centre of mass and payload envelope departs from established skid-steer/UGV models; develop a low-cost, reproducible wheel/IMU interaction model with uncertainty and payload-conditioned failure prediction. This requires actual platform telemetry and must not claim generalization from unrelated robot datasets.

**Data feasibility:** the TAIL multi-modal SLAM dataset and other wheeled robot datasets are possible transfer references, not approved training assets. Existing NOMAD Husky/robot datasets have different platform dynamics; exact licences and files remain pending. No NOMAD-specific telemetry exists in evidence.

**Recommendation:** REDESIGN BEFORE EXPERIMENT. A simulation-only paper may be a methods study but cannot validate NOMAD's physical wheel-terrain interaction.

### V01 — Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence

**Relevant prior work found**
- 2025 Temporal Multimodal Probabilistic Transformer for safety monitoring, with uncertainty calibration and ensembles: https://proceedings.mlr.press/v266/ahmed25a.html
- 2026 multimodal vision-language driving-risk prediction with temporal modelling: https://doi.org/10.1016/j.aap.2026.108505

**Implication:** temporal multimodal prediction plus uncertainty calibration is not new by itself. The SUV paper needs a more specific contribution than a temporal transformer or generic world model.

**Potential redesign:** evidence-conditioned road-hazard warnings that explicitly represent source provenance, sensor absence/conflict, observation freshness and calibrated abstention. Compare standard temporal fusion, uncertainty-only and evidence-consistency baselines. Keep the system advisory-only; no steering, throttle or braking control.

**Data feasibility:** the previously inventoried Málaga urban dataset may support transfer experiments if exact files and commercial ML rights are verified; it is not automatically SUV validation and may not contain the required hazard labels or vehicle-state signals. UVH-26, Visaitech and UA-DETRAC candidates have provenance/privacy or upstream-rights concerns. No dataset is approved.

**Recommendation:** CONTINUE only after narrowing to evidence provenance/conflict handling and identifying a dataset with synchronized temporal inputs and defensible event labels. Avoid claiming a novel multimodal temporal model.

### M01 — Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment

**Relevant prior work found**
- 2020 computer-vision flood-depth estimation from flooded-vehicle images: https://doi.org/10.1061/(ASCE)CP.1943-5487.0000956
- 2025 urban flood-depth estimation from surveillance cameras and LiDAR: https://doi.org/10.1016/j.envsoft.2025.106572
- 2025 refraction-based waterlogging depth measurement using traffic cameras: https://doi.org/10.1016/j.jhydrol.2025.132917
- 2026 vehicle-wheel inundation cues for road inundation risk assessment: https://doi.org/10.1080/17538947.2026.2657148

**Implication:** generic visual flood detection and water-depth estimation are already active research areas. A scooter paper must not claim to be the first to estimate road flood depth from images.

**Potential defensible gap to test:** rider-view/two-wheel camera geometry, motorcycle-specific road-user cues, uncertainty-aware distinction between visible water extent and physically measured depth, and conservative risk communication. Vehicle-wheel or car-camera data can be transfer-only and must not be reported as scooter validation.

**Data feasibility:** the existing 360_Bangkok motorcycle POV candidate lacks established video rights. Helmet-camera candidates have consent/privacy/file-level terms pending. Flooded-car image datasets are not scooter POV and may lack measured physical depth. No rights-cleared rider-view dataset with synchronized measured depth has been verified.

**Recommendation:** PROMISING RESEARCH QUESTION, BUT DATA-BLOCKED. First pursue a lawful controlled shallow-water data protocol with independently measured depth and safe rider-view capture. No deliberate riding through hazardous floodwater.

## 3. Cross-product dataset gate

The current inventory's candidates remain HOLD/DO_NOT_TRAIN. The following examples are explicitly not approved:

| Product | Candidate source | Current issue | Decision |
|---|---|---|---|
| Coconut | RawRipe, tree-crown images, Drive four/five-stage images | Label mismatch, exact media rights and/or source authority unresolved | HOLD |
| Sentinel | QCAT DyRET, ETH GrandTour | Exact file terms, commercial ML rights, modality/platform transfer and provenance unresolved | HOLD |
| HOME | MIPT, DIML RGB-D, Realsee3D | Non-commercial restrictions or separate commercial licence required; privacy/consent also needed | EXCLUDE/HOLD |
| NOMAD | TAIL, Husky UAL LiDAR-Inertial, other wheeled-robot logs | Transfer-only; exact commercial ML terms and platform equivalence unresolved | HOLD |
| SUV | Málaga Urban, Visaitech, UVH-26, UA-DETRAC | Rights/source authority, privacy and task/label suitability unresolved | HOLD |
| Scooter | 360_Bangkok, helmet-camera collections, flooded-car images | Rider-video rights/consent and measured depth absent; car imagery is transfer-only | HOLD |

A paper or dataset page being open access, downloadable, or marked CC BY does not establish that every included photograph/video, third-party component or upstream source is cleared for commercial ML training. Verify the exact files and their provenance. Do not infer permission from an annotation platform or a paper's own licence.

## 4. Provisional prioritisation

This is a research-feasibility judgement, not a scientific ranking or Q1 prediction.

1. **C01 — best immediate concept refinement:** a specific agronomic label problem can be defined, but expert ground truth and orchard rights must be secured.
2. **M01 — potentially distinctive product viewpoint:** promising differentiation, but no usable rider-view + measured-depth dataset is cleared.
3. **H01 — meaningful product relevance:** proceed only with a formal privacy threat model and rights-cleared sensing data; occupancy-only novelty is weak.
4. **V01 — strong product importance, crowded methods space:** evidence provenance/conflict/abstention must be the contribution, not temporal fusion alone.
5. **N01 — platform-specific engineering value:** requires NOMAD hardware telemetry; general wheel-slip methods are already mature.
6. **S01 — highest direct-overlap risk:** redesign around a specific unaddressed failure mode before investing in experiments.

## 5. Required next steps

1. Build a citation-chained related-work matrix for each lead paper (at least the closest 10–15 works per topic, with full-text review where available).
2. Define each paper's exact research question, hypotheses, novelty boundary and primary endpoint.
3. For each candidate dataset, verify the exact downloadable file, upstream origin, licence text, commercial ML permission, attribution/share-alike obligations, privacy/consent and non-China origin/control.
4. Write the ground-truth protocol and group-disjoint split plan before downloading any data.
5. Select one paper only after the above evidence gates pass.

**Current action status:** literature desk screen completed at preliminary level. No datasets downloaded, no data labels created, no model trained, no paid compute used, no academic contacted, no PR merged. The six candidate papers are not yet novelty-confirmed or Q1-ready.
