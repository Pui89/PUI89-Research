# PUI89 Wave60 — Gap-Focused Global Real-World Data Discovery
Date: 2026-12-09
Status: DOCUMENTED — candidate screening only

## Scope
Continue the six-product / twelve-topic discovery with priority on the remaining weak evidence areas: coconut bunch maturity and harvest geometry (P01-P02), dynamic indoor navigation (P03-P04), real quadruped terrain and contact sensing (P05-P06), compact wheeled mobility (P07-P08), road-scene world modelling (P09-P10), and two-wheeler perception / dynamics / water hazards (P11-P12).

## Important boundaries
- This wave records source discovery and preliminary screening only.
- No dataset binaries were downloaded; no archive scans, annotations, training, tests, validation or evaluation were performed.
- A paper's licence is not the dataset licence. A repository code licence is not the dataset licence.
- Keep real-world data separate from simulation and synthetic data.
- China-origin data may be considered under the data-origin exception, but China-origin / China-controlled models, weights, hardware, sensors, SDKs, cloud, compute and robotics technology remain excluded.
- No Kaggle, paid services, purchases, cloud GPU, GitHub Actions, main-branch edits, merges or deployments.
- Do not promote any candidate to training-approved status until exact file-level rights, provenance, privacy, integrity and task fit pass Gate A and Gate B, followed by Founder approval.

## New / refreshed candidate screening

| ID | Candidate | Relevant topics | Evidence found | Preliminary decision | Main blocker / next gate |
|---|---|---|---|---|---|
| W60-001 | Indi2Go scooter-centric 360° dataset | P09-P12, especially P11-P12 | Approximately 9 hours of scooter recordings; 1,080 scenes from 69 recordings; 59,657 timestamped six-camera keyframes and about 1.43M images including sweeps; calibrated cameras; GPS/IMU/VIO ego poses; recording-disjoint splits. | CONDITIONAL-HOLD | Strong task fit, but verify exact dataset licence, commercial training rights, release files, privacy and any third-party component rights. |
| W60-002 | Smartphone IMU/GNSS dataset of urban 50cc scooter riding (Mendeley) | P11-P12 | 26 anonymised rides; 184.7 minutes / 81.6 km after privacy trimming; 10ms nominal inertial streams, ~1Hz GNSS, scooter-frame IMU transformation and ride inventory. | HOLD | Dataset terms/licence and commercial ML rights not established from the landing page. No images/video; telemetry-only. |
| W60-003 | Wheels4Wheels Bolt scooter phototelemetry | P09-P12 | Access-by-request dataset; about 122 hours telemetry across 175 rides plus ~13GB / 162,000+ JPEG frames sampled around every five seconds. | HOLD | MIT applies to software, not automatically to dataset. Need written dataset rights, commercial use, privacy/consent, provenance and retention terms. |
| W60-004 | Coconut Bunch Intelligence System (2026 conference paper) | P01-P02 | Paper reports 3,000 labelled coconut images across four maturity categories and 240 annotated bunch images for nut counting. | HOLD | Underlying Roboflow dataset URL, image provenance, exact class mapping, label quality and dataset-level commercial licence not verified. Four categories do not yet match PUI89's Light Green / Dark Green / Yellow / Brown ground truth. |
| W60-005 | Orange Fruit and Peduncle RGB-D v2 (Zenodo) | P02 transfer only | Official record describes orchard RGB-D imagery, fruit/peduncle annotations, physical measurements and harvest outcomes; CC BY-SA 4.0 reported. | CONDITIONAL-HOLD | Citrus is transfer data, not coconut ground truth. Verify exact files, RGB-depth pairing, annotation schema and ShareAlike implications for model derivatives/distribution. |
| W60-006 | THUD++ dynamic indoor robot dataset | P03-P04, P07-P08 transfer | 90,000+ RGB-D frames, 20M+ annotated objects, 6,000+ pedestrian trajectories; real and synthetic components plus emulator. | HOLD | Exact dataset file licence and commercial rights unresolved; split real/synthetic data and validate privacy. |
| W60-007 | TAIL terrain-aware multimodal SLAM dataset | P05-P08 transfer | LiDAR, stereo camera, ground-facing RGB-D, IMU, RTK-GPS and wheeled/quadruped kinematics in deformable granular terrain. | HOLD | Dataset-level commercial licence, download terms, platform/robot provenance and file inventory need verification. |
| W60-008 | QuadSLAM quadruped SLAM dataset | P05-P06 | Leg kinematics, joint encoders, contact sensors, IMU and LiDAR across uneven natural terrain, grass, leaf litter, concrete, slopes, stairs and indoor/outdoor areas. | HOLD | Exact dataset licence, raw sensor release, provenance and commercial rights not verified. |
| W60-009 | QCAT DyRET terrain classification dataset | P05-P06 | CSIRO record reports CC BY 4.0; four leg-end force sensors plus IMU; useful for contact/terrain and proprioception pipeline tests. | CONDITIONAL PASS — RIGHTS/METADATA ONLY | No RGB/video and narrow scale; not sufficient alone for visual terrain perception. Confirm the original record and file metadata before intake. |
| W60-010 | MOTOR two-wheeler rider behaviour dataset | P11-P12 | 1,629 sequences, 25+ hours, multi-view video, gaze and GPS/accelerometer/gyroscope telemetry. | REJECT for commercial PUI89 training | Dataset card states CC BY-NC 4.0 / research-only. Do not use for commercial training absent a separate commercial grant. |
| W60-011 | Real Track Experiment Dataset for Motorcycle Rider Behavior and Trajectory Reconstruction | P11-P12 transfer | Open data article describes motorcycle trajectory and rider behaviour experiments, with emphasis on two-wheeler dynamics and cornering. | HOLD | Need primary repository, exact raw-data inventory, dataset-level licence and commercial-use permission. Article open access is not sufficient. |
| W60-012 | Personal mobility vehicle regular-riding and fall-event dataset | P11-P12 transfer | Data article describes regular riding and fall events for personal mobility vehicles. | HOLD | Need exact dataset files, vehicle type, modalities, rights, commercial terms and transfer relevance to a petrol-primary mild-hybrid scooter. |

## Topic-level sufficiency decision

| Product | Topics | Status | Why not yet enough |
|---|---|---|---|
| Coconut Harvest AI | P01-P02 | NOT ENOUGH | No approved coconut-specific four-stage image set with expert labels; no verified coconut RGB-D / 3D bunch and cut-point ground truth. |
| AI HOME | P03-P04 | NOT ENOUGH | Dynamic indoor datasets are promising, but exact commercial rights/privacy and deployment-relevant privacy-preserving labels remain unresolved. |
| PUI89 Sentinel | P05-P06 | NOT ENOUGH | GrandTour and QCAT are useful conditional sources, but no approved combined visual + terrain + contact + recovery corpus and no PUI89-specific failure labels. |
| AI NOMAD | P07-P08 | NOT ENOUGH | Need commercially cleared real compact four-wheel robot sequences for curb/threshold/wheel-terrain interaction and mobility failure. |
| PUI89 AI Global SUV | P09-P10 | NOT ENOUGH | Several broad driving datasets remain conditional/restricted; need approved multimodal real-road temporal data and safety-critical evidence labels. |
| PUI89 AI Step-Through Scooter | P11-P12 | NOT ENOUGH | Indi2Go is promising but rights are unresolved; MOTOR is non-commercial; scooter telemetry sources need commercial rights and wet/flood-road coverage. |

## Intake / training / evaluation counts for this wave
- New binaries downloaded: 0
- Archives scanned: 0
- Datasets approved for training by this wave: 0
- Training runs: 0
- Independent tests / validation / evaluations: 0
- Topics declared ENOUGH — READY FOR NEXT STAGE: 0

## Next actions
1. Resolve exact commercial rights for Indi2Go, Mendeley scooter telemetry, Wheels4Wheels, THUD++, TAIL and QuadSLAM.
2. Retrieve the primary dataset release and rights statement for the 2026 coconut bunch paper; do not infer that the paper's publication rights cover its images.
3. Prioritize coconut field data acquisition/annotation with expert ground truth for the four PUI89 maturity classes and 3D bunch/cut-point geometry.
4. For two-wheelers, prioritize cleared scooter-mounted multi-view imagery plus synchronized ego-motion, then separate wet/flood-water depth evidence from generic road-scene data.
5. Only after rights and privacy pass, add exact release/version/file hashes to the intake manifest and use the offline archive preflight tool.

## Sources
- Indi2Go paper / dataset description: https://arxiv.org/abs/2611.35802
- Mendeley scooter IMU/GNSS dataset: https://data.mendeley.com/datasets/ydxdfm547d/1
- Wheels4Wheels dataset access: https://wheels4wheels.com/Get_Involved
- Coconut Bunch Intelligence System paper: https://ieeexplore.ieee.org/abstract/document/11497814
- Orange Fruit and Peduncle RGB-D v2: https://zenodo.org/records/23199294
- THUD++ Scientific Data article: https://www.nature.com/articles/s41597-026-07993-8
- TAIL dataset: https://tailrobot.github.io/
- QuadSLAM dataset: https://github.com/EN3D-Lab/Quadruped-SLAM-dataset
- QCAT CSIRO data record: https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263
- MOTOR dataset card (CC BY-NC 4.0): https://huggingface.co/datasets/varunpaturkar/MOTOR
- Motorcycle rider trajectory data article: https://www.sciencedirect.com/science/article/pii/S2352340924009880
- Personal mobility riding/fall data article: https://www.sciencedirect.com/science/article/pii/S2352340925004111
