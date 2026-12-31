# PUI89 Global Real-World Data Discovery — 30 December 2026

## Scope and evidence boundary

Portfolio mapping: Coconut Harvest AI (P01-P02); AI HOME (P03-P04); Sentinel (P05-P06); AI NOMAD (P07-P08); Global SUV (P09-P10); Step-Through Scooter (P11-P12).

This is public-source discovery only. No binaries were downloaded; no archives or files were inspected; no checksums were computed; no training, model evaluation, tests, or physical validation were performed. Real-world records below remain distinct from synthetic, simulated, and generated evidence. No candidate is approved for training.

## New and rechecked source leads

### Agricultural / harvesting

1. **RawRipe fruit maturity images** — repository describes 1,630 real RGB images across ten fruit types and two maturity states, including 72 raw and 78 ripe coconut images; COCO JSON labels; CC BY 4.0 stated in repository. The repository says it contains structure/conversion scripts and the original dataset is available through IEEE Xplore, so the actual image package, exact rights, provenance, and file inventory remain unverified. Decision: **CONDITIONAL-HOLD**, P01 analogue/direct coconut maturity lead, not enough for P01 or P02. Source: https://github.com/ai-agriculture-circuits-and-systems/RawRipe

2. **BlueberryDCM v1** — 140 real smartphone RGB canopy images from 2022 orchards; 17,955 manually produced boxes; ripe/unripe plus visible/occluded categories. The surfaced record excerpt does not establish a dataset-level commercial licence. Decision: **CONDITIONAL-HOLD** as an orchard occlusion/maturity analogue only. Source: https://zenodo.org/records/14002517

3. **Open Access RGB-D Apple Dataset** — RGB PNG, depth NPY, JSON annotations and caliper-measured sizing ground truth across a growth season. Exact licence and complete file inventory were not established from the surfaced README. Decision: **CONDITIONAL-HOLD** for P02 sizing methodology only. Source: https://github.com/ECOPOM/OpenAcces_RGBD_apple_dataset

4. **Lychee RGB-D maturity dataset, v2, 5 January 2026** — 11,414 listed images comprising 878 original RGB, 8,780 enhanced RGB and 1,756 depth images; three maturity classes; Chinese contributor names and Mendeley hosting. Exact commercial licence, original-versus-augmented separation, capture provenance, sensor origin and privacy/rights evidence remain unverified. China-origin data exception does not waive Gate A/B. Decision: **CONDITIONAL-HOLD**, analogue only; exclude any China-origin/control technology dependency. Source: https://data.mendeley.com/datasets/6svnttj9g4/2

### Indoor robotics / human interaction

5. **Oxford Indoor Human Motion Dataset** — approximately 60 minutes of real rosbag data; static and robot-mounted RGB-D; motion-capture trajectories with stated sub-millimetre average residual and 100 Hz tracking; 2D laser maps. Commercial dataset licence and privacy/participant reuse terms were not established on the source page. Decision: **CONDITIONAL-HOLD** for P03/P04. Source: https://ori.ox.ac.uk/publications/datasets/oxford-indoor-human-motion-dataset-2024

6. **ISR RGB-D mobile-robot dataset** — 10,000 raw RGB-D frames and 7,832 annotated object-centric RGB-D frames, ten indoor object classes, recorded on ISR-InterBot with Intel RealSense D435. Dataset licence, privacy terms and exact package inventory not established. Decision: **CONDITIONAL-HOLD**. Source: https://github.com/rmca16/ISR_RGB-D_Dataset

### Road vehicles / mobility

7. **Zenseact Open Dataset (ZOD)** — official site states 100,000 curated camera frames, 1,473 sequences and 29 drives, collected across 14 European countries; CC BY-SA 4.0 and commercial/non-commercial use stated. This is a strong P09/P10 road-scene and multimodal lead. ShareAlike obligations, exact version-specific files, personal-data processing, sensor provenance, SDK dependencies and complete inventories still require legal/technical review. Decision: **CONDITIONAL-HOLD**, not a blanket pass. Source: https://zod.zenseact.com/

8. **Audi A2D2** — official dataset page states 41,277 annotated frames, 12,497 frames with 3D boxes, 392,556 sequential frames with registered LiDAR depth, six cameras and five LiDAR units; CC BY-ND 4.0 is stated to permit commercial use. NoDerivatives creates a material unresolved question for transformations, annotations, derived training artifacts and product integration. Decision: **CONDITIONAL-HOLD** pending counsel-level interpretation; not approved for training. Source: https://a2d2-dataset.github.io/

9. **Wheels4Wheels** — current project page describes approximately 1.1 GB across 175 ride telemetry files / roughly 122 hours, plus approximately 13 GB and 162,000+ camera frames from May 2025. Access is by request; MIT applies to software, not necessarily the data. Dataset commercial rights, privacy/geolocation permissions, exact sensor inventory and access conditions remain unverified. Decision: **CONDITIONAL-HOLD** for P11/P12. Source: https://wheels4wheels.com/Get_Involved

10. **Waymo Open Dataset** — official page explicitly limits use to research and labels the dataset non-commercial. Decision: **REJECT** for P09/P10 commercial pipeline. Source: https://waymo.com/intl/en-ca/open/about/

11. **NVIDIA PhysicalAI Autonomous Vehicles** — large multi-sensor collection (1,700 hours; 306,150 clips; multi-camera, LiDAR and radar) but restricted agreement/access and platform-specific terms are not suitable for PUI89's independent reusable commercial-data pipeline. Decision: **REJECT**. Source: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles

### Robotics manipulation

12. **DROID** — third-party index describes real-world manipulation records with RGB-D, proprioception, actions and language. The index itself says rights depend on original source and subset restrictions; no blanket commercial approval. Decision: **CONDITIONAL-HOLD** pending original source-level licences and platform/dependency screening. Source: https://www.humanoidlayer.dev/datasets/droid

13. **RealMan data training FAQ** — describes RGB/depth, proprioception, tactile and possible electrical measurements, but says public releases are mainly academic/non-commercial and commercial use requires discussion. China-origin/control constraints also apply. Decision: **REJECT** for current zero-purchase, no-China-dependency pipeline. Source: https://develop.realman-robotics.com/en/datatraining/FAQ/FAQ/

## Topic-by-topic coverage and gap register

All twelve topics remain **NOT ENOUGH**. None meets the stopping rule.

| Topic | New useful lead | Status | Material gap |
|---|---|---|---|
| P01 | RawRipe coconut maturity; BlueberryDCM analogue | NOT ENOUGH | Verified coconut field maturity GT, broad cultivar/lighting/occlusion coverage, exact package rights |
| P02 | Apple RGB-D sizing; lychee RGB-D analogue | NOT ENOUGH | Coconut depth, peduncle/cut-point 3D geometry, measured cut/harvest outcomes |
| P03 | ISR RGB-D | NOT ENOUGH | Rights-cleared household hazard data, privacy-cleared scenes and safety-event labels |
| P04 | Oxford-IHM; ISR RGB-D | NOT ENOUGH | Commercial participant/privacy permissions, diverse home layouts and synchronized robot-human interactions |
| P05 | Existing QCAT lead remains relevant | NOT ENOUGH | Approved non-China robot/platform provenance, terrain diversity and task-matched raw measurements |
| P06 | QCAT is only an adjacent terrain/contact analogue | NOT ENOUGH | Real slip, fall, disturbance, recovery and safety outcome recordings |
| P07 | DROID is a manipulation analogue only | NOT ENOUGH | Suitcase-scale four-wheel robot trajectories, load/handle events and full rights |
| P08 | DROID proprioception is not wheel dynamics | NOT ENOUGH | Wheel torque/current/temperature, traction, slip and braking measurements |
| P09 | ZOD and A2D2 | NOT ENOUGH | Commercially usable derivative rights, flood/water-depth coverage, verified sensor/data provenance |
| P10 | ZOD and A2D2 | NOT ENOUGH | Synchronized vehicle state, hazard outcomes, calibration and independent GT suitable to PUI89 claims |
| P11 | Wheels4Wheels | NOT ENOUGH | Scooter-specific road imagery, measured water depth, vehicle geometry and commercial data rights |
| P12 | Wheels4Wheels | NOT ENOUGH | Raw synchronized IMU, wheel speed, motor/battery energy, temperature and verified sensor calibration |

## Decision and gate ledger

- **PASS:** No newly screened dataset reaches PASS for PUI89 use.
- **CONDITIONAL-HOLD:** RawRipe, BlueberryDCM, Open Access RGB-D Apple, Lychee RGB-D v2, Oxford-IHM, ISR RGB-D, ZOD, A2D2, Wheels4Wheels and DROID.
- **REJECT:** Waymo Open Dataset (non-commercial); NVIDIA PhysicalAI AV (restricted/platform-specific); RealMan commercial access requires negotiation/purchase and conflicts with zero-purchase/China dependency constraints.
- **Gate A:** NOT PASSED for all candidates — exact rights, provenance, source ownership, and permitted commercial derivative/training use unresolved.
- **Gate B:** NOT PASSED — no binary inspection, full inventory, checksum, privacy audit, sensor integrity or task-fit audit executed.
- **Founder approval:** NOT GRANTED.
- **Training / evaluation:** NOT PERFORMED.

Status vocabulary: discovery/licence statements are **DOCUMENTED** from public pages only. No data acquisition, checksum, archive inspection or tests are **IMPLEMENTED/TESTED** in this run. Exact dataset-level verification remains **NOT YET VERIFIED**.

## Operating constraints respected

No Kaggle; no binary downloads; no paid service, purchase or cloud/GPU; no GitHub Actions; no model/weight/hardware/SDK/platform adoption from China-origin or China-controlled sources; no main-branch edits, merge or deployment. No synthetic/simulated/generated evidence is mixed into the real-world candidate register.

## Next meaningful search targets

Prioritize: (1) coconut-specific field RGB-D with measured maturity and cut-point/harvest outcomes; (2) commercial-rights indoor RGB-D human motion with explicit privacy terms; (3) non-China quadruped slip/recovery sensor recordings; (4) non-China suitcase-scale wheel telemetry; (5) road/flood datasets with clear derivative permissions and synchronized water-depth/vehicle-state GT; (6) scooter telemetry with raw synchronized IMU, speed, energy and thermal channels.

**No topic is declared ENOUGH — READY FOR NEXT STAGE.**
