# PUI89 Global Perception Coverage — Wave 54
Date: 2026-12-09
Branch: research/pui89-global-perception-coverage-wave54
Base: docs/pui89-six-product-12-topic-full-options

## Executive result
Wave 54 expands the discovery map from source-counting to **perception-task coverage**. The goal is not to collect the largest number of unrelated images. It is to build a reusable, evidence-grounded perception stack that covers every product's actual operating conditions, sensor geometry, temporal dynamics, failure modes and safety boundaries.

Newly screened sources: 8. This is desk research only. No binary files were downloaded, no archives were scanned, and no model was trained or evaluated.

## New source candidates

| ID | Candidate | Product/topic fit | Publisher-reported scale / modalities | Initial decision |
|---|---|---|---|---|
| W54-001 | FZI-AURA | SUV P09/P10; Shared Core; transfer to Sentinel | 2,473 scenes; 13.7 h; 8 cameras; up to 12 LiDARs and 3 radars; 4.1M 3D boxes; 30B semantic LiDAR points; IMU/GNSS/vehicle signals | CONDITIONAL — CC BY-SA 4.0 permits commercial use; ShareAlike legal review and preview-version pinning required |
| W54-002 | TartanGround | Sentinel P05/P06; HOME P03/P04; NOMAD P07/P08; Shared Core | 63 simulated environments; 878 trajectories; 1.44M samples; 6 stereo pairs; depth, semantic masks, optical flow, disparity, LiDAR, IMU, 6-DoF poses, occupancy, quadruped proprioception | CONDITIONAL — CC BY 4.0 data / MIT code; simulation-only transfer; dataset is very large (~16–17.9 TB), so selective manifest and sample-size plan required |
| W54-003 | GrandTour / ANYmal D | Sentinel P05/P06; HOME/NOMAD transfer | 49+ environments; ~150k images; ~40k LiDAR clouds; 3 LiDAR, 10 cameras, RGB-D/depth cameras, 8 IMUs, proprioception, RTK-GPS | CONDITIONAL — CC BY-SA 4.0; commercial use allowed but attribution + ShareAlike obligations; registration/access and file-level verification required |
| W54-004 | THUD++ Dynamic Indoor Scene Dataset | HOME P03/P04; NOMAD P07/P08; Shared Core | 13 dynamic indoor scenarios; >90k RGB-D frames; >20M annotated static/dynamic objects; >6,000 pedestrian trajectories; camera poses and IMU; Unity navigation emulator | HOLD — excellent task fit, but confirm exact dataset licence, source hardware/platform provenance, privacy treatment and commercial ML rights before intake |
| W54-005 | Audi A2D2 | SUV P09/P10; Scooter P11 transfer; Shared Core | 41,277 annotated frames; 12,497 3D-box frames; 392,556 sequential LiDAR-depth frames; 6 cameras; 5 LiDAR; 360°; 3D boxes, semantic/instance segmentation, vehicle-bus signals | HOLD — CC BY-ND 4.0 permits commercial use, but no-derivatives implications for ML training, transformed data and model outputs need legal review before use |
| W54-006 | CampanetaOrangeFruit | Coconut P01/P02 transfer only; Shared Core | 550 synchronized captures; 2,750 RGB + red/green/red-edge/NIR images; 301,232 orange instances; orchard UAV imagery | HOLD — source article says Creative Commons but exact asset-level licence and drone/hardware provenance must be checked; orange is not coconut ground truth |
| W54-007 | Baby Broccoli RGB-Depth Field Dataset | Coconut P01/P02 transfer; HOME/NOMAD depth-method transfer | 1,759 paired RGB + 16-bit depth frames selected from 39,765 raw captures; day/night; camera intrinsics and aligned depth | CONDITIONAL — CC BY 4.0 reported; verify canonical download/version and image-level rights; broccoli is not coconut maturity ground truth |
| W54-008 | GeoSphere-DETR citrus RGB-D dataset | Coconut P01/P02 transfer; Shared Core geometry | Paper reports 2,200 RGB-D orchard images and 100K+ fruit annotations; geometry-gated depth fusion and confidence recalibration | HOLD — promising research lead, but locate canonical dataset archive and verify its own licence, labels, hardware and source provenance before intake |

## Candidate source links and evidence
1. FZI-AURA: https://huggingface.co/datasets/fzi-forschungszentrum-informatik/FZI-AURA
   - Publisher dataset card: CC BY-SA 4.0; commercial use explicitly permitted; 2,473 scenes, 8 cameras, up to 12 LiDAR, up to 3 radar, 4.1M 3D boxes and 30B labelled LiDAR points. The preview is still being refined; pin a commit revision. Selective downloader supports dry-run and layer selection.
2. TartanGround: https://tartanair.org/tartanground/index.html
   - Official project page: 63 environments, 878 trajectories, 1.44M samples, stereo/depth/semantic/occupancy/LiDAR/IMU/proprioception; dataset CC BY 4.0, code MIT. Simulation is valuable for controlled edge cases but cannot establish real-world product performance.
3. GrandTour: https://grand-tour.leggedrobotics.com/
   - Official page: 49+ indoor/outdoor environments, 150k images, 40k point clouds, 3 LiDAR, 10 cameras, depth, IMUs, proprioception and RTK-GPS. Data CC BY-SA 4.0; access registration is required. Platform is ANYmal D; treat this as transferable quadruped evidence, not PUI89 hardware validation.
4. THUD++: https://zenodo.org/records/18459791
   - Scientific Data paper: https://www.nature.com/articles/s41597-026-07993-8
   - Paper reports >90k RGB-D frames, >20M boxes and >6k pedestrian trajectories. Zenodo lists RGB-D and trajectory archives; exact licence and underlying platform details remain unresolved.
5. A2D2: https://a2d2-dataset.github.io/
   - Official page reports CC BY-ND 4.0 and commercial-use permission, 41,277 annotated frames and multi-sensor coverage. ND makes the legal interpretation for ML-derived adaptations non-trivial; HOLD pending counsel/rights-holder clarification.
6. CampanetaOrangeFruit: https://doi.org/10.1016/j.dib.2026.112733
   - 2026 Data in Brief article reports 550 synchronized captures, 2,750 multispectral images and 301,232 orange instances from a Spanish citrus orchard. The collection used a DJI Mavic 3 Multispectral UAV; use only the data if rights clear, and do not adopt DJI hardware, SDK or other technology dependencies.
7. Baby Broccoli RGB-Depth: https://pubmed.ncbi.nlm.nih.gov/41809899/
   - 2026 Data in Brief record reports 1,759 paired RGB/depth images, selected from 39,765 raw acquisitions; CC BY 4.0 is stated. Captured with Intel RealSense D435 on a mobile platform, with intrinsics and aligned 16-bit depth.
8. GeoSphere-DETR: https://doi.org/10.1016/j.aiia.2026.08.010
   - 2026 paper reports a 2,200-image RGB-D citrus dataset and 100K+ annotations. Dataset-level licence and direct archive were not confirmed; paper open access does not automatically license its dataset.

## Smartest perception coverage: common task taxonomy
Every product must be evaluated across the following dimensions, but only where physically meaningful. This is a coverage specification, not a claim that every model is already implemented.

1. **Object and instance perception** — detect, classify, count, track; include small, occluded, clustered and partially visible objects.
2. **Semantic / panoptic segmentation** — identify traversable surface, vegetation, fruit, people, hazards, road users and infrastructure at pixel level.
3. **Metric geometry** — depth, surface normals, 3D position, size, shape, point-cloud registration, camera calibration and uncertainty.
4. **Spatial reasoning** — free space, occupancy, traversability, reachability, clearance, collision envelope and target approach geometry.
5. **Temporal perception** — multi-frame tracking, motion, event onset, persistence, trajectory prediction, state transitions and time-to-contact.
6. **Multimodal sensor fusion** — RGB, stereo, depth, thermal, LiDAR, radar, IMU, wheel/leg proprioception and vehicle signals; never assume a sensor exists on a product until specified.
7. **Open-set and uncertainty** — unknown classes, out-of-distribution detection, calibration, confidence intervals, abstention and safe-hold.
8. **Adverse-condition robustness** — low/high illumination, glare, shadows, rain, fog, dust, smoke, vegetation occlusion, motion blur, vibration, lens contamination and sensor dropout.
9. **Physical interaction and dynamics** — contact, slip, wheel/foot-ground interaction, load/payload effects, arm reachability, stability and mobility failure.
10. **Safety and privacy** — hazard severity, human proximity, identity minimisation, face/plate handling, local alerts, no remote camera activation, no unsafe autonomous action.
11. **Data integrity and generalisation** — group/site/time/weather/device splits, near-duplicate removal, geographic/domain shift, label quality, calibration and provenance.
12. **Decision quality** — false-negative cost, false-positive burden, latency, power/memory, safe-state behaviour, explainable evidence and recovery.

## Product-by-product coverage requirements

### Coconut Harvest AI — P01/P02
- Detect bunches, individual coconuts where useful, stems, fronds, trunk, ground obstacles, people and machine/arm envelope.
- Four exact maturity labels: Light Green, Dark Green, Yellow, Brown. Mixed bunch is a separate operational selection state, not a fifth biological maturity class.
- Instance segmentation, bunch count, fruit count, occlusion reasoning, maturity confidence, RGB-D/stereo depth, 3D bunch/stem localisation, arm reachability, cut-point visibility and collision clearance.
- Temporal tracking from approach to cut; monitor bunch sway, wind motion and scene changes.
- Robustness: canopy shade, backlight, wet/glossy husks, overlapping bunches, leaves, rain, wind, varying height 0–30 m, camera vibration.
- Safety: human exclusion zone, arm collision envelope, uncertainty-triggered no-cut, confirm target identity before actuation.
- Dataset gap: public orchard analogues do not replace a real coconut orchard dataset with expert four-class labels and measured 3D cut-point ground truth.

### PUI89 Sentinel — P05/P06
- Terrain segmentation: soil, grass, gravel, rock, mud, sand, wet ground, stairs, edges, holes, debris and vegetation.
- Geometry: slope, step height, gap width, roughness, local elevation, foothold quality, traversability and body clearance.
- Temporal/dynamic: moving obstacles, terrain deformation, foot-contact timing, slip onset, stumble, balance-loss prediction and recovery-state assessment.
- Sensor fusion: RGB/stereo/depth/LiDAR + IMU + joint state + foot force/contact only where installed and synchronized.
- Robustness: day/night, rain, dust, smoke, low texture, reflective surfaces, sensor occlusion/dropout.
- Safety: confidence-gated speed, stop/retreat, fall detection, recovery envelope; no weaponisation or person targeting.
- TartanGround is a broad synthetic pretraining/evaluation source; GrandTour is the strongest real-world multimodal quadruped lead; neither validates PUI89's own body, actuator or foot design.

### AI HOME — P03/P04
- Identity-free indoor scene parsing: floor, wall, door, furniture, cables, spills, glass, stairs, hot surfaces, smoke/fire cues, clutter and blocked exits.
- Human-aware but identity-free detection, pose/occupancy and trajectory prediction; no face recognition or identity tracking.
- RGB-D geometry, optional thermal for heat anomalies, floor traversability, door/threshold clearance and hazard distance.
- Event reasoning: spill appears, smoke grows, person enters hazard zone, path becomes blocked.
- Privacy: common-area-only collection, minimise raw retention, on-device/local processing, no private-room monitoring, no remote camera activation.
- THUD++ is a high-priority dynamic indoor benchmark candidate but remains HOLD until licensing, source platform and privacy review are complete.

### AI NOMAD — P07/P08
- Four-wheel ground robot: floor/free-space segmentation, obstacle detection, 3D clearance, curb/threshold/ramp/stair-edge recognition, doorway width and turning-space estimation.
- Wheel-terrain interaction: wheel slip, caster snag, trapped wheel, payload-dependent traction, tipping risk, stuck-state prediction and recovery.
- Temporal navigation: pedestrian crossing, moving luggage/cart, elevator/door state and dynamic obstacle prediction.
- Geometry must use the actual suitcase footprint, wheelbase, ground clearance, centre-of-mass and payload envelope once frozen.
- TartanGround and THUD++ support transferable scene geometry/navigation; neither substitutes for measured NOMAD wheel/threshold trials.

### PUI89 AI Global SUV — P09/P10
- Road users and hazards: vehicles, motorcycles, cyclists, pedestrians, animals, debris, potholes, road edge, lane, signs, barriers, water and submerged/hidden road boundaries.
- Sensor fusion: surround cameras + radar/LiDAR + vehicle state/IMU only when selected and calibrated.
- Temporal prediction: cut-ins, crossing paths, braking, queue formation, obstacle emergence, water movement and hazard persistence.
- Road geometry: drivable surface, lane topology, clearance, grade, roughness, wading-depth uncertainty and safe stopping distance.
- ECHO-Safe evidence chain: observation → supporting sensor/time/geometry → confidence → counter-evidence → uncertainty → advisory or safe-state.
- FZI-AURA is a strong commercial-use conditional multimodal candidate; A2D2 is HOLD because of ND interpretation; ZOD must be assessed separately for ownership/control and licence. No autonomous safety-critical actuation is authorised.

### PUI89 AI Step-Through Scooter — P11/P12
- Rider-relevant scene perception: road surface, potholes, cracks, gravel, debris, standing water, moving vehicles, pedestrians, lane boundaries and visibility.
- Flood perception: waterline, visible depth cues, submerged-road uncertainty, flow/current cues and road-edge visibility. Camera-only depth is uncertain; report calibrated intervals and abstain when no reliable reference exists.
- Two-wheeler dynamics: lean angle, yaw/roll/pitch, acceleration, braking, wheel speed, traction/slip and load; require synchronized vehicle-state signals and controlled ground truth.
- Temporal prediction: hazard approach, stopping distance, evasive space, wet-surface transition and stability-risk cues.
- Safety: rider advisory only; no automatic steering/braking claim; warning latency and false alarms measured under controlled conditions.
- Critical gap: this wave did not identify a clearly rights-cleared, commercially usable, real-world motorcycle/scooter dataset combining forward video, road condition, vehicle dynamics and ground-truth traction. Build a consented, instrumented pilot dataset rather than pretending car data validates two-wheel physics.

## Shared AI Core — reusable perception capabilities
- Foundation encoders and feature extraction; detection/instance segmentation; semantic/panoptic segmentation; depth/3D geometry; tracking and temporal fusion; occupancy/traversability; multimodal fusion; uncertainty/OOD; open-vocabulary grounding; anomaly/event detection; calibration; data/model/experiment registry.
- Keep separate task heads and product-specific ontologies. Share representation and tooling only when transfer is demonstrated; do not force a single universal output schema.
- Evaluate each shared capability on product-held-out and geography/site-held-out splits to detect negative transfer.
- Models, weights, toolchains, SDKs, compute and hardware must pass PUI89 commercial-use and technology-origin/control rules independently of the dataset's origin.

## Recommended execution order
1. **Immediate rights/manifest checks:** FZI-AURA; TartanGround small manifest/dry-run; GrandTour access/rights; broccoli dataset; THUD++ licence/platform; A2D2 ND interpretation.
2. **Coconut data gap:** prioritise real coconut orchard capture with expert four-class labels and measured 3D target/stem location; use fruit datasets only for transferable detection/segmentation.
3. **Sentinel/NOMAD/HOME:** use TartanGround simulation for controlled coverage; GrandTour for real quadruped perception; THUD++ for dynamic indoor scenes after rights clear; create physical test protocols for steps, ramps, thresholds, slip and contact.
4. **SUV:** compare FZI-AURA against ZOD and A2D2 using sensor/task coverage, not raw image count. Keep geographic and scene splits separated.
5. **Scooter:** design an original consented two-wheeler data capture protocol with camera, IMU, wheel speed and controlled safe test conditions; flood-depth benchmark must have independent depth ground truth.
6. **No bulk download:** choose a small representative slice, calculate storage and compute first, pin source version, checksum files, scan archives, audit annotations/privacy/provenance, and obtain Founder approval before any training.

## Evidence boundary
- New candidates screened in Wave 54: 8.
- Candidate binary downloads/ingestion: 0.
- Archive, privacy, malware, checksum, duplicate or annotation scans: 0.
- Model training, test, validation or evaluation runs: 0.
- No paid services, cloud GPU, purchases, GitHub Actions, merge or deployment.
- This report is a source discovery and coverage specification; candidate status is not approval to train.
