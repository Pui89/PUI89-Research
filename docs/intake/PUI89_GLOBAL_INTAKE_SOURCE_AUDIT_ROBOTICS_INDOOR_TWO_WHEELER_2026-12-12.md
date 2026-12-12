# PUI89 Global Intake Source Audit — 2026-12-12 (Robotics, Indoor RGB-D & Two-Wheeler Video)

## Scope and decisions

Three additional public source leads were screened. These are metadata-stage candidates only. No media bytes were copied or downloaded during this update; download and training authorization remain NO for all three.

| ID | Candidate | Initial decision | Relevance | Blocking gate |
|---|---|---|---|---|
| INT-055 | THUD++ Dynamic Indoor Scene Dataset, Zenodo v1 | CONDITIONAL | AI HOME real indoor RGB-D; Shared AI Core detection, segmentation and SLAM | Separate real from synthetic, 34.6 GB total, privacy and exact file scope |
| INT-056 | ICRA 2026 Legged Robot Challenge Arena Dataset | HOLD | Sentinel LiDAR/IMU terrain-aware navigation and localization | Direct Zenodo record and exact ROS bag inventory not yet verified |
| INT-057 | Motorcycle Riders Behavior Study, France | CONDITIONAL | Scooter rider-behaviour and temporal road-safety research | Exact video viewpoint, consent/privacy and file-level licence review |

## Source evidence

- INT-055: https://zenodo.org/records/18459791 — Zenodo v1 lists CC BY 4.0 and 34.6 GB total: RGB-D.zip 20.0 GB, Unity emulator 14.6 GB, README 6.4 kB and trajectory ZIP 419.4 kB. The accompanying Scientific Data article reports over 90,000 RGB-D frames across eight real and five synthetic scenes. The real component was captured on a mobile robot in campus indoor scenes; synthetic and real content must remain separate.
- INT-056: https://doi.org/10.5281/zenodo.23002951 — NLM Dataset Catalog entry identifies the ICRA 2026 Legged Robot Challenge Arena Dataset, CC BY 4.0, two ROS 2 bag sequences from nine challenge lanes, LiDAR, IMU and robot state. The original Zenodo record and exact file inventory remain to be checked; therefore HOLD.
- INT-057: https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi:10.57745/33XGMP — French Recherche Data Gouv search record identifies DOI 10.57745/33XGMP, authors at Université Paris-Saclay/ENS Paris-Saclay/CNRS, one 281.8 MB MKV and Etalab Open Licence 2.0. Exact file content, camera viewpoint, consent and privacy remain unverified.

## PUI89 policy application

1. China-origin real-world media and raw sensor recordings are eligible as data under the approved data-origin rule. China-origin/control models, weights, cloud/compute, hardware, sensors, robots, SDKs and technology dependencies remain excluded from PUI89 sourcing and product dependencies.
2. INT-055's Chinese campus capture origin and PUDUbot2 capture platform do not authorize PUI89 to source or adopt that robot, vendor hardware, SDK or software. Only the exact licensed media may be considered after gates.
3. INT-056's Unitree A2 Pro capture platform is likewise data provenance, not an approved hardware or technology source. No RGB modality is identified in the indexed record.
4. CC BY 4.0 and Etalab Open Licence 2.0 are commercial-reuse compatible in principle, but file-level scope, attribution, privacy, third-party rights and exact access terms still require review.
5. No repository listing, paper licence or public download link automatically authorizes every bundled file or commercial AI training.
6. No bulk downloads. INT-055's 34.6 GB package is not a first-sample target; identify the smallest lawful real-world component first.
7. No data from these candidates is approved for annotation, training, testing, validation or product claims.

## Execution result

| Activity | Result |
|---|---:|
| New source leads | 3 |
| Media downloaded/copied | 0 |
| Quarantine files / hashes | 0 / 0 |
| Annotation-approved assets | 0 |
| Training-approved assets | 0 |
| Training runs launched | 0 |

## Next bounded actions

- INT-055: review README and file-level real/synthetic inventory; privacy review; plan a small sample only after zero-cost network/storage preflight.
- INT-056: verify original Zenodo DOI and ROS bag file listing; then rights/privacy/sensor schema review.
- INT-057: verify the video viewpoint and licence; inspect faces, plates, audio and consent scope before any sample copy.
