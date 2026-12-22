# PUI89 Global Deep Data Discovery — Wave 52
Date: 2026-12-09

## Purpose
Wave 52 deepens the search from general catalogue entries to direct publisher repositories for ground-robot perception, quadruped sensing, real ROS bag sequences and structured road-user data. Six new records are appended to the global source register.

## PUI89 gates
- Commercial use must be explicitly supported by the exact dataset/archive licence and any underlying media rights.
- China-origin images/videos/raw data may be considered if individually rights-cleared. China-origin or China-controlled models, weights, compute/cloud, sensors, hardware, SDKs and robotics platforms remain prohibited.
- No Kaggle, paid services, subscriptions, purchases or cloud GPU.
- Public access and a paper citation do not establish commercial training rights.
- No binary files are committed in this wave. The work is a source register and decision record only.

## New records
| ID | Dataset | Scale / modality | Decision |
|---|---|---|---|
| W52-001 | TartanGround | 878 trajectories; 1.44M+ samples; 17.9 TB; RGB stereo, depth, LiDAR, IMU, occupancy and quadruped proprioception | CONDITIONAL — CC BY 4.0 stated; platform provenance and practical subset/access hold |
| W52-002 | GrandTour | 150k images; 40k LiDAR clouds; 49+ environments; extensive camera/depth/IMU/proprioception/RTK | HOLD — CC BY-SA 4.0; ShareAlike implications and platform audit |
| W52-003 | Husky UAL LiDAR-Inertial | 6 sequences; 5.8 km; ROS 2 bags, LiDAR, stereo, IMU, wheel odometry, RTK-GNSS | CONDITIONAL — CC BY 4.0 stated; official archive and platform audit |
| W52-004 | MVSim-LIO | 15 simulated worlds; 30 trajectories; 20.1 km; LiDAR + 200 Hz IMU | CONDITIONAL — simulation-only regression/validation, not real-world training data |
| W52-005 | CROWD structured index/annotations | JSONL index, mapping, validation and detection/tracking CSVs; 75,147 segments in archived release description | CONDITIONAL PASS — structured data only; no underlying YouTube video rights |
| W52-006 | ICRA 2026 LRC Arena | Two ROS 2 bag sequences; LiDAR, IMU, robot state | HOLD — uses Unitree A2 Pro; China-controlled robot platform prohibited by PUI89 |

## Key distinctions
### TartanGround
The publisher describes 878 trajectories and more than 1.44 million samples, with RGB stereo, depth, semantic segmentation, optical flow, LiDAR, IMU, poses, occupancy maps and quadruped proprioception. The dataset card states CC BY 4.0. However, the full release is reported as 17.9 TB. Do not initiate a full download. First identify a small no-cost subset and audit each platform/record for China-origin or China-controlled technology.

### GrandTour
GrandTour is unusually rich: 150k images, 40k LiDAR point clouds and extensive synchronized sensors across 49+ environments. Its dataset licence is CC BY-SA 4.0, not plain CC BY 4.0. Commercial use is stated, but ShareAlike obligations may affect adaptations and distribution; keep on HOLD pending legal review and platform provenance checks.

### Husky UAL
This is a more manageable real-world candidate: six sequences and 5.8 km of ROS 2 bag data with LiDAR, stereo, IMU, wheel odometry and RTK-GNSS ground truth. Publisher states CC BY 4.0. It is the preferred candidate in this wave for a no-cost, real multimodal robotics intake pilot, subject to archive, rights, privacy and platform verification.

### MVSim-LIO
The benchmark is simulated, not captured field data. It may support deterministic algorithm regression and controlled validation, but it must be labelled synthetic and never counted as real-world training evidence.

### CROWD
Correct the previous broad interpretation: the CC BY 4.0 permission covers CROWD's structured index, annotations and derived outputs, not the underlying YouTube video footage. Use only the structured deposit under its licence. Do not download linked videos for commercial training without separate video rights.

### ICRA 2026 LRC Arena
The catalogue lists CC BY 4.0, but the recordings were captured using a Unitree A2 Pro. The data licence does not override PUI89's ban on China-controlled robot platforms and technology dependencies. Keep on HOLD; do not intake platform-specific records.

## Direct source references
- TartanGround: https://huggingface.co/datasets/theairlabcmu/TartanGround
- GrandTour: https://grand-tour.leggedrobotics.com/
- Husky UAL / MVSim-LIO: https://w3.ual.es/~jlblanco/datasets/
- CROWD download and scope: https://crowd-dataset.github.io/download/
- ICRA 2026 LRC Arena: https://doi.org/10.5281/zenodo.23002951
- QCAT (prior-wave candidate, official open licence and free access stated): https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263

## Recommended next execution
1. Prioritize a small official Husky UAL ROS2 archive or sample if directly accessible at no cost.
2. Prioritize QCAT official CSIRO archive, confirming its licence and sensor metadata.
3. For TartanGround, request/identify a small no-cost sample; do not attempt 17.9 TB.
4. Use CROWD structured files only; separate metadata/annotations from source video rights.
5. Keep GrandTour on legal/platform HOLD; exclude ICRA Unitree platform data.
6. For any permitted archive: checksum → malware/archive safety scan → file inventory → metadata/annotation validation → privacy/provenance audit → duplicate/leakage checks → Founder approval → training.

## Execution evidence boundary
- New source records added in Wave 52: 6.
- Binary datasets downloaded/ingested: 0.
- Archive, malware, privacy, integrity, duplicate and annotation scans: 0.
- Training, test, validation and evaluation runs: 0.
- No paid services, purchases, cloud GPU, GitHub Actions, merge or deployment.
- Documentation/register-only branch; Draft PR for Founder review.
