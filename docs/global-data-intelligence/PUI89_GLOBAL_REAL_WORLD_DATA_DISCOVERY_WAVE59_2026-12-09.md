# PUI89 Wave 59 — Daily Global Real-World Dataset Discovery
Date: 2026-12-09
Status: DOCUMENTED / NOT YET VERIFIED BY DATA DOWNLOAD OR TESTING

## Search outcome
This wave screened additional real-world sources against PUI89's six products and twelve topics. It is discovery and source screening only. No binary files were downloaded and no training, testing, validation or evaluation was run.

## New candidate register

| ID | Source | Topics | Real data and modalities | Rights / decision | Next step |
|---|---|---|---|---|---|
| W59-001 | FruitTrackDB (Korea; AIHub records 71700/71697) | P01-P02 transfer; P07-P08 transfer; P09-P10 transfer | Four orchard crops (apple, pear, grape, mandarin); 360-degree cameras, RGB-D, LiDAR, RTK-GPS, IMU; 2D boxes, 3D cuboids and segmentation. | HOLD: dataset access requires AIHub registration; dataset-level commercial licence and access conditions not verified. Not coconut ground truth. | Inspect AIHub terms, exact release/file inventory, crop labels, privacy and commercial ML rights. |
| W59-002 | CEAR quadruped dataset | P05-P06; P03-P04/P07-P08 transfer | >100 real sequences, event camera, RGB-D, IMU, LiDAR, joint encoders, MoCap/SLAM poses; raw RGB/depth, event files, ROS bag LiDAR and joint time series; indoor/outdoor and multiple gaits. | HOLD: official download page confirms file structure but no clear dataset-level commercial licence found. | Locate explicit data licence and any third-party platform/hardware restrictions; verify release version and hashes before intake. |
| W59-003 | Oxford Indoor Human Motion (Oxford-IHM) | P03-P04; P07-P08 transfer | ~60 min ROS bags; static and robot-mounted RGB-D; motion-capture human trajectories at 100 Hz; obstacle/sensor positions and laser maps. | HOLD: rights and privacy terms not verified. | Verify official data agreement, consent, redistribution and commercial model training terms. |
| W59-004 | DROID | P03-P04 transfer; P07-P08 transfer | 350 hours, 76k trajectories, 564 real scenes; stereo views, robot actions/proprioception and language; home, office and lab. Manipulation-focused, not mobile navigation ground truth. | CONDITIONAL: CC BY 4.0 reported by dataset authors/secondary dataset catalogue; verify canonical repository licence and any video/participant restrictions. | Pin canonical release and licence; inspect data composition and privacy before selecting small pilot. |
| W59-005 | CMHT Autonomous Dataset | P09-P10; P11 transfer | >9,000 synchronized frames, RGB/IR, LiDAR, mmWave radar, GPS/IMU, raw ROS2 bags and 3D tracklets; rain/night and urban/highway scenes. | CONDITIONAL / HOLD: secondary catalogue reports dataset files CC0, while paper has separate CC BY licence. Original FRDR data record must confirm CC0 scope and conditions. | Verify FRDR dataset record and file terms directly; do not rely on paper licence or secondary index. |
| W59-006 | NVIDIA PhysicalAI Autonomous Vehicles | P09-P10 | 1,700 hours, 306,150 20-second clips, 25 countries/2,500+ cities; cameras, LiDAR and radar on subsets. | HOLD: specific AV dataset agreement restricts purpose, prohibits redistribution, and expires 12 months after initial download. Also review vendor/technology dependency exclusion before any consideration. | No intake until Founder/legal review of exact agreement, dependency policy and retention/expiry consequences. |
| W59-007 | NavWareSet | P03-P04; P07-P08 transfer | Real indoor social navigation; LiDAR, RGB-D, video, odometry, annotated human positions and trajectories; 192+ minutes interaction, 172+ minutes trajectories, 1,000+ human tracks. | HOLD: official page describes data access but dataset-level commercial rights, privacy/consent and third-party components not verified. | Inspect linked download portal terms, dataset licence, consent and file manifest. |
| W59-008 | MolmoAct Dataset | P03-P04 transfer; P07-P08 transfer | 10,000+ real robot trajectories, household/tabletop, two scene views plus wrist camera, RGB, proprioception, actions and language; approx. 814 GB. Manipulation tasks, not human-aware mobile navigation. | CONDITIONAL: CC BY 4.0 reported; verify canonical AI2 dataset repository terms and privacy/consent for home footage. | Metadata-only inspection and small-scope file plan after rights verification; no bulk download. |

## Corrections and exclusions
- TreeScope is useful orchard LiDAR/IMU/GPS/RGB-D/thermal with tree-stem ground truth, but its stated licence is CC BY-NC-SA 4.0. REJECT for PUI89 commercial training.
- Realsee3D public access remains research-only; commercial use requires separate licensing. REJECT absent a written commercial grant.
- V2X-Radar is recorded in mainland China; it may be considered as data under the user's data-origin exception, but its exact dataset licence and provenance must be checked. No China-origin model, weights, hardware, SDK, cloud or platform dependency may be adopted.
- RawRipe remains HOLD: repository CC BY 4.0 does not prove original image asset rights, and two maturity classes do not satisfy coconut four-colour labels.
- CEAR paper's IEEE publication rights do not automatically grant commercial rights to the dataset files.

## Per-topic status

| Topic | Status | Evidence position | Critical missing evidence |
|---|---|---|---|
| P01 Coconut maturity | NOT ENOUGH | Transfer orchard datasets exist. | Commercially cleared coconut bunch imagery with four colour classes, expert labels, seasonal/lighting diversity and independent test labels. |
| P02 Coconut target detection/3D cut localization | NOT ENOUGH | Orchard RGB-D/LiDAR and generic fruit datasets provide partial transfer. | Coconut bunch instances, peduncle/cut-point annotations, calibrated depth/3D pose, range/height and measured harvest outcomes. |
| P03 Indoor hazard perception | NOT ENOUGH | Oxford-IHM, NavWareSet and DROID provide partial indoor data. | Commercially cleared privacy-safe hazard datasets with object/hazard ground truth in relevant non-private common areas. |
| P04 Human-aware navigation/safe-hold | NOT ENOUGH | Oxford-IHM/NavWareSet have human trajectories and robot sensing. | Safe/unsafe interaction labels, near-miss and stop outcomes, dynamic people/pet/object edge cases, rights and privacy. |
| P05 Quadruped terrain perception | NOT ENOUGH | CEAR and GrandTour offer rich multimodal quadruped data; QCAT offers force/IMU. | Verified commercial rights and terrain-contact/foot-slip labels with synchronized RGB/video and measured terrain properties. |
| P06 Stability/recovery | NOT ENOUGH | CEAR has gaits and joint/IMU data; GrandTour has proprioception. | Real perturbation, balance-loss, fall and recovery sequences with outcome labels and product-relevant dynamics. |
| P07 NOMAD traversability | NOT ENOUGH | Indoor RGB-D/navigation sources are transferable. | Compact four-wheel platform recordings across thresholds, curbs, ramps, gaps and clutter with calibrated geometry. |
| P08 NOMAD wheel/terrain interaction | NOT ENOUGH | Generic robot action/proprioception sources are partial. | Wheel speed/current/torque, slip, payload/COM, obstacle negotiation and failure labels for suitcase-scale mobility. |
| P09 SUV road-hazard perception | NOT ENOUGH | ZOD, FZI-AURA and CMHT offer multimodal road data. | Rights-cleared product-relevant hazard labels, water depth/friction, adverse-condition and independent test evidence. |
| P10 SUV evidence-grounded temporal reasoning | NOT ENOUGH | Longitudinal driving datasets support temporal context. | Ground-truth evidence provenance, uncertainty/OOD labels, calibrated confidence and decision-quality annotations. |
| P11 Scooter flood/rider risk | NOT ENOUGH | Indi2Go candidate and road datasets offer traffic context. | Rights-cleared scooter-specific water-depth, traction, rider dynamics and measured risk outcomes. |
| P12 Scooter predictive mobility | NOT ENOUGH | Two-wheeler clips and generic robot action data are partial. | Commercially cleared synchronized scooter speed, steering, throttle, braking, IMU, wheel state and outcome sequences. |

## Trust gate
No topic may be marked ENOUGH — READY FOR NEXT STAGE until: exact commercial rights are documented; source/version/provenance are pinned; privacy and consent are resolved; raw-file schema/calibration/checksums pass; task labels and ground truth fit the topic; representative operating-domain coverage and independent split are available; and Founder approval for intake is recorded.

## Execution truth
- No dataset binaries downloaded.
- No archive scans run.
- No model training, testing, validation or evaluation run.
- No training approval issued.
- No paid service, purchase, cloud GPU, GitHub Actions, merge or deployment initiated.
- This report is a source-screening register, not legal advice or proof of licence approval.
