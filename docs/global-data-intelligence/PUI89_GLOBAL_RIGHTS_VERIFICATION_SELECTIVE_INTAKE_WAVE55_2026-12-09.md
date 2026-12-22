# PUI89 Global Rights Verification & Selective Intake Plan — Wave 55
Date: 2026-12-09
Branch: research/pui89-wave55-rights-manifest-intake
Base: research/pui89-global-perception-coverage-wave54

## 1. Executive result
Wave 55 verifies official source pages, licences, file sizes/access routes and practical small-sample strategies for the eight Wave 54 candidates. It converts discovery into an evidence-backed intake queue.

**Decision:** one small real agricultural RGB-D dataset is now eligible for a quarantine-pilot plan (Baby Broccoli RGB-Depth v3, 1,759 pairs, CC BY 4.0). Two high-value candidates have selective retrieval mechanisms but remain conditional (FZI-AURA and TartanGround); GrandTour has a no-registration ZARR route but remains conditional under CC BY-SA 4.0. THUD++, A2D2, CampanetaOrangeFruit and GeoSphere-DETR remain HOLD for specific legal/asset checks.

No dataset binaries were downloaded or placed in GitHub. This is intentional: rights and technical intake planning is not equivalent to approval to train. No model training or real-data evaluation occurred.

## 2. Source-by-source verification

### W55-001 — FZI-AURA v1.0.1
**Fit:** SUV P09/P10; Shared AI Core; limited transferable 3D perception.
- Official Hugging Face dataset card identifies CC BY-SA 4.0 and explicitly says commercial use is permitted with attribution and ShareAlike for adaptations.
- Publisher reports 2,473 scenes, 493,754 samples, 13.70 hours, 8 cameras, 4–12 LiDAR, 0–3 radar, 4,106,333 3D-box rows and 30,008,440,687 semantic LiDAR points.
- Repository tree reports 2.81 TB. Do not clone/mirror the repository wholesale.
- Official FZI-AURA SDK supports selection by split, scenes and layers; `--dry-run` inspects a selection before downloading. The SDK states that data is published in complete scene blocks, so selected scenes can expand to neighbouring scenes in the same block.
- **Decision:** CONDITIONAL — SELECTIVE DRY-RUN ONLY.
- **Smallest useful plan:** pin v1.0.1 dataset revision and SDK version; inspect scene index; dry-run five training scenes; request camera keyframes + one selected LiDAR keyframe layer + 3D boxes/semantic labels needed for the chosen task; record block expansion and exact byte estimate. Keep train/val/test at scene level.
- **Do not proceed to retrieval** until ShareAlike implications for model weights, adapted annotations, product packaging and distribution are reviewed and Founder approval is recorded.

Sources:
- https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA
- https://github.com/fzi-forschungszentrum-informatik/fzi-aura-sdk
- https://github.com/fzi-forschungszentrum-informatik/fzi-aura-sdk/blob/main/docs/data-format.md

### W55-002 — TartanGround
**Fit:** Sentinel P05/P06; HOME P03/P04; NOMAD P07/P08; Shared AI Core.
- Official project page and Hugging Face dataset card report CC BY 4.0 for data and MIT for toolkit/code.
- 63 environments, 878 trajectories, 1.44M samples; six stereo camera pairs, depth, semantic segmentation, optical flow, disparity, LiDAR, IMU, 6-DoF poses, semantic occupancy and quadruped proprioception.
- Full corpus is approximately 15–17.9 TB depending on publisher/index representation; it is simulated data, not real field imagery.
- Official toolkit supports selection by environment, robot type, trajectory, modality and camera. The download documentation says its pre-download analysis lists files and calculates required storage.
- **Decision:** CONDITIONAL — SELECTIVE SIMULATION ONLY.
- **Smallest useful plan:** inspect metadata and estimate bytes first; select one trajectory from each robot class (omnidirectional, differential, quadrupedal) across three contrasting environments; begin with front stereo, depth, semantic labels and poses; add LiDAR/IMU only for the specific experiment. Keep synthetic results in a separate split/report from real data.
- **No full-corpus download.** Simulation cannot be counted as real-world training or product validation.

Sources:
- https://tartanair.org/tartanground/
- https://tartanair.org/tartanground.html
- https://huggingface.co/datasets/theairlabcmu/TartanGround

### W55-003 — GrandTour / ANYmal D
**Fit:** Sentinel P05/P06; HOME/NOMAD geometry and navigation transfer.
- Official site states CC BY-SA 4.0; commercial use is allowed subject to attribution and ShareAlike obligations.
- 49+ environments, approximately 150k images and 40k LiDAR clouds; 3 LiDAR, 10 cameras, RGB-D/depth, 8 IMUs, proprioception and RTK-GPS.
- Dataset is organised by missions. ZARR is described as registration-free on Hugging Face; ROS bag access requires registration via Kleinkram.
- **Decision:** CONDITIONAL — ZARR MISSION MANIFEST FIRST.
- **Smallest useful plan:** inspect mission metadata and modality availability; shortlist one indoor mission and one outdoor mission; calculate bytes for RGB/depth/LiDAR/IMU only; keep mission-level split boundaries. ANYmal D is a Swiss platform; results are transferable perception evidence, not PUI89 hardware validation.
- **Do not retrieve ROS bags** until access conditions and any account terms are reviewed.

Sources:
- https://grand-tour.leggedrobotics.com/
- https://grand-tour.leggedrobotics.com/dataset
- https://datasets.leggedrobotics.com/

### W55-004 — THUD++ Dynamic Indoor Scene Dataset
**Fit:** HOME P03/P04; NOMAD P07/P08.
- Nature paper reports 13 dynamic scenarios, more than 90,000 RGB-D frames, over 20 million annotated objects and over 6,000 pedestrian trajectories.
- Zenodo record lists 34.6 GB of files: RGB-D.zip 20.0 GB, Emulator_UnityProject.zip 14.6 GB, README.md 6.4 kB, Trajectory_Dataset.zip 419.4 kB.
- The indexed Zenodo metadata did not expose a clear licence. A public download button is not itself a commercial ML grant.
- **Decision:** HOLD — LICENCE AND PLATFORM PROVENANCE.
- **Next check:** inspect README licence/attribution, obtain rights-holder clarification if missing, identify real robot/sensor platform origin/control, separate real RGB-D from synthetic Unity emulator, and assess privacy/bystander treatment. No files until these checks pass.

Sources:
- https://www.nature.com/articles/s41597-026-07993-8
- https://zenodo.org/records/18459791

### W55-005 — Audi A2D2
**Fit:** SUV P09/P10; limited road-scene transfer to Scooter P11.
- Official page reports CC BY-ND 4.0 and says commercial use is permitted subject to that licence.
- 41,277 annotated frames; 12,497 frames with 3D boxes; 392,556 sequential LiDAR-depth frames; six cameras and five LiDAR units.
- Official data is freely accessible from AWS S3 and includes CHECKSUMS.txt.
- **Decision:** HOLD — NO-DERIVATIVES LEGAL REVIEW.
- **Reason:** commercial permission does not remove the NoDerivatives condition. PUI89 must obtain a defensible interpretation of whether the planned ML training, preprocessing/augmentation, derivative datasets and resulting weights/distribution comply. Do not assume that because the files are downloadable, training is automatically authorised.
- If cleared, start with a small checksum-verified sequence subset; do not mirror all data.

Sources:
- https://a2d2-dataset.github.io/
- https://registry.opendata.aws/aev-a2d2/

### W55-006 — Baby Broccoli RGB-Depth v3
**Fit:** Coconut P01/P02 transfer only; Shared Core RGB-D/depth pipeline.
- Exact Mendeley V3 record identifies CC BY 4.0.
- 1,759 paired RGB images (640×480) and aligned 16-bit depth frames; 924 day and 835 night pairs, curated from 39,765 raw captures; camera intrinsics are provided.
- Data was captured in commercial Australian fields using Intel RealSense D435. This is data from an Australian field campaign; do not introduce its capture rover or sensor as a PUI89 hardware dependency without separate approval.
- The 94 ground-truth diameter measurements are explicitly validation/testing only and too few to train a deep regression model.
- The record has a Download All action, but the visible page does not expose a complete per-file byte manifest in the rendered metadata.
- **Decision:** CONDITIONAL PASS — QUARANTINE PILOT PLAN, not training approval.
- **Smallest useful plan:** 100 paired RGB-D samples, stratified 50 day / 50 night; retain original RGB/depth pairing, intrinsics, units and source filenames. First verify archive inventory, alignment, depth scale, corruption and duplicates. Use only for RGB-D pipeline smoke/annotation protocol and transfer learning research after approval. Never relabel broccoli as coconut maturity; create new coconut-specific expert labels for P01/P02.
- The 94 diameter measurements must remain a held-out validation-only subset and cannot support deep regression training.

Sources:
- https://data.mendeley.com/datasets/px5p6zdk6k/3
- https://pubmed.ncbi.nlm.nih.gov/41809899/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12969296/

### W55-007 — CampanetaOrangeFruit
**Fit:** Coconut P01/P02 transfer only.
- 2026 article reports 550 synchronized captures, 2,750 RGB/multispectral images and 301,232 orange instances.
- Exact dataset-level licence and archive manifest were not verified in this pass. The article's open-access status does not automatically establish the dataset's separate asset rights.
- Capture article identifies DJI Mavic 3 Multispectral UAV. PUI89 may evaluate data rights separately, but must not adopt DJI hardware, SDK or platform as a technology dependency.
- **Decision:** HOLD — EXACT DATA LICENCE.
- Orange is transfer-only; not coconut ground truth.

Source:
- https://doi.org/10.1016/j.dib.2026.112733

### W55-008 — GeoSphere-DETR citrus RGB-D
**Fit:** Coconut P01/P02 geometry transfer.
- 2026 paper reports 2,200 RGB-D orchard images and 100K+ fruit annotations.
- The paper is open access under a Creative Commons licence, but the dataset's own canonical archive and licence were not found.
- **Decision:** HOLD — DATASET ARCHIVE AND LICENCE.
- Do not infer that the dataset is licensed identically to the paper. Citrus remains transfer-only.

Sources:
- https://doi.org/10.1016/j.aiia.2026.08.010
- https://www.sciencedirect.com/science/article/pii/S2589721726000942

## 3. Prioritised intake queue

| Rank | Candidate | Next permitted operation | Target sample | Gate |
|---|---|---|---|---|
| 1 | Baby Broccoli RGB-Depth v3 | Verify file manifest and prepare quarantine pilot | 100 paired RGB-D frames, 50 day / 50 night | CC BY 4.0 identified; archive/schema/provenance checks and Founder approval still required |
| 2 | FZI-AURA | SDK metadata inspection + dry-run only | 5 train scenes; camera keyframes + one LiDAR layer + labels | Pin release; exact block/byte report; ShareAlike review |
| 3 | TartanGround | Toolkit metadata/pre-download size analysis | 3 environments; one trajectory per robot class; selected modalities | Synthetic-only separation; exact byte report |
| 4 | GrandTour | Public ZARR mission manifest inspection | 2 missions: indoor + outdoor | CC BY-SA review; modality/size inventory |
| 5 | THUD++ | README and licence clarification | No binary sample yet | Explicit commercial ML rights + platform/privacy clearance |
| 6 | A2D2 | Legal interpretation only | No binary sample yet | CC BY-ND interpretation for training/derivatives |
| 7 | CampanetaOrangeFruit | Find exact dataset licence/archive | No binary sample yet | Asset rights + capture provenance |
| 8 | GeoSphere-DETR | Find canonical dataset archive | No binary sample yet | Dataset-level licence and provenance |

## 4. PUI89 data intake gates
For each exact release/version and asset:
1. Identify rights holder, exact licence text, commercial ML permission, attribution, ShareAlike/NoDerivatives obligations and third-party exclusions.
2. Record data collection country separately from sensor/platform/SDK/compute/model origin and control.
3. Confirm no prohibited China-controlled model, hardware, SDK, cloud, compute or platform dependency is introduced. China-origin data may be considered under the current PUI89 data rule if all other gates pass.
4. Record source URL, DOI/release, commit/version, access route, exact file names, sizes and checksums before retrieval.
5. Verify consent/privacy, face/plate/bystander exposure and permitted retention; minimise personal data.
6. Quarantine files; run malware/archive safety, checksum, file-type, corruption, duplicate, annotation and split-leakage checks.
7. Map labels to P01–P12; keep source labels distinct from PUI89 labels and record every remapping.
8. Require explicit Founder approval for the exact dataset version, files and purpose before training.
9. Record training configuration, data split, model/code versions, metrics and reproducibility evidence.
10. Do not call a model trained/tested/validated until the corresponding run and outputs are actually verified.

## 5. Immediate technical plan by PUI89 topic
- P01/P02 Coconut: use Baby Broccoli only to test RGB-D pairing/intrinsics/depth parsing and annotation workflow. Build a separate real coconut orchard capture/annotation set for four maturity classes, bunch instances, stems and measured 3D cut-point.
- P03/P04 HOME: THUD++ is the strongest candidate but remains HOLD. Prepare privacy-first indoor hazard ontology and local-area test protocol without importing unlicensed media.
- P05/P06 Sentinel: GrandTour real quadruped data and TartanGround simulation cover complementary terrain/geometry/contact dimensions. Do not conflate simulation with real-world quadruped performance.
- P07/P08 NOMAD: TartanGround supports free-space/occupancy/navigation transfer; create a separate measured suitcase-footprint/threshold/ramp/turning benchmark. Original P08 paper title remains NOT RECOVERED.
- P09/P10 SUV: FZI-AURA is the strongest selective multimodal candidate; A2D2 remains legal HOLD. Preserve scene-level splits and calibrated sensor fusion.
- P11/P12 Scooter: no new candidate closes the real two-wheeler dynamics gap. Build an original consented and instrumented capture protocol with forward video, IMU, wheel speed and controlled ground truth; rider advisory only.

## 6. Execution boundary
- New candidate records added to global source register: 8 (W55-001 to W55-008).
- Exact public licence/access verification completed for: FZI-AURA, TartanGround, GrandTour, A2D2, Baby Broccoli RGB-Depth.
- Binary dataset files downloaded: 0.
- GitHub dataset binaries committed: 0.
- Archive scans/checksum verification: 0.
- Dataset annotations inspected: 0.
- Model training/test/validation/evaluation runs: 0.
- No paid services, cloud GPU, purchases, GitHub Actions, merge or deployment.
- This Wave 55 change adds documentation and machine-readable intake planning only. Candidate status is not permission to train.
