# PUI89 Global Deep Data Discovery — Wave 51
Date: 2026-12-09

## Scope
Wave 51 adds ten source-level leads and rights/access decisions for Coconut Harvest AI, Sentinel, SUV, Scooter and Shared AI Core. This wave prioritizes orchard fruit imagery, legged-robot contact/terrain sensing, and long-tail real-world dashcam video.

## PUI89 source and technology rules
- China-origin image/video/annotation/raw data may be screened for commercial use if exact rights, provenance, privacy, attribution and integrity pass.
- China-origin or China-controlled models, weights, cloud/compute, hardware, sensors, SDKs, robotics platforms and technology dependencies remain prohibited.
- No Kaggle, paid services, subscriptions, purchases or cloud GPU.
- Public availability, a paper, a CC badge, or a dataset landing page is not by itself proof that every underlying asset is cleared for commercial ML training.
- No binary datasets are committed to GitHub. The repository contains source registers and audit reports only.

## New candidates (10)
| ID | Source | Reported scale / modalities | Disposition |
|---|---|---|---|
| W51-001 | UAVLitchi | 5,000 images; 4,500 RGB + 500 multispectral; 83,250 litchi instances | CONDITIONAL — quarantine only; CC BY 4.0 record |
| W51-002 | MangoFruit-Detection | 1,030 RGB images; 1200×1600 | CONDITIONAL — quarantine only; CC BY 4.0 catalogue record |
| W51-003 | Mango Dataset (Single/Proximal/Far-Field) | 1,025 images with distance/view groups and labels | CONDITIONAL — quarantine only; CC BY 4.0 catalogue record |
| W51-004 | QCAT | Quadruped foot-force/contact sensors + IMU | CONDITIONAL — quarantine only; CSIRO catalogue states CC BY 4.0 and free access |
| W51-005 | Bangladesh Mango/Lychee/Jackfruit Leaf Disease | 9.85 GB ZIP; 39 expert-reviewed classes; field images | CONDITIONAL — quarantine only; verify exact archive and rights |
| W51-006 | CROWD Dashcam | 36,204 hours; 10,538 cities; 238 countries/territories | HOLD — underlying YouTube media rights not cleared for commercial training |
| W51-007 | Kled Consumer Dashcam | 1.2M+ clips; 100+ countries; ~180 TB; 720p–4K | HOLD — publisher advertises commercial training rights, but paid/contract access conflicts with no-purchase rule |
| W51-008 | TAIL | LiDAR, stereo, three RGB-D cameras, IMU, RTK-GPS, wheeled/quadruped kinematics | HOLD — exact commercial licence/access and platform provenance |
| W51-009 | SubT-MRS | Synchronized RGB, LiDAR, thermal, IMU and ROS bags; multiple robot types | HOLD — per-dataset rights and platform-specific terms |
| W51-010 | AGT-CV | 13,326 synchronized frames; 4 environments; 29 minutes; ~8,000 reviewed labels; aerial/ground modalities | HOLD — explicit commercial licence and platform audit |

## Priority findings
1. **UAVLitchi** is a strong orchard-transfer candidate because it includes RGB and multispectral imagery, fruit instances and natural-environment occlusion/overlap. It is aerial imagery and small 256×256 pixels, so it cannot substitute for ground-level coconut bunch images.
2. **MangoFruit-Detection** and **Mango Dataset** add ground fruit images and distance/view groupings. These may support scale/occlusion tests but are not coconut maturity ground truth.
3. **QCAT** is the clearest low-cost Sentinel candidate in this wave: the Australian research data catalogue states CC BY 4.0 and free access, with quadruped force/contact and IMU data. Confirm current CSIRO archive and metadata before quarantine.
4. **CROWD** has exceptional geographic breadth but the videos are sourced from YouTube. Research dataset access does not grant commercial reuse rights to underlying videos.
5. **Kled** advertises non-exclusive commercial training rights and contributor opt-in, but its corpus is a commercial licensing proposition, not verified as free. It remains HOLD under the no-paid-services/purchases rule.
6. **TAIL**, **SubT-MRS**, and **AGT-CV** offer high-value sensor fusion and off-road data; their exact licences, component provenance and platform constraints must be verified before any download.

## Source references
- UAVLitchi: https://data.mendeley.com/datasets/vb7xgdfjrv/1
- MangoFruit-Detection: https://data.mendeley.com/datasets/h99rgc5nk7/1
- Mango Dataset: https://data.mendeley.com/datasets/gcgrjvwmm2/1
- QCAT: https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263
- Bangladesh leaf disease dataset: https://data.mendeley.com/datasets/94srbmydkw/1
- CROWD: https://crowd-dataset.github.io/
- Kled: https://www.kled.ai/datasets/upload-your-dashcam
- TAIL: https://tailrobot.github.io/
- SubT-MRS: https://superodometry.com/datasets
- AGT-CV: https://www.cs.drexel.edu/imaple/AGT-CV/

## Required acquisition protocol
Explore official publisher and canonical version → Screen exact commercial rights and source media rights → verify capture geography, contributor authority, platform/hardware provenance and privacy → only then quarantine no-cost eligible files → checksum and manifest → archive/file/PII/duplicate/label scans → leakage-resistant train/validation/test split → Founder approval → training.
For video, split by drive/person/vehicle/source recording, not adjacent frames. For orchards, split by orchard/tree/session, not random crops. Keep fruit species and maturity ontologies distinct.

## Execution evidence boundary
- Candidate records added in Wave 51: 10.
- Newly approved training datasets: 0.
- Binary images/videos/sensor archives downloaded or ingested: 0.
- Archive, privacy, integrity, duplicate and annotation scans: 0.
- PUI89 training/test/validation/evaluation runs: 0.
- No paid services, subscriptions, purchases, cloud GPU, Actions, merge or deployment.
- Changes are documentation/register-only on `docs/pui89-global-data-discovery-wave51b`; a Draft PR is opened for review.
