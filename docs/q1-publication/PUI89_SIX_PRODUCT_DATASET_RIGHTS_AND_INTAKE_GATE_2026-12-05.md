# PUI89 Six-Product Dataset Rights & Intake Gate — Run Record

**Date:** 2026-12-05  
**Scope:** all six active PUI89 product workcells  
**Mode:** source discovery + primary-source licence/provenance inspection; no downloads, installs, training, paid compute, procurement, Actions or external contact.  
**Decision standard:** fail closed. A dataset card, mirror label, paper licence or code licence does not automatically license embedded media or upstream data. Every asset must have a clear source, exact data licence and commercial ML-training permission, acceptable provenance/origin, privacy/consent basis and task fit.

## 1. Outcome at a glance

| Product | Source candidate | Rights/provenance result | Technical fit | Intake decision |
|---|---|---|---|---|
| Coconut Harvest AI | 2026 four-stage coconut maturity study / 3,000-image claim | Paper record does not establish underlying image licence or source-media rights | Directly overlaps four-stage classification | HOLD — do not train |
| Sentinel | ETH Zurich GrandTour | Conflicting primary records: project website states CC BY-SA 4.0/commercial use; ETH Research Collection metadata states “In Copyright — Non-Commercial Use Permitted” | Excellent multimodal quadruped transfer dataset, but ANYmal D ≠ Sentinel | EXCLUDE pending written rights clarification |
| AI HOME | HomeOccupancy Wi-Fi CSI; MIPT; Oxford-IHM; EAVISE ML Detection | HomeOccupancy claims CC BY 4.0 but is recorded on ESP32-C6 hardware (fails PUI89 no-China-origin hardware rule); MIPT is non-commercial; Oxford-IHM/EAVISE exact data licence not verified | Different sensors/tasks; Oxford-IHM/EAVISE potentially relevant only after rights check | EXCLUDE HomeOccupancy and MIPT; HOLD Oxford-IHM/EAVISE |
| AI NOMAD | BorealTC; four-wheel/indoor surface Mendeley dataset; Verti-Wheelers | BorealTC official data README explicitly CC0 1.0; Mendeley dataset is CC BY-NC 4.0; Verti-Wheelers official Dataverse CC0 1.0 | BorealTC is closest useful transfer lead (Husky A200, IMU, motor current, wheel odometry, five terrain classes); Verti-Wheelers is different robot architecture | CONDITIONAL RIGHTS PASS for BorealTC; task-fit/manifest QA still required. EXCLUDE Mendeley. HOLD Verti-Wheelers for task fit |
| SUV | Zenseact Open Dataset (ZOD); Nexar; CROWD | ZOD official dataset licence CC BY-SA 4.0 and commercial use explicitly permitted; Nexar gated terms require contact disclosure and additional conditions; CROWD CC BY 4.0 covers structured metadata/annotations, NOT underlying YouTube videos | ZOD has 1,473 sequences and 29 drives with multimodal sensors/vehicle signals; not automatically hazard-event ground truth | CONDITIONAL RIGHTS PASS for ZOD; request access only after founder confirms any external request. Nexar gated/HOLD. CROWD metadata-only; source videos excluded |
| Scooter | BDMCPF; RideSafe-400; MOTOR; FloodDepth-Retrieval | BDMCPF HF card claims CC BY 4.0 but uploader/source-video authority and consent not independently established; RideSafe-400 is CC BY-NC-SA; MOTOR is not approved for commercial use; FloodDepth code Apache 2.0 but underlying image/retrieval/evaluation assets lack verified source-media rights | BDMCPF is motorcycle POV but not flood-depth ground truth; FloodDepth study is vehicle imagery and not scooter validation | EXCLUDE RideSafe-400/MOTOR; HOLD BDMCPF/FloodDepth data |

**No dataset has been downloaded or approved for training in this run.** BorealTC and ZOD are the only candidates with a sufficiently clear initial commercial licence signal from their authoritative dataset sources, but they remain conditional: their task fit, exact version/file inventory, dependency provenance, privacy and evaluation protocols must be checked before intake.

## 2. Product-by-product source audit

### 2.1 Coconut Harvest AI

**New prior-work finding:** the 2026 study “Coconut Bunch Intelligence System: Image-Based Maturity Classification and Nut Count Prediction” reports 3,000 labelled images across four classes (Immature, Mature, Over-mature, Unknown), plus 240 bunch images for nut counting. This makes generic four-class coconut maturity classification an established baseline, not a defensible novelty claim by itself.

- Study record: https://doi.org/10.1109/ICIPRoB69625.2026.11497784
- Publisher/index record: https://xplorestaging.ieee.org/document/11497814/
- Related 2026 comparison of YOLOv8-v10, DETR, EfficientDet and ViT: https://doi.org/10.1016/j.procs.2026.05.062

**Rights gate:** the paper and conference record do not prove that the 3,000 source images are licensed for commercial ML training or available for redistribution. The Roboflow annotation/source licence and image contributor permissions need to be traced to each original asset. No use approved.

**Research implication:** differentiate by expert-grounded agronomic boundaries, fruit-level visual grounding, tree/orchard/session holdout, calibrated uncertainty and abstention, and distance/lighting robustness. First establish whether Young Green / Mature Green / Yellow / Brown labels have defensible agronomic ground truth and whether they are equivalent to the published four classes. They must not be treated as equivalent without expert mapping.

**Decision:** HOLD data. Literature overlap HIGH. Continue literature review and seek a lawful orchard capture/label plan.

### 2.2 PUI89 Sentinel

**Candidate:** GrandTour Dataset, ETH Zurich / Robotic Systems Lab.
- Official project website: https://grand-tour.leggedrobotics.com/
- Dataset access/missions: https://grand-tour.leggedrobotics.com/dataset
- ETH Research Collection record: https://doi.org/10.3929/ethz-b-000745658

**Technical fit:** approximately 150k images, 40k LiDAR point clouds, 49+ environments, three LiDARs, ten cameras, RGB-D, depth cameras, IMUs, proprioception and high-quality calibration. It is a valuable quadruped transfer benchmark, but it was collected on ANYmal D, not Sentinel. Do not describe it as Sentinel validation.

**Critical licence conflict:** the current GrandTour project website says CC BY-SA 4.0 and commercial use is permitted. The ETH Research Collection record for the dataset lists “In Copyright — Non-Commercial Use Permitted.” Under PUI89's fail-closed commercial-only rule, the conflicting primary records mean this dataset is **not cleared**. Do not download or train until ETH/RSL supplies written clarification identifying the governing licence for the exact current release and files.

**Decision:** EXCLUDE pending written clarification. Do not rely on the website's statement alone.

### 2.3 AI HOME

**HomeOccupancy Wi-Fi CSI**
- HF record: https://huggingface.co/datasets/gadgadgad/HomeOccupancy
- Dataset card: https://huggingface.co/datasets/gadgadgad/HomeOccupancy/blob/main/README.md

The card claims CC BY 4.0 and describes approximately 1.7 million CSI packets / 150 minutes in one residential room, with empty/sleep/work classes and file-based temporal holdout. However, collection hardware is two ESP32-C6 microcontrollers. PUI89 prohibits China-origin/control hardware; Espressif is a China-origin hardware vendor. Exclude this candidate despite the displayed CC BY licence. The dataset also provides Wi-Fi CSI, not RGB/depth/thermal visual evidence, and its Hugging Face viewer reports a CSV parsing error. Do not download.

**MIPT**
- Official page: https://cvl.tuwien.ac.at/research/cvl-databases/mipt-dataset/
- Approximately 85k depth/thermal frames, but official terms explicitly permit non-commercial research only. EXCLUDE.

**Oxford Indoor Human Motion (Oxford-IHM)**
- Official page: https://ori.ox.ac.uk/publications/datasets/oxford-indoor-human-motion-dataset-2024
- Approximately 60 minutes of RGB-D streams from static and robot-mounted cameras, motion-capture tracked trajectories and environment maps.
- The public page does not expose a clear commercial ML-training licence. HOLD; do not download until the dataset owner confirms commercial ML use in writing.

**EAVISE ML Detection**
- Official page: https://iiw.kuleuven.be/onderzoek/eavise/mldetection
- Indoor thermal person-detection data from a low-resolution MLX90640 sensor, with bounding boxes; page does not state a clear data licence. HOLD pending written commercial ML permission and file provenance.

**Decision:** no HOME data cleared. Do not substitute non-commercial privacy datasets. Consider owner-generated privacy-reviewed data after a lawful collection protocol and a threat model are approved.

### 2.4 AI NOMAD

**BorealTC**
- Official source repository: https://github.com/norlab-ulaval/BorealTC
- Dataset-specific README: https://github.com/norlab-ulaval/BorealTC/blob/python/data/borealtc/README.md
- Hugging Face mirror/card: https://huggingface.co/datasets/phicoltan/BorealTC

The upstream dataset-specific README explicitly states CC0 1.0 Universal. It identifies the source as a Husky A200 UGV dataset recorded in Quebec, Canada, with 116 minutes of IMU, motor current and wheel odometry across snow, ice, silty loam, asphalt and flooring. The source code repository has a separate MIT code licence; do not confuse that with the data licence. The upstream README is the controlling data-rights evidence found in this pass.

**Technical limitation:** the HF mirror currently fails dataset generation because CSV files do not share one schema (some contain current/velocity columns, others IMU columns). Use the official source structure and preserve IMU and proprioception files as separate modalities; do not assume the HF mirror is intake-ready. The dataset is transfer-only: Husky A200 dynamics, geometry, payload and sensors are not NOMAD's.

**Status:** initial data licence/source provenance PASS; exact file inventory, checksums, data schema, dependency and task-fit QA still pending. This is a conditional intake candidate, not a claim of PUI89 product validation.

**Mendeley indoor surface dataset**
- https://data.mendeley.com/datasets/j73s4z6mnv/1
- 669 runs, 10 indoor surfaces, four-wheel and six-wheel configurations, Vicon ground truth; licence explicitly CC BY-NC 4.0. EXCLUDE under commercial-only policy.

**Verti-Wheelers**
- https://doi.org/10.13021/ORC2020/QSN50Q
- George Mason University Dataverse identifies CC0 1.0 and 150 public bag files. However, the platform is a Verti-Wheeler designed for vertically challenging terrain, not NOMAD's compact conventional four-wheel architecture. HOLD for transfer-only task fit and file-size/manifest review.

### 2.5 PUI89 AI Global SUV

**Zenseact Open Dataset (ZOD)**
- Official dataset: https://zod.zenseact.com/
- Official licence: https://zod.zenseact.com/license/
- Official devkit: https://github.com/zenseact/zod

The dataset publisher explicitly states CC BY-SA 4.0, permits commercial use, and provides 100k curated frames, 1,473 sequences and 29 drives. Sequences/drives include camera, LiDAR, radar, GNSS/IMU and production-grade vehicle signals. Faces and plates are anonymized. Data were collected in 14 European countries. The dataset requires an access request by email; no request has been sent.

**Status:** initial rights PASS for commercial use under CC BY-SA 4.0, subject to compliance with attribution/share-alike and privacy notice. It is a conditional candidate. The task-fit gap remains: available object/road-condition annotations are not automatically event-level hazard or flood-depth ground truth. Use for transfer/pretraining only unless task-specific labels and physical references are verified. Confirm all sensor and vehicle hardware provenance is non-China before any use.

**Nexar Collision Prediction**
- HF dataset: https://huggingface.co/datasets/nexar-ai/nexar_collision_prediction
- Licence: https://huggingface.co/datasets/nexar-ai/nexar_collision_prediction/blob/main/LICENSE
- Paper: https://doi.org/10.1109/CVPRW67362.2025.00243

The dataset is gated and requires accepting conditions and sharing contact information. The licence permits free use with attribution but contains ethical-use restrictions and no-resale terms. Do not accept the gate or disclose contact details without founder approval. HOLD for legal review; no access request made.

**CROWD**
- Official dataset page: https://crowd-dataset.github.io/
- The CC BY 4.0 licence covers the structured index, annotations and derived CV outputs, not the underlying YouTube videos. The videos remain under their original uploader/platform terms. Therefore use of CROWD metadata/derived outputs may be considered separately, but its source videos are not approved for training. It is not an accident/hazard-labelled dataset in its ordinary-driving subset.

**Málaga Urban**
- Official page: https://www.mrpt.org/MalagaUrbanDataset
- CC BY 4.0; real urban car sequence, stereo + five laser scanners, GPS/IMU, 36.8 km. Useful for SLAM/geometry transfer, not hazard prediction ground truth or scooter validation.

### 2.6 PUI89 AI Step-Through Scooter

**BDMCPF motorcycle POV**
- HF card: https://huggingface.co/datasets/hamimmahmud0/BDMCPF
- The card displays CC BY 4.0 and describes Bangladesh motorcycle ride POV footage. However, the uploader's authority to grant rights in the underlying video, participant consent, source recording provenance and per-file terms are not independently verified. The repository contains a very small file inventory relative to the claimed video size. HOLD; do not download or train.

**RideSafe-400**
- https://huggingface.co/datasets/pangjing/RideSafe-400
- Dataset card lists CC BY-NC-SA terms and the Hugging Face viewer has a class/schema error. It is also about helmet/passenger compliance rather than flood depth. EXCLUDE.

**MOTOR**
- https://huggingface.co/datasets/varunpaturkar/MOTOR
- Multi-view two-wheeler dataset with front/rear/helmet views, gaze and telemetry. Existing PUI89 inventory identifies its licence as non-commercial; therefore EXCLUDE unless an explicit commercial licence is obtained. Do not infer permission from public availability.

**FloodDepth-Retrieval (new 2026 prior work)**
- Paper: https://doi.org/10.1016/j.ijdrr.2026.106541
- Official code: https://github.com/angchen-dev/FloodDepth-Retrieval
- Repository root code licence: Apache 2.0.
- Bundled SAM3 component has a separate Meta SAM License; it is not covered by the root Apache licence.
- The method uses vehicle detection/segmentation and a rendered vehicle reference database; it reports a synthetic and real-world evaluation set, including human-adjusted image-based depth annotations.

**Critical limitation:** the paper's released data bundle is hosted separately, and the repository README does not establish the original source-media licence and commercial ML rights for the real-world evaluation images, retrieval images, vehicle models, HDRI and model weights. The paper's open-access status and the code's Apache licence do not license all those assets. Car/vehicle-waterline images are not scooter rider-view validation. HOLD all data assets pending per-asset rights verification. The SAM License is a separate custom agreement; review it independently before any model use.

**Decision:** no Scooter dataset approved. Continue with safe controlled rider-view collection design and measured shallow-water depth ground truth; never intentionally ride through hazardous floodwater.

## 3. Conditional candidate shortlist

These are not approved downloads. They are the only sources worth a next-stage exact-file audit based on the evidence found:

1. **NOMAD — BorealTC (CC0 1.0)**: upstream data-specific licence is clear and sensor modalities are relevant for transfer. Audit official file inventory, checksums, schema, dependencies and non-China origin before any intake.
2. **SUV — ZOD (CC BY-SA 4.0)**: commercial use explicitly permitted by publisher; request access only after founder approval. Confirm sensor hardware provenance and whether event labels support the intended study.
3. **Sentinel — GrandTour**: do not use until the ETH repository's non-commercial record and the project website's CC BY-SA statement are reconciled in writing.
4. **HOME — Oxford-IHM / EAVISE**: request written commercial ML permission before any download; no licence inferred.
5. **Coconut — new owner-generated orchard capture**: no third-party dataset in this screen passes both exact media rights and four-stage agronomic ground-truth gates.
6. **Scooter — new controlled owner-generated rider-view capture**: no existing source passes both video rights and measured water-depth requirements.

## 4. Actions actually performed

- Screened recent prior work for all six lead papers.
- Inspected official/primary dataset pages and selected licence records.
- Inspected upstream GitHub files for BorealTC and FloodDepth-Retrieval.
- Confirmed BorealTC's dataset-specific CC0 licence from its upstream data README.
- Found and recorded the GrandTour licence conflict.
- Identified clear exclusions: MIPT (non-commercial), HomeOccupancy (ESP32-C6 hardware fails PUI89 origin policy), Mendeley 4W/6W surface dataset (CC BY-NC), RideSafe-400 (CC BY-NC-SA), MOTOR (non-commercial), and CROWD underlying YouTube videos (not covered by CC BY 4.0 metadata licence).

## 5. Actions not performed

- No dataset, image, video, model weight or package downloaded.
- No gated access terms accepted; no contact details disclosed.
- No email, licence request or academic contact sent.
- No annotation, data split, training, inference or model evaluation run.
- No Actions, paid compute, subscription, cloud GPU, procurement or hardware purchase.
- No main-branch edits, merge or deployment.

## 6. Next execution gate

Proceed with a minimal local intake only for candidates that pass exact-file rights and origin checks. The first candidate to audit technically is BorealTC (not the malformed Hugging Face mirror); ZOD is second, but requires access approval. For the remaining products, prefer owner-generated datasets with signed commercial ML/publication rights and documented privacy/consent rather than weakening PUI89's rules.

**Status vocabulary:** RIGHTS PASS = the primary data-specific licence and source were found; CONDITIONAL = more checks/access remain; HOLD = missing or conflicting evidence; EXCLUDE = known policy conflict. No RIGHTS PASS in this document means a dataset is already trained, product-validated or approved for all uses.
