# AI NOMAD N02 — Fast-Track Research Protocol

**Topic ID:** N02  
**Product:** AI NOMAD  
**Canonical working title:** Motion-Compensated Environmental Hazard Attribution for Energy-Constrained Smart Luggage  
**Version:** 0.1 — proposed protocol  
**Date:** 19 December 2026  
**Status:** DOCUMENTED / PROPOSED. This document records a research plan only. It does not establish novelty, implementation, training, test results, safety, or product readiness.

## 1. Reopening decision and scope

N02 is reopened on this review branch at the user's direction for fast-track investigation alongside the other active research topics. Its former retired status is superseded for this proposal only; merge into the canonical branch remains a separate review action.

**Research problem:** Smart luggage experiences frequent translation, rotation, vibration, handling, and changes in airflow or external exposure. These motion conditions can perturb low-power environmental sensor readings or create transient signals that resemble a hazard. The research investigates whether motion-conditioned compensation and evidence fusion can improve attribution of an environmental event while preserving an explicit UNKNOWN / ABSTAIN outcome when evidence is insufficient.

**Research question (RQ):** Under controlled simulated luggage motion and environmental exposure, does motion-conditioned multimodal sensor compensation improve event-level environmental hazard attribution and reduce false alarms compared with non-compensated and simple threshold baselines, at a measured or simulated energy budget?

**Working hypothesis (H1):** Conditioning environmental sensor interpretation on synchronized IMU-derived motion state, sensor response dynamics, and timestamp uncertainty will improve event attribution and calibration under motion-induced artefacts versus otherwise identical models without motion compensation.

**Null / falsification condition:** If the motion-conditioned method does not outperform the strongest simple baseline on pre-registered event-level metrics across held-out motion/exposure combinations, or if gains disappear under timestamp jitter, sensor drift, or unseen payload/motion profiles, the claimed contribution is not supported.

## 2. Scope boundary

### In scope
- Distinguishing simulated environmental exposure from motion-induced measurement artefacts.
- Low-power sensor modalities suitable for luggage-scale monitoring: IMU plus environmental channels such as temperature, relative humidity, and a simple moisture/water-ingress indicator. Exact channels are subject to feasibility and novelty screening.
- Sensor response lag, motion-conditioned perturbation, timestamp offset/jitter, missing samples, drift, stuck-at faults, and contradictory evidence.
- Event-level attribution, confidence calibration, and abstention / UNKNOWN.
- Explicit energy accounting or a transparent simulator-based energy proxy, including sampling, inference frequency, and duty cycle.

### Out of scope
- Generic travel-scene perception, obstacle detection, route planning, or passenger surveillance.
- N01 luggage handling-event reconstruction or impact/damage diagnosis. N01 remains separate: it studies handling/contact events and impact exposure; N02 studies environmental exposure attribution under motion.
- Claims that the system can detect every hazard, guarantee safety, replace certified smoke/fire/water/temperature alarms, or prevent damage.
- Product deployment, emergency notification, law-enforcement radio transmission, or physical actuation.
- Real-world accuracy or safety claims based only on synthetic experiments.

## 3. Proposed output labels and automatic ground truth

Use deterministic simulator state and analytic rules only. No human annotation, manual correction, or pseudo-labels. Model predictions must never be used as ground truth.

Initial mutually exclusive event labels:
1. `NO_SUPPORTED_ENVIRONMENTAL_EVENT`
2. `THERMAL_EXPOSURE_EVENT`
3. `MOISTURE_INGRESS_EVENT`
4. `ENVIRONMENTAL_SENSOR_ARTEFACT_ONLY` (motion/lag/drift/fault without simulated environmental exposure)
5. `MIXED_EVENT` (environmental exposure and sensor artefact coexist)
6. `UNKNOWN_INSUFFICIENT_EVIDENCE`

The simulator must store separate latent variables for (a) true environmental state, (b) luggage pose and motion, (c) sensor transfer/lag and motion sensitivity, (d) sensor faults, and (e) observed measurements. Labels are generated from those latent states using a versioned deterministic rule set. If the event cannot be unambiguously derived, label it UNKNOWN rather than forcing a class.

Do not treat temperature or humidity thresholds as universally hazardous. Define experimental exposure bands as simulated study conditions, not health, fire, food-safety, or regulatory thresholds.

## 4. Method candidates to compare

- **B0 — Static threshold baseline:** per-channel thresholds and fixed debounce; no motion compensation.
- **B1 — Temporal environmental baseline:** temporal filtering / change detection using environmental channels only.
- **B2 — Motion-aware rule baseline:** IMU-conditioned suppression or correction rules, fully specified and deterministic.
- **M1 — Proposed motion-compensated attribution model:** synchronized IMU and environmental time series, explicit sensor-response dynamics, and event-level fusion. The model must expose uncertainty and abstain when evidence is inadequate.
- **Ablations:** remove IMU; remove response-lag model; remove timestamp uncertainty; remove one environmental channel; disable abstention; vary sampling and duty cycle.

The exact model family is not fixed until the free/local implementation feasibility and closest-prior-work review are completed. Prefer small, reproducible CPU-capable methods before larger models.

## 5. Synthetic experiment design

Generate a factorial synthetic benchmark varying:
- Environmental exposure: absent, gradual, abrupt, intermittent, and mixed exposure.
- Luggage motion: stationary, smooth translation, rotation, repeated acceleration, vibration, and abrupt but non-impact motion.
- Sensor dynamics: response lag, cross-sensitivity, quantization, noise, drift, dropout, stuck-at, and timestamp offset/jitter.
- Operating conditions: payload mass/inertia, sensor mounting orientation, sampling rate, duty cycle, and exposure duration.
- Unseen combinations: hold out combinations of motion profile × exposure pattern × sensor fault, not merely random windows from the same generated episode.

Use fixed public seeds, generator version, parameter manifests, and deterministic scene/event IDs. Split by complete generated episode and scenario family to prevent temporal/window leakage. Keep train/validation/test scenario families disjoint. Freeze the test manifest before model selection.

No external dataset is required for the first synthetic-only feasibility stage. If real data are considered later, require file-level provenance, commercial-use and AI-training rights, privacy review, SHA-256, and approval before use. No paid APIs, paid cloud/GPU, Kaggle, or unapproved downloads/services.

## 6. Metrics and acceptance gates

Primary metrics:
- Event-level macro-F1 and per-class precision/recall.
- False environmental-event alarms per simulated luggage-hour.
- Event detection delay from deterministic event onset.
- UNKNOWN / abstention rate and risk–coverage curve.
- Calibration (e.g., Brier score or expected calibration error, with method stated).
- Robustness degradation across held-out motion, payload, orientation, timestamp, and fault conditions.
- Energy: measured joules on available local hardware where feasible; otherwise clearly labelled proxy from sensor sampling, active time, operation counts, and model runtime. Never report a proxy as measured device energy.

Pre-register the primary comparison and minimum meaningful effect after the baseline pilot, before opening the frozen test set. Report confidence intervals across independent scenario seeds. Preserve negative results and failure cases.

**Gate criteria**
- G0 Scope: distinct from N01 and no safety overclaim.
- G1 Novelty: claim-level literature and patent review of motion compensation, sensor fusion, luggage/environment monitoring, and low-power event attribution. Current status HOLD until documented.
- G2 Protocol: deterministic GT rules, generator, splits, metrics, baselines and analysis plan frozen.
- G3 Implementation: code and smoke tests exist; evidence recorded.
- G4 Experiments: baselines, ablations, robustness and energy accounting executed and reproducible.
- G5 Validation: independent reproduction/review; physical validation remains a separate later gate.

## 7. Fast-track execution board

| Order | Deliverable | Required evidence | Current status |
|---|---|---|---|
| 1 | Scope and RQ | This versioned protocol and N01 separation | DOCUMENTED |
| 2 | Closest-work novelty matrix | Dated papers/patents, claim-level comparison and citations | NOT YET VERIFIED |
| 3 | Sensor and simulator feasibility | Free/local tool audit and explicit sensor transfer assumptions | NOT YET VERIFIED |
| 4 | Deterministic synthetic generator | Source, fixed seeds, unit tests, GT invariants, manifest and hashes | NOT IMPLEMENTED |
| 5 | Baseline implementation | Reproducible B0–B2 code and smoke tests | NOT IMPLEMENTED |
| 6 | Proposed method | M1 source, configuration and unit tests | NOT IMPLEMENTED |
| 7 | Frozen evaluation | Episode-level splits, frozen test manifest and analysis plan | NOT IMPLEMENTED |
| 8 | Experiments and ablations | Machine-readable run records, metrics, uncertainty and failure analysis | NOT RUN |
| 9 | Manuscript assessment | Evidence-backed claims, limitations and independent review | NOT STARTED |

## 8. Immediate next actions

1. Conduct a claim-level novelty screen before committing to a model architecture.
2. Verify that N02 is separable from N01 and from existing sensor-fusion / environmental-monitoring literature.
3. Select the smallest feasible low-power sensor and simulator abstraction; document all assumptions.
4. Implement the deterministic synthetic generator and B0 baseline first.
5. Freeze scenario-family splits and metrics before running M1.

## 9. Evidence and reporting rules

Use the project evidence states: PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED. Use DOCUMENTED / IMPLEMENTED / TESTED / NOT YET VERIFIED for artifact status and PASS / CONDITIONAL-HOLD / REJECT for gate decisions.

A document, plan, code stub, or generated fixture is not a trained model or a validated result. Synthetic-only performance supports conclusions only within the declared simulator assumptions; it does not establish physical-world accuracy, safety, reliability, or deployment readiness.

## 10. ภาษาไทย — สรุปขอบเขต

N02 กลับเข้าสู่กระบวนการศึกษาแบบ Fast-Track ในสถานะ **PROPOSED** บน Review Branch โดยมุ่งศึกษาการแยกเหตุการณ์จากสภาพแวดล้อมจริงในแบบจำลอง ออกจากสัญญาณรบกวนที่เกิดจากการเคลื่อนไหวของกระเป๋า เช่น การหมุน การสั่น การเร่ง และความล่าช้าของเซนเซอร์ โดยใช้ข้อมูล IMU ร่วมกับเซนเซอร์สภาพแวดล้อมที่ใช้พลังงานต่ำ พร้อมระบุความไม่แน่นอนและสถานะ UNKNOWN เมื่อหลักฐานไม่เพียงพอ

แนวทางเริ่มต้นคือสร้างข้อมูลสังเคราะห์ที่มี Ground Truth จากสถานะจำลองและกฎเชิงกำหนดเท่านั้น ไม่ใช้ Human Annotation, Manual Correction หรือ Pseudo-labels จากนั้นเปรียบเทียบ Threshold Baseline, Temporal Baseline, Motion-aware Rule Baseline และวิธีที่เสนอ โดยทดสอบการเปลี่ยนแปลงของท่าทาง น้ำหนักบรรทุก ความล่าช้า เวลาไม่ตรงกัน และความขัดข้องของเซนเซอร์

**สถานะปัจจุบัน:** มีเอกสารกำหนดโจทย์และแผนทดลองแล้ว แต่ยังไม่มีผลตรวจ Novelty, Generator, Code, Training, Experiments หรือ Physical Validation การเปิด N02 ในเอกสารนี้ยังไม่ใช่การยืนยันว่า Novelty ผ่านหรือพร้อมตีพิมพ์ Q1
