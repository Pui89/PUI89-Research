# Section 2 — Initial Civilian Literature Scan
Date: 2026-12-21
Status: DISCOVERED / PRELIMINARY; not a systematic review

## Search boundary
Initial targeted scan of recent peer-reviewed and scholarly records for civilian camera-free sensing, indoor occupancy, terrain/robot sensing and acoustic/material/contact sensing. This is not an exhaustive systematic review, patent search, or final novelty audit.

## Findings that affect research design

### 1. Wi-Fi CSI occupancy sensing is an established and active area
- Armenta-Garcia et al. (2024), *Wireless sensing applications with Wi-Fi Channel State Information, preprocessing techniques, and detection algorithms: A survey*, Computer Communications. DOI: https://doi.org/10.1016/j.comcom.2024.06.011
- Zhu et al. (2024), *Commodity Wi-Fi-Based Wireless Sensing Advancements over the Past Five Years*, Sensors. DOI: https://doi.org/10.3390/s24227195
- Jung et al. (2025), *Implementing Wi-Fi CSI-based room-level occupancy Estimation: an experimental study in multi-zone residential environments*, Journal of Building Engineering. DOI: https://doi.org/10.1016/j.jobe.2025.113155

Implication for HM01: generic Wi-Fi presence/occupancy classification is unlikely to be a sufficient novelty claim. Potentially defensible questions must target measurable generalization limits, multi-zone separation without identity inference, calibrated uncertainty/abstention, privacy-preserving evaluation, or robust transfer across room layouts. These are hypotheses to test, not novelty claims.

### 2. IMU-based surface classification and LiDAR-IMU terrain fusion already exist
- Al-refai et al. (2025), *Surface Classification from Robot Internal Measurement Unit Time-Series Data Using Cascaded and Parallel Deep Learning Fusion Models*, Machines. DOI: https://doi.org/10.3390/machines13030251
- Wang et al. (2025), *Terrain preview detection system based on loosely coupled and tightly coupled fusion with lidar and IMU*, Measurement. DOI: https://doi.org/10.1016/j.measurement.2024.115924
- Zheng et al. (2025), *Visual-inertial-wheel SLAM with high-accuracy localization measurement for wheeled robots on complex terrain*, Measurement. DOI: https://doi.org/10.1016/j.measurement.2024.116356

Implication for SE01, SE02 and SC02: basic surface classification, terrain preview and generic IMU/LiDAR fusion are crowded directions. Differentiate through physics-based separation of terrain-induced and platform-induced anomalies, explicit observability/identifiability analysis, controlled counterfactual simulator interventions, uncertainty calibration and failure/UNKNOWN reporting. SE02/SC02 require especially strict confounder control.

### 3. Active acoustic sensing for contact localization is already demonstrated
- Thompson et al. (2025), *Active acoustic sensing for determining touch location on an elastic surface*, Journal of Sound and Vibration. DOI: https://doi.org/10.1016/j.jsv.2024.118667

Implication for CH02/NM02/HM02: generic acoustic touch/contact localization is not enough. Research should specify a material/contact property, controlled excitation, independent physical measurement, confounders (geometry, moisture, temperature, load, mounting), and generalization across specimens.

## Preliminary prioritization update
- **HM01 — CONDITIONAL/HOLD:** useful civilian privacy application, but generic occupancy is crowded; novelty must be uncertainty/generalization/privacy evaluation, not another classifier.
- **SE02 — CONDITIONAL/HOLD:** potentially stronger research question if terrain-vs-robot anomaly separation is formally identifiable and simulator ground truth is independently defined.
- **SC02 — CONDITIONAL/HOLD:** potentially useful but high confounding from speed, load, tire, rider and surface; require controlled dynamics and explicit UNKNOWN.
- **CH02 — CONDITIONAL/HOLD:** material/contact estimation is promising only if target properties are measurable and independent from signal-derived predictions.
- All remaining topics stay in the 12-topic portfolio pending topic-specific literature and patent searches.

## Limitations
- Search results are an initial sample, not a complete systematic review.
- No patent landscape or citation-network analysis completed.
- No full-text critical appraisal completed.
- No dataset rights audit completed.
- No novelty, Q1 suitability, or publication readiness is established.
