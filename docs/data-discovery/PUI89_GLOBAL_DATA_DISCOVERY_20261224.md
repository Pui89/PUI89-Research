# PUI89 Global Real-World Data Discovery — 2026-12-24

## Scope and evidence boundary
Discovery-only review for the six products and canonical topics P01–P12. Public metadata was searched on 2026-12-24. No binaries were downloaded, no archive contents inspected, no checksums independently computed, no training/tests/evaluation performed, and no dataset or training approval granted. Search snippets and public dataset cards are discovery evidence, not file-level verification.

## New candidates and decisions

| Candidate | Publicly stated evidence | Decision | Topic fit / unresolved gate |
|---|---|---|---|
| Coconut tree crown, Mendeley Data (2022; CC BY 4.0) | 400 RGB 512×512 images; daylight; handheld DSLR; commercial plantation; varied viewpoints/lighting. https://data.mendeley.com/datasets/w4t73tvrf8/1 | CONDITIONAL-HOLD | P01 contextual canopy imagery only. No maturity-stage labels, fruit/peduncle geometry or harvest outcome shown in metadata. |
| Coconut harvesting, Roboflow Universe (version 1; CC BY 4.0 stated) | 55 images; classes coconut, coconut stem and Coconut-harvesting. https://universe.roboflow.com/vishnupriya-a-v-s-workspace/coconut-harvesting | CONDITIONAL-HOLD | P01/P02 preliminary candidate only. Dataset-level ownership, source-image provenance, exact export inventory, annotation quality and commercial reuse rights need confirmation. Do not use hosted inference/API or model. |
| Longan cluster RGB-D weight estimation, AlmaDL (2026; CC BY 4.0 stated) | 51 clusters; RealSense D435i; in-situ partial RGB-D views; harvested clusters weighed 0.64–3.28 kg in two commercial orchards in Samut Sakhon, Thailand, Feb–Mar 2026. https://amsacta.unibo.it/id/eprint/9240/ | CONDITIONAL-HOLD | Strong adjacent-method analogue for P02 (partial visibility, RGB-D and measured harvest weight), not coconut labels. Verify per-file rights, data inventory and metadata. |
| AGHRI (Version 4; CC BY 4.0 stated) | 65 sequences, ~70 GB, 10 participants; ZED RGB-D, three fisheye cameras, Livox Mid-360; 154,002 2D and 27,311 3D human boxes; recorded Oct–Nov 2024. https://repository.lincoln.ac.uk/articles/dataset/AGHRI_A_dataset_for_multimodal_robot_perception_of_humans_in_agricultural_and_off-road_environments/32982638 | CONDITIONAL-HOLD | P04; possible P05 context. Human privacy/consent, exact package inventory, sensor dependencies and licence application to every file need review. |
| QCAT legged-robot terrain classification (CSIRO; CC BY 4.0 stated) | DyRET quadruped; four 3-axis foot force sensors plus Xsens MTI-30 IMU; six labelled surfaces: concrete, grass, gravel, mulch, dirt, sand. https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263 | CONDITIONAL-HOLD | P05/P06. Promising terrain/foot-contact signals; confirm original platform/sensor provenance, raw file inventory and exact commercial rights. |
| GrandTour / ANYmal D | Official site states CC BY-SA 4.0, commercial use permitted; 49+ environments, 150k images, 40k LiDAR clouds, multi-camera/depth/IMU/proprioception/RTK-GPS. https://grand-tour.leggedrobotics.com/ | CONDITIONAL-HOLD | P05/P06. Preserve previously identified conflict with ETH Research Collection's non-commercial rights statement; no use until rights holder resolves it in writing. |
| Two-wheeler dynamics dataset (Politecnico di Milano; Zenodo v1, 2026-02-02) | Energica Eva Ribelle with IMU, wheel speed, optical sensor, GNSS, two front cameras, LiDAR, steering/suspension sensors, traction/brake/steer measurements and slip/attitude estimates. Record is Dataset Restricted. https://zenodo.org/records/18460049 | CONDITIONAL-HOLD — access blocked | P12 analogue. Exact access and commercial licence not public; do not request paid access or infer permission. |
| Wheels4Wheels scooter telemetry | 175 ride files, ~122 h JSON telemetry (~1.1 GB) and >162k JPEG frames (~13 GB); May 2025 campaign. https://wheels4wheels.com/Get_Involved | CONDITIONAL-HOLD | P11/P12. Dataset available by request; MIT applies to software, not necessarily dataset. Need explicit commercial data licence, privacy basis, capture metadata and schema. |
| Realsee3D | Real RGB-D panorama and predicted real-scene segmentation; synthetic scenes/modalities separately described. Research Data Usage Agreement; commercial use requires separate licence. https://dataset.realsee.ai/ | REJECT for current zero-cost commercial-use gate | P03 only as potential indoor geometry reference. Academic/research-only access and separate commercial licensing; do not mix real and synthetic records. |
| QuadSLAM / Unitree Go2 | LiDAR, IMU, joint/contact signals and motion recovery sequences; captured on Unitree Go2. https://github.com/EN3D-Lab/Quadruped-SLAM-dataset | REJECT | P05/P06 excluded because China-origin/controlled robot platform dependency violates PUI89 policy, regardless of dataset licence. |
| DIML RGB+D | Indoor Kinect and outdoor ZED RGB-D images; terms explicitly prohibit commercial use. https://dimlrgbd.github.io/ | REJECT | P03/P04 non-commercial restriction. |

## Prior candidates retained without re-approval
- CitrusFarm and IRRIWELL_LA remain CONDITIONAL-HOLD as orchard multimodal analogues, not coconut-specific ground truth.
- TreeScope remains REJECT because CC BY-NC-SA is incompatible with commercial use.
- Wheels4Wheels software MIT does not establish data rights.
- GrandTour remains on hold pending resolution of conflicting rights statements.

## Topic coverage and material gaps

| Topic | Status | Material missing evidence |
|---|---|---|
| P01 Coconut maturity/harvest perception | NOT ENOUGH | Coconut-specific maturity labels tied to independently measured maturity/harvest outcomes; broad cultivars, lighting and viewpoints. |
| P02 Coconut 3D harvesting | NOT ENOUGH | Coconut RGB-D/3D geometry, peduncle/cut-point ground truth and measured harvesting outcomes. |
| P03 AI HOME perception | NOT ENOUGH | Rights-cleared real indoor hazards with reliable labels, depth/geometry and privacy evidence. |
| P04 Human-aware indoor navigation | NOT ENOUGH | Privacy-cleared synchronized human trajectories, robot observations and safe-stop/near-miss outcomes. AGHRI is agricultural, not home-specific. |
| P05 Sentinel terrain perception | NOT ENOUGH | Approved non-China platform data with terrain labels and verified sensor calibration/provenance. |
| P06 Sentinel stability/recovery | NOT ENOUGH | Rights-cleared synchronized contact/IMU/joint data with labelled slip, disturbance, loss-of-balance and recovery events. |
| P07 AI NOMAD traversability | NOT ENOUGH | Four-wheel suitcase-scale robot recordings over thresholds, ramps, gaps and mixed surfaces. |
| P08 AI NOMAD wheel interaction | NOT ENOUGH | Wheel torque/current, encoder, contact and slip measurements under controlled loads and obstacles. |
| P09 SUV world perception | NOT ENOUGH | Commercially usable real road scenes across weather, lighting, terrain and flood conditions with reliable labels. |
| P10 SUV safety prediction | NOT ENOUGH | Time-synchronized hazards, measured outcomes, uncertainty and event-level ground truth. |
| P11 Scooter flood/road hazard | NOT ENOUGH | Scooter-mounted imagery synchronized with independently measured water depth, road state and safe/unsafe outcomes. |
| P12 Scooter dynamics | NOT ENOUGH | Commercially licensed synchronized camera/IMU/GNSS/wheel/steering/brake/torque data; current two-wheeler candidate is restricted. |

No topic satisfies the stopping rule. No “ENOUGH — READY FOR NEXT STAGE” declaration is made.

## Gates and execution status
- Gate A (exact commercial rights, provenance, privacy basis): NOT PASSED.
- Gate B (technical integrity, file-level inventory/checksums, capture conditions, labels and task fit): NOT PASSED.
- Founder training approval: NOT GRANTED.
- Discovery records: DOCUMENTED.
- Binary downloads, archive scans, SHA-256 verification, training, tests and independent evaluation: NOT PERFORMED / NOT YET VERIFIED.
- Real, synthetic, simulated and generated data remain separate. No synthetic or generated data is counted as real-world coverage.
- No Kaggle, paid services, purchases, cloud GPU, GitHub Actions, main-branch edits, merge or deployment.

## Next high-value discovery targets
1. Coconut-specific RGB-D/3D harvest recordings with measured maturity, peduncle and harvest outcome labels.
2. Commercially usable four-wheel mobile robot telemetry with torque/current, wheel encoders and obstacle outcomes.
3. Rights-cleared indoor RGB-D hazard and human-navigation recordings.
4. Non-China quadruped contact/IMU datasets with slip and recovery event labels.
5. Scooter/road datasets with explicit dataset-level commercial rights and synchronized water-depth or vehicle-dynamics measurements.
