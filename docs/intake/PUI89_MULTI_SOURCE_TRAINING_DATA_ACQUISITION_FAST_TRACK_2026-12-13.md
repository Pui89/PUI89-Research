# PUI89 Multi-Source Training Data Acquisition — Fast-Track

Date: 2026-12-13  
Status: IMPLEMENTED AS DISCOVERY/SCREENING PLAN; NO NEW DOWNLOAD OR TRAINING AUTHORIZATION.

## Objective
Open parallel, zero-cost routes to discover lawful data for all six products and twelve research topics. Mendeley and Zenodo remain useful but are no longer single points of failure.

## Acquisition lanes
1. **Official public repositories and dataset hubs:** Hugging Face Datasets, Zenodo, Mendeley Data, university repositories, government open-data portals, and source-owner GitHub repositories.
2. **Domain catalogues:** AI in Agriculture, Digital Agriculture Datasets, and Physical AI Dataset Directory are discovery indexes only. Always verify terms at the original dataset owner.
3. **Synthetic/simulation data:** use only for pretraining, software integration, and scenario testing when component licences permit. Never report synthetic results as real-world validation.
4. **PUI89-owned collection:** create a lawful, consented capture plan for coconut stages, robot terrain/obstacles, indoor common-area safety, suitcase navigation, SUV road/flood hazards, and scooter hazards. This is the most direct route to product-specific ground truth.

## Immediate candidate lanes
- Baby Broccoli RGB-D v3 and WE3DS: retain previously granted sample-first download scope only. No training permission.
- VCD, BDRS2025, Husky UAL: metadata-only until original terms, provenance, platform, and commercial rights are verified.
- William & Mary GeoLab road-infrastructure imagery: candidate only; confirm imagery rights and each dataset's terms.
- NVIDIA PhysicalAI WorldModel synthetic embodied robot scenes: synthetic candidate only; verify OpenMDW 1.1 and all component terms.
- NVIDIA Human-1M: hold pending human-subject consent, privacy, biometric, and commercial-use review.

## Fast-track gates
- **G0 Discovery:** record official owner URL, data type, geography, platform, size, version, and source date.
- **G1 Rights:** confirm commercial use, ML training/derivative rights, attribution/share-alike obligations, redistribution limits, and upstream image/video rights.
- **G2 Provenance & privacy:** capture per-file source identifiers, subject/consent/privacy review, and exclusions.
- **G3 Quarantine:** download only within granted scope; preserve original archive; record byte count, timestamps, and SHA-256.
- **G4 Dataset preparation:** annotation protocol, double-check/QA, leakage controls, group/sequence-separated splits, and manifest.
- **G5 Founder authorization:** exact dataset version, exact file hashes, model/weights/toolchain origin and licences, training objective, compute limits, and run configuration.
- **G6 Execution:** train, infer, evaluate on held-out real data, preserve logs/checkpoints/metrics and failure cases.

No gate is waived because a dataset is public, free, hosted on a platform, or described as open.

## Parallel work by product
- Coconut Harvest AI: general fruit/plant segmentation and RGB-D transfer may help; coconut colour-stage labels and cut-point/localization ground truth must be PUI89-specific or separately sourced with explicit rights.
- Sentinel: terrain/obstacle perception and localization transfer; quadruped gait, balance, and recovery need platform-matched data.
- AI HOME: common-area indoor objects/obstacles; exclude face identification and private surveillance footage.
- AI NOMAD: wheeled navigation and obstacle perception; suitcase-specific geometry and user-safety scenarios need PUI89 data.
- Global SUV: road surface, vehicles, hazards, weather, and sensor fusion; vehicle safety validation needs vehicle-specific test data.
- Step-Through Scooter: road surface and hazards transfer; two-wheel dynamics and flood-depth validation need scooter-specific data.

## Operating constraints
Commercial-use rights only; no Kaggle; no paid API, subscription, cloud GPU, or paid storage; no unapproved GitHub Actions. Media may originate in any country, including China, only when each asset passes rights, provenance, privacy, and approval checks. China-origin or China-controlled non-media technology remains excluded unless separately approved. No main-branch edits, merges, or deployments without Founder approval.

## Current verified baseline
0 approved training datasets; 0 downloaded files verified; 0 SHA-256 manifests; 0 approved annotation pilots; 0 approved splits; 0 training runs; 0 checkpoints.

## What this implementation changes
It adds parallel discovery routes and a machine-readable candidate registry. It does not claim downloads, training, inference, or evaluation have occurred. It does not grant new acquisition or training permissions.
