# PUI89 Global Data Discovery — Wave 49
Date: 2026-12-09

## Scope
Expand real image/video/multimodal dataset discovery for the six PUI89 products and Shared AI Core. China-origin images, videos, annotations and raw data may be considered when exact commercial rights, provenance, privacy and integrity checks pass. This permission does not extend to China-origin or China-controlled AI models, weights, cloud/compute, hardware, sensors, SDKs, robotics platforms or other technology dependencies.

No Kaggle. No paid services, subscriptions, purchases or cloud GPU. No unapproved GitHub Actions. Documentation and registers only; no binary assets are committed.

## Wave 49 additions (10 candidates)
| ID | Candidate | Fit | Initial decision |
|---|---|---|---|
| W49-001 | TartanGround | Sentinel, HOME, NOMAD, Shared Core; RGB/depth/LiDAR/IMU/proprioception; >1.44M samples reported | HOLD — verify commercial rights, platform provenance and components |
| W49-002 | GrandTour / ANYmal D | Sentinel; 150k images, 40k LiDAR clouds, 49+ environments; multimodal | HOLD — CC BY-SA 4.0 obligations require legal/product strategy review |
| W49-003 | DiTer | Sentinel; RGB-D, thermal, LiDAR, IMU, GPS, trajectories | HOLD — paper does not establish commercial dataset rights |
| W49-004 | QuadSLAM | Sentinel; quadruped LiDAR, IMU, joint/contact/kinematic data | HOLD — exact release, commercial rights and platform provenance unknown |
| W49-005 | China Mango Fruit and Stem | Coconut transfer only; 1,782 images; China; CC BY 4.0 | CONDITIONAL PASS — quarantine only; not coconut ground truth |
| W49-006 | Temporal Mango Fruit | Coconut transfer only; ~21,000 temporal orchard images; CC BY 4.0 record | HOLD — confirm archive, capture geography and rights-holder authority |
| W49-007 | Mexico Motorcycle Helmet Videos | Scooter; 32 videos; CC BY 4.0 record | HOLD — participant consent and privacy scope unresolved |
| W49-008 | Helmet Wearing Image Dataset v3 | Scooter; 28,736 images; CC BY 4.0 record | HOLD — original provenance/geography/privacy unresolved |
| W49-009 | N-RDD2024 | SUV/Scooter; 10 road-defect classes; multi-country including China; CC BY 4.0 catalogue record | CONDITIONAL PASS — quarantine only after country/asset isolation |
| W49-010 | Taiwan Citrus Fruit Images | Coconut transfer only; 1,379 originals plus augmented set; CC BY 4.0 | CONDITIONAL PASS — quarantine only; not coconut ground truth |

## High-value discovery findings
- **Sentinel data gap:** TartanGround, GrandTour, DiTer and QuadSLAM point to a deeper multimodal terrain/locomotion data pool: RGB, depth, thermal, LiDAR, IMU, proprioception, joint/contact data and reference trajectories. Rights and platform provenance remain gates.
- **Coconut data gap:** no directly matching, commercially cleared coconut bunch dataset was established in this wave. Mango, citrus and hickory are transfer-learning/annotation-design analogues only; never substitute their labels for PUI89's four coconut maturity classes (Light Green, Dark Green, Yellow, Brown).
- **Scooter safety:** motorcycle helmet videos are relevant but participant consent is a hard blocker; CC BY alone does not prove commercial AI-training consent.
- **Road perception:** N-RDD2024 may expand defect taxonomy, but country-level provenance and image-level source rights must be resolved before any training.
- **Video rights:** distinguish dataset metadata/annotations from underlying video rights. Publicly viewable or indexable video is not automatically licensed for commercial model training.

## Updated decision rules
1. CONDITIONAL PASS means quarantine candidate only, never training approval.
2. HOLD means no download/ingestion until named blocking checks are resolved.
3. REJECT means incompatible with commercial-only policy or explicit technology exclusions.
4. For China-origin data, inspect country of capture and asset origin; do not reject data merely because it is Chinese. Separately block China-origin/China-controlled model, cloud, compute, hardware, sensors, SDKs and robot platforms.
5. Keep raw images, videos, labels, derived annotations and code under their own licence/provenance records.
6. Use creator/capture group separation for train/validation/test; avoid adjacent-frame leakage in video-derived datasets.
7. Do not infer PUI89 product readiness from benchmark performance or synthetic smoke tests.

## Source links
- TartanGround: https://huggingface.co/datasets/theairlabcmu/TartanGround
- GrandTour: https://grandtour.leggedrobotics.com/
- DiTer: https://doi.org/10.1109/LSENS.2024.3356870
- QuadSLAM: https://github.com/EN3D-Lab/Quadruped-SLAM-dataset
- China Mango Fruit and Stem: https://data.mendeley.com/datasets/yvx4s4ckj3/2
- Temporal Mango Fruit: https://data.mendeley.com/datasets/9sb2rbn2g5/1
- Mexico Motorcycle Helmet Videos: https://data.mendeley.com/datasets/bmy35m25pw/1
- Helmet Wearing Image Dataset v3: https://data.mendeley.com/datasets/tm72fkfxd5/3
- N-RDD2024: https://data.mendeley.com/datasets/27c8pwsd6v
- Taiwan Citrus Fruit Images: https://data.mendeley.com/datasets/bxfgvsn9kw/6

## Evidence boundary / current execution status
- New candidate records added to the CSV: 10.
- Training-approved datasets from this wave: 0.
- Binary images/videos downloaded or ingested by this wave: 0.
- Archive/privacy/integrity scans performed by this wave: 0.
- Real PUI89 model training/test/validation/evaluation performed by this wave: 0.
- No model weights, China-origin technology, paid service, cloud GPU, purchase, Actions run or deployment introduced.
- Main branch was not edited directly. Changes are on feature branch `docs/pui89-global-data-discovery-wave49`; submit as Draft PR for review.
