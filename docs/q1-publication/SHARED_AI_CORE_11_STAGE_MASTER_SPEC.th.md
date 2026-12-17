# PUI89 Shared AI Core — Unified 11-Stage Research & Engineering Methodology

**Document status:** DOCUMENTED / PARTIALLY IMPLEMENTED (Stages 01–03 prototype only)  
**Implementation status:** Stages 01–03 prototype implemented; Stages 04–11 NOT YET IMPLEMENTED  
**Scope:** Six products × twelve research topics  
**Branch:** `research/shared-ai-core-11-stage-20261216`

> This specification defines a reusable research and engineering workflow. It does not claim that datasets have been acquired, models trained, hardware deployed, or physical systems validated.

## 1. Purpose and architecture

PUI89 Shared AI Core is common research infrastructure for the six PUI89 products. It is not a seventh product. Each research topic retains its own research question, data rights review, dataset, ground-truth definition, model configuration, metrics, experiments and validation evidence.

The core provides reusable contracts and tools for:
- synthetic data and deterministic ground-truth generation;
- data provenance, rights and quality validation;
- model registry, training and optional adaptation;
- multimodal and temporal processing where justified;
- uncertainty and out-of-distribution (OOD) assessment;
- edge inference and independent safety control;
- reproducible evaluation and evidence records.

## 2. Unified 11-stage workflow

### Stage 01 — Synthetic Data Generation
Generate images, video, 3D scenes, geometry, trajectories and sensor signals using documented procedural generators, simulators and physics models. Record generator version, configuration, random seed, coordinate frame, units, simulator version and source assets. Synthetic samples must be distinguishable from physical observations.

### Stage 02 — Automatic Ground-Truth Generation
Generate labels only from traceable deterministic sources: scene geometry, calibrated measurements, simulator states, physics, sensor states, metadata and explicitly versioned deterministic rules. Human annotation and pseudo-labels are prohibited under the current PUI89 research policy. Model predictions must never be treated as ground truth. Unsupported or ambiguous targets must be `UNKNOWN` / abstained, not guessed. Preserve synthetic GT and physical GT as separate evidence classes.

### Stage 03 — Data Validation
Validate schema, file integrity, SHA-256, provenance, rights, privacy, label validity, coordinate frames, units, timestamps, sensor calibration, duplicate content, missing values, class distribution and train/validation/test leakage. Rights approval is file-level and must explicitly cover commercial use and AI training. Quarantine unreviewed data; do not train on HOLD or REJECT assets.


### Stage 01–03 prototype implementation record

A standard-library-only prototype now exists at `tools/shared_ai_core/synthetic_vertical_slice.py`.

Implemented capabilities:
- Stage 01: seeded procedural scene sequence; PPM RGB frames, PGM depth maps, JSON 3D scene/simulator states, CSV geometry-sampled LiDAR-like points and JSONL idealized IMU signals.
- Stage 02: JSONL labels derived directly from scene geometry and projection rules; records explicitly state `human_annotation: false` and `pseudo_label: false`.
- Stage 03: manifest SHA-256 and byte-size verification, safe relative-path checks, modality presence, timestamp ordering and label-to-scene geometry consistency checks.
- Five standard-library unit tests cover generation, reproducibility, tamper detection, pseudo-label policy and no-overwrite behavior.

Run from repository root:

```bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

Prototype limitations: orthographic toy scene; no photorealism; LiDAR-like points and IMU are idealized deterministic data, not calibrated sensor simulation; frames are not encoded as MP4; no physical validity, sim-to-real transfer, model training or training authorization is claimed. A validation PASS is an internal consistency/integrity check against the manifest, not a signed authenticity proof or external rights approval.

### Stage 04 — AI Model Training
Define a task-specific baseline before selecting a more complex model. Record model and weight provenance, exact version/hash, license, allowed use, training configuration, seed, environment, hardware, runtime, dataset split and logs. Use only models whose origin/control and usage rights pass PUI89 policy. Training is complete only when an actual run, checkpoint and logs exist.

### Stage 05 — LoRA / Fine-tuning
Optional, not mandatory. Apply only when the base model supports the method, rights permit adaptation, a baseline exists, and available compute is sufficient. Record adapter configuration (including rank/alpha/target modules where applicable), trainable parameter count, checkpoint hash, training cost/runtime and comparison against the unadapted baseline. Do not fine-tune merely to claim LoRA usage.

### Stage 06 — Multimodal Sensor Fusion
Fuse only modalities required by the research question, such as RGB, video, depth, LiDAR, IMU, joint/force sensors, audio or vehicle telemetry. Before fusion, validate timestamps, calibration, coordinate transforms, units, synchronization, missing-sensor behavior and uncertainty. Establish single-modality baselines before multimodal claims. Sensor fusion is conditional by topic, not mandatory for every model.

### Stage 07 — Temporal AI
For sequence tasks, define sampling rate, time window, sequence boundaries, temporal labels, synchronization and event definitions. Prevent leakage across adjacent frames, repeated scenes, routes, subjects or sessions. Compare temporal models against appropriate frame-wise or non-temporal baselines. Temporal AI is conditional on the research question.

### Stage 08 — Uncertainty & OOD Detection
Measure predictive uncertainty and detect inputs outside the validated training distribution. Evaluate calibration, risk–coverage, abstention, OOD detection and failure cases using independent splits and controlled distribution shifts. Preserve `UNKNOWN` / abstain behavior. Confidence scores are not proof of correctness or safety.

### Stage 09 — Edge AI Deployment
Optimize for the intended target only after model quality is established. Candidate methods include ONNX export, quantization, pruning, distillation and runtime-specific optimization. Measure target-device latency, throughput, peak memory, power/energy where measurable, thermal behavior and accuracy degradation. Exporting a model is not evidence of deployment; deployment requires a real target runtime and recorded tests. Do not assume cloud or wireless connectivity is available.

### Stage 10 — Safety-Critical Control
Keep safety enforcement independent of cloud services and wireless networks. AI may provide perception or proposals, but a separately specified local controller must enforce limits, interlocks, safe-stop and emergency-stop behavior. Define hazard analysis, operating limits, fault detection, watchdogs, degraded modes, manual override and recovery behavior. Test controller faults and sensor/network loss. Simulation-only results must not be represented as physical safety validation. No autonomous actuation claim is allowed without system-specific hazard analysis and hardware evidence.

### Stage 11 — Evaluation & Validation
Use predeclared metrics, baselines, independent test sets, repeated trials where appropriate, confidence intervals/statistical analysis, ablations, robustness tests, OOD tests and documented failure analysis. Separate synthetic evaluation, permitted real-data evaluation, hardware-in-the-loop tests and physical field validation. A result is VALIDATED only against explicit acceptance criteria with reproducible evidence and independent review where required.

## 3. Cross-cutting gates

These gates apply throughout the pipeline, not only at one stage:

1. **Rights and origin gate:** lawful access; commercial-use and AI-training rights; provenance; privacy; PUI89 origin/control restrictions; no paid resources or Kaggle under current policy.
2. **No-human-label / no-pseudo-label gate:** deterministic, measured or simulator-derived GT only; unsupported values become `UNKNOWN`.
3. **Reproducibility gate:** immutable data/model hashes, versioned code/configuration, seeds, environment and logs.
4. **Data separation gate:** leakage-resistant train/validation/test splits; preserve independent external/physical evaluation.
5. **Safety gate:** AI output is not a safety controller; local safety mechanisms must work without wireless/cloud dependencies.
6. **Evidence gate:** never promote a planned activity to implemented, trained, tested or validated without actual evidence.

## 4. Twelve-topic portfolio mapping

The following topic identities and titles are taken from the current 12-topic research framework. Stage applicability is task-dependent; the table does not imply that every topic requires every modality.

| ID | Canonical research topic | Product |
|---|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations | Coconut Harvest AI |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | Coconut Harvest AI |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | PUI89 Sentinel |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | PUI89 Sentinel |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation | AI HOME |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment | AI HOME |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data | AI NOMAD |
| N02 | Privacy-Preserving Context-Aware Travel Environment Perception | AI NOMAD |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | PUI89 AI Global SUV |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | PUI89 AI Global SUV |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | AI Step-Through Scooter |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | AI Step-Through Scooter |

**Canonical identity control (17 December 2026):** The topic table above is synchronized to `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`. The previous N01/N02 wheel–terrain definitions and older topic titles are superseded and must not be used for active dataset, GT, experiment or publication planning. See the registry's AI NOMAD correction/migration record. Research questions and experiment-level definitions are governed by `PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md` and the Version 1.1 topic protocols.

## 5. Stage applicability matrix

Legend: **R** = required as a documented gate; **C** = conditional on task and available evidence; **—** = not presumed necessary.

| Topic | 01 Synthetic | 02 Auto GT | 03 Validate | 04 Train | 05 LoRA | 06 Fusion | 07 Temporal | 08 UQ/OOD | 09 Edge | 10 Safety | 11 Eval |
|---|---|---|---|---|---|---|---|---|---|---|---|
| C01 | R | R | R | R | C | C | R | R | C | C | R |
| C02 | R | R | R | R | C | C | C | R | C | C | R |
| S01 | R | R | R | R | C | C | C | R | C | C | R |
| S02 | R | R | R | R | C | C | R | R | C | R | R |
| H01 | R | R | R | R | C | C | C | R | C | C | R |
| H02 | R | R | R | R | C | C | C | R | C | R | R |
| N01 | R | R | R | R | C | C | R | R | C | C | R |
| N02 | R | R | R | R | C | C | C | R | C | R | R |
| V01 | R | R | R | R | C | R | R | R | C | C | R |
| V02 | R | R | R | R | C | R | C | R | C | C | R |
| M01 | R | R | R | R | C | C | C | R | C | C | R |
| M02 | R | R | R | R | C | C | R | R | C | C | R |

The matrix is a planning baseline. Each topic protocol must justify conditional stages and may mark a stage not applicable with a documented rationale.

## 6. Shared registries and evidence contracts

### Dataset Registry
Required fields: dataset ID, source/owner, source URL or acquisition record, file-level provenance, license, commercial-use permission, AI-training permission, privacy review, origin/control screening, SHA-256, modality, split, status (DISCOVERED / SCREENED / APPROVED / HOLD / REJECT), and restrictions.

### Ground-Truth Registry
Required fields: label schema/version, source type, deterministic rule or simulator version, input hashes, coordinate frame, units, timestamp, generation code version, validation checks, synthetic/physical GT flag, and UNKNOWN/abstention reason.

### Model Registry
Required fields: model ID, developer, origin/control review, version, weights hash, license, permitted commercial/training/adaptation/deployment use, architecture, input/output schema, dependencies, hardware requirements, benchmark results and known limitations.

### Experiment Evidence Passport
Required fields: topic ID, experiment ID, protocol version, dataset/model/code/config hashes, seed, environment, hardware, training/runtime logs, metrics, uncertainty, failure cases, reviewer, acceptance criteria and status.

## 7. Status vocabulary and promotion rules

Use the portfolio lifecycle:
`PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`

Use separate document/evidence labels where needed:
- `DOCUMENTED`: specification exists.
- `IMPLEMENTED`: code/system exists and is inspectable.
- `TRAINED`: an actual training run and checkpoint exist.
- `TESTED`: test protocol ran and results/logs exist.
- `VALIDATED`: predeclared criteria passed with reproducible evidence.

A stage can be documented while its execution status remains NOT YET IMPLEMENTED. Do not infer downstream completion from upstream completion.

## 8. Resource and dependency policy

Default to zero-cost, local-first and CPU-capable development. Use free resources only where available and permitted. Do not assume free-tier GPU availability, quota, uptime or suitability. No paid APIs, paid cloud/GPU, paid services, purchases or Kaggle unless the founder explicitly changes the policy. Check licenses and origin/control of every model, simulator, runtime, library and hardware dependency before adoption.

## 9. Recommended implementation order

1. Establish common schemas and registries (dataset, GT, model, experiment).
2. Implement file integrity, provenance, rights-state and leakage checks.
3. Build one deterministic synthetic-to-GT vertical slice for a pilot topic.
4. Add baseline training and reproducible evaluation.
5. Add uncertainty/OOD tests.
6. Add optional LoRA only if justified by baseline results and resources.
7. Add sensor fusion and temporal modules where the topic requires them.
8. Add edge benchmarks on available, approved hardware.
9. Specify and test independent local safety controls for relevant physical systems.
10. Replicate the validated workflow across remaining topics.

## 10. Acceptance checklist for each topic

- [ ] Research question, scope and measurable hypotheses approved.
- [ ] Literature review and novelty gap documented; novelty not assumed.
- [ ] Dataset and model rights/origin/privacy screening passed.
- [ ] Synthetic/physical data provenance recorded and separated.
- [ ] Deterministic GT rules and UNKNOWN behavior documented.
- [ ] Data validation and leakage-resistant splits passed.
- [ ] Baselines, metrics and acceptance criteria predeclared.
- [ ] Training and optional adaptation have reproducible logs/checkpoints.
- [ ] Fusion/temporal applicability justified and synchronized where used.
- [ ] Uncertainty/OOD and failure cases evaluated.
- [ ] Edge claims supported by target-device measurements.
- [ ] Safety claims supported by independent controller and system-specific tests.
- [ ] Independent test and validation evidence archived.

## 11. Current implementation statement — updated 16 December 2026

The repository now contains two complementary implementation slices:

- Stages 01–03: the existing deterministic synthetic vertical-slice prototype.
- Shared runtime tranche: `tools/shared_ai_core/shared_runtime.py` with reusable label-policy validation, training preflight, LoRA planning, timestamp alignment, temporal windowing, robust-distance OOD screening, edge-package preflight, fail-closed safety interlock decision logic and classification metrics with abstention accounting.
- Portfolio registry: `tools/shared_ai_core/portfolio_12x6.json` records all 12 canonical topics and six products (72 portfolio workstreams).
- Tests: `tools/shared_ai_core/test_shared_runtime.py` contains unit tests for the runtime contracts.

**Implementation boundary:** Stage 04 is a gated training plan, not a training run. Stage 05 is a LoRA configuration plan, not an adapter. Stage 06 is timestamp-nearest alignment, not sensor calibration. Stage 07 is sequence windowing, not a temporal model. Stage 08 is a screening score, not calibrated OOD probability. Stage 09 is package preflight, not edge export/deployment. Stage 10 is a pure decision function, not a certified controller or actuator. Stage 11 computes basic metrics but does not constitute independent validation.

The new runtime tests are committed but **NOT YET RUN in this GitHub change**. No training, fine-tuning, model download, edge deployment, hardware actuation, GitHub Actions, paid service or physical validation was performed. Rights/privacy/origin approvals remain file/model-level gates. See `tools/shared_ai_core/SHARED_RUNTIME_IMPLEMENTATION.md` for commands, usage and limitations.


---

## ฉบับภาษาไทย (Thai Version)

ส่วนนี้เป็นคำอธิบายภาษาไทยคู่ขนานกับข้อกำหนดภาษาอังกฤษด้านบน โดยคง Stage ID, Topic ID, schema, คำสั่ง และสถานะ canonical ไว้ตามต้นฉบับ หากมีความแตกต่างด้านถ้อยคำ ให้ยึดข้อกำหนดเชิงเทคนิคและรหัสอ้างอิงในฉบับภาษาอังกฤษเป็นหลัก

### สถานะและวัตถุประสงค์

Shared AI Core เป็นโครงสร้างพื้นฐานวิจัยและวิศวกรรมร่วมของผลิตภัณฑ์ PUI89 ทั้ง 6 รายการ ไม่ใช่ผลิตภัณฑ์ลำดับที่ 7 ขอบเขตครอบคลุม 12 หัวข้อ รวม 72 workstreams เอกสารนี้กำหนดกระบวนการที่นำกลับมาใช้ซ้ำได้ ไม่ใช่หลักฐานว่าดาวน์โหลดข้อมูล ฝึกโมเดล ติดตั้งฮาร์ดแวร์ หรือผ่านการตรวจสอบระบบจริงแล้ว ปัจจุบันมีต้นแบบ Stage 01–03 เท่านั้น ส่วน Stage 04–11 ยังไม่ได้พัฒนาเป็นระบบใช้งานครบถ้วน

### 1. สถาปัตยกรรมและความสามารถร่วม

ระบบกลางควรรองรับการสร้างข้อมูลสังเคราะห์และ deterministic Ground Truth, การตรวจสอบสิทธิ์และคุณภาพข้อมูล, ทะเบียนโมเดลและการฝึก, การประมวลผลหลาย modality และข้อมูลตามเวลาเมื่อจำเป็น, การประเมิน uncertainty/OOD, Edge AI, safety control ที่แยกจาก AI และการประเมินผลที่ทำซ้ำได้ แต่ละหัวข้อยังต้องมีคำถามวิจัย ชุดข้อมูล นิยาม GT โมเดล metrics การทดลอง และหลักฐานของตนเอง

### 2. กระบวนการทำงาน 11 ขั้นตอน

**Stage 01 — Synthetic Data Generation (การสร้างข้อมูลสังเคราะห์)**  
สร้างภาพ วิดีโอ ฉาก 3 มิติ geometry, trajectories และสัญญาณเซนเซอร์ด้วย procedural generators, simulators หรือ physics models ที่มีเอกสารกำกับ ต้องบันทึกเวอร์ชัน generator, configuration, random seed, coordinate frame, หน่วยวัด, simulator version และ source assets และต้องแยกข้อมูลสังเคราะห์ออกจากข้อมูลจริงอย่างชัดเจน

**Stage 02 — Automatic Ground-Truth Generation (การสร้าง Ground Truth อัตโนมัติ)**  
สร้าง label จากแหล่งที่ตรวจสอบย้อนกลับได้เท่านั้น เช่น scene geometry, calibrated measurements, simulator states, physics, sensor states, metadata และ deterministic rules ที่ระบุเวอร์ชัน นโยบาย PUI89 ปัจจุบันห้าม human annotation และ pseudo-labels ห้ามใช้ผลทำนาย AI เป็น Ground Truth หากไม่มีหลักฐานหรือกำกวมให้ใช้ `UNKNOWN` หรือ abstain ห้ามเดา และต้องแยก Synthetic GT กับ Physical GT เป็นคนละประเภทหลักฐาน

**Stage 03 — Data Validation (การตรวจสอบข้อมูล)**  
ตรวจ schema, file integrity, SHA-256, provenance, license/rights, privacy, label validity, coordinate frames, units, timestamps, sensor calibration, duplicates, missing values, class distribution และ train/validation/test leakage สิทธิ์ต้องผ่านการตรวจระดับไฟล์และครอบคลุม commercial use กับ AI training ข้อมูลที่ยังไม่ผ่านให้เก็บใน quarantine และห้ามฝึกจากสถานะ HOLD หรือ REJECT

**ต้นแบบ Stage 01–03 ที่มีอยู่**  
ต้นแบบ Python standard-library-only อยู่ที่ `tools/shared_ai_core/synthetic_vertical_slice.py` โดยสร้าง PPM RGB, PGM depth, JSON 3D scene/simulator states, CSV จุด LiDAR-like และ JSONL idealized IMU; สร้าง label จาก geometry/projection rules พร้อมระบุว่าไม่มี human annotation และ pseudo-label; ตรวจ SHA-256, byte size, relative paths, modality, timestamp order และความสอดคล้องของ label กับ geometry มี unit tests 5 รายการสำหรับ generation, reproducibility, tamper detection, pseudo-label policy และ no-overwrite

คำสั่งจาก repository root:

```bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

ข้อจำกัดของต้นแบบ: เป็นฉาก orthographic แบบง่าย ไม่ใช่ภาพ photorealistic; LiDAR-like และ IMU เป็นข้อมูล deterministic ในอุดมคติ ไม่ใช่ sensor simulation ที่ calibrated; ภาพยังไม่ encode เป็น MP4; ยังไม่มีหลักฐาน physical validity, sim-to-real transfer, model training หรือ training authorization ผล PASS เป็นเพียง internal consistency/integrity check เทียบ manifest ไม่ใช่การรับรองความแท้หรือการอนุมัติสิทธิ์จากภายนอก

**Stage 04 — AI Model Training (การฝึกโมเดล)**  
กำหนด task-specific baseline ก่อนเลือกโมเดลซับซ้อน บันทึกที่มา/เวอร์ชัน/hash/license/สิทธิ์ของโมเดลและ weights, configuration, seed, environment, hardware, runtime, data split และ logs ใช้เฉพาะโมเดลที่ผ่านข้อกำหนด origin/control และสิทธิ์ของ PUI89 จะถือว่าฝึกแล้วเมื่อมี training run จริง checkpoint และ logs

**Stage 05 — LoRA / Fine-tuning (การปรับแต่งโมเดล)**  
เป็นทางเลือก ไม่ใช่ข้อบังคับ ใช้เมื่อ base model รองรับ สิทธิ์อนุญาต มี baseline และ compute เพียงพอ บันทึก rank/alpha/target modules, จำนวน trainable parameters, checkpoint hash, เวลา/ต้นทุน และผลเทียบ baseline ห้ามทำเพียงเพื่อกล่าวอ้างว่าใช้ LoRA

**Stage 06 — Multimodal Sensor Fusion (การรวมข้อมูลหลายเซนเซอร์)**  
รวมเฉพาะ modality ที่โจทย์ต้องใช้ เช่น RGB/video, depth, LiDAR, IMU, joint/force sensors, audio หรือ vehicle telemetry ก่อนรวมต้องตรวจ timestamps, calibration, coordinate transforms, units, synchronization, missing-sensor behavior และ uncertainty ต้องมี single-modality baselines ก่อนกล่าวอ้างประโยชน์จาก fusion และไม่บังคับใช้กับทุกหัวข้อ

**Stage 07 — Temporal AI (AI ตามลำดับเวลา)**  
สำหรับ sequence tasks ต้องกำหนด sampling rate, time window, sequence boundaries, temporal labels, synchronization และ event definitions ป้องกัน leakage จากเฟรม ฉาก เส้นทาง บุคคล หรือ session ที่เกี่ยวข้อง เปรียบเทียบกับ frame-wise/non-temporal baselines ใช้เมื่อโจทย์วิจัยจำเป็น

**Stage 08 — Uncertainty & OOD Detection (ความไม่แน่นอนและข้อมูลนอก distribution)**  
ประเมิน predictive uncertainty, calibration, risk–coverage, abstention, OOD detection และ failure cases ด้วย independent splits และ controlled distribution shifts ต้องคงพฤติกรรม `UNKNOWN`/abstain คะแนน confidence ไม่ใช่หลักฐานว่าถูกต้องหรือปลอดภัย

**Stage 09 — Edge AI Deployment (การติดตั้ง Edge AI)**  
ปรับโมเดลสำหรับอุปกรณ์เป้าหมายหลังยืนยันคุณภาพแล้ว อาจใช้ ONNX export, quantization, pruning, distillation หรือ runtime optimization ต้องวัด latency, throughput, peak memory, power/energy เมื่อวัดได้, thermal behavior และ accuracy degradation บนอุปกรณ์จริง การ export ไม่เท่ากับ deployment ต้องมี target runtime และผลทดสอบ ห้ามสมมติว่ามี cloud หรือ wireless เสมอ

**Stage 10 — Safety-Critical Control (การควบคุมเพื่อความปลอดภัย)**  
ระบบ safety ต้องแยกจาก cloud และ wireless AI ทำหน้าที่ perception/เสนอทางเลือกได้ แต่ local controller ที่กำหนดแยกต้องบังคับ limits, interlocks, safe-stop และ emergency-stop ระบุ hazard analysis, operating limits, fault detection, watchdog, degraded modes, manual override และ recovery behavior ทดสอบ controller faults รวมถึง sensor/network loss ผล simulation อย่างเดียวไม่ใช่ physical safety validation และห้ามกล่าวอ้าง autonomous actuation หากไม่มี hazard analysis เฉพาะระบบและหลักฐาน hardware

**Stage 11 — Evaluation & Validation (การประเมินและตรวจสอบยืนยัน)**  
กำหนด metrics ล่วงหน้า ใช้ baselines และ independent test sets ทำซ้ำเมื่อเหมาะสม รายงาน confidence intervals/statistics, ablations, robustness, OOD และ failure analysis แยกผล synthetic, real-data ที่ได้รับอนุญาต, hardware-in-the-loop และ physical field validation จะใช้สถานะ VALIDATED ได้เมื่อผ่าน acceptance criteria ที่กำหนดไว้ มีหลักฐานทำซ้ำได้ และมี independent review เมื่อจำเป็น

### 3. ประตูควบคุมที่ใช้กับทุก Stage

1. **Rights/origin:** ต้องเข้าถึงโดยชอบ มี commercial-use และ AI-training rights, provenance, privacy review และผ่านข้อจำกัด origin/control ของ PUI89; ปัจจุบันไม่ใช้ paid resources หรือ Kaggle
2. **No human labels / no pseudo-labels:** ใช้ GT จาก deterministic rules, measurements หรือ simulator เท่านั้น; ข้อมูลที่ไม่รองรับเป็น `UNKNOWN`
3. **Reproducibility:** เก็บ immutable hashes, code/config versions, seeds, environment และ logs
4. **Data separation:** ป้องกัน leakage ระหว่าง train/validation/test และเก็บ external/physical evaluation ที่เป็นอิสระ
5. **Safety:** AI output ไม่ใช่ safety controller; safety mechanism ต้องทำงานได้โดยไม่พึ่ง cloud/wireless
6. **Evidence:** ห้ามเลื่อนสถานะเป็น implemented, trained, tested หรือ validated หากไม่มีหลักฐานจริง

### 4. พอร์ตโฟลิโอ 12 หัวข้อ

| ID | หัวข้องานวิจัย | ผลิตภัณฑ์ |
|---|---|---|
| C01 | การจำแนกกลุ่มลักษณะภายนอกของมะพร้าวจากภาพภายใต้ความแปรผันของภาพ | Coconut Harvest AI |
| C02 | การระบุตำแหน่งมะพร้าว 3 มิติและสร้างรูปทรงกลับคืนโดยคำนึงถึงการบดบัง | Coconut Harvest AI |
| S01 | การประเมินความสามารถในการผ่านภูมิประเทศโดยพิจารณาสภาพหุ่นยนต์และ uncertainty | PUI89 Sentinel |
| S02 | การแยกแรงสั่นจากภูมิประเทศออกจากความผิดปกติของหุ่นยนต์ด้วยหลักฟิสิกส์ | PUI89 Sentinel |
| H01 | การประมาณการมีคนอยู่ในพื้นที่โดยไม่ระบุตัวบุคคลและคุ้มครอง privacy | AI HOME |
| H02 | การตรวจจับอันตรายในบ้านหลายเซนเซอร์ที่คำนึงถึง sensor faults และการประเมินหลักฐาน | AI HOME |
| N01 | การสร้างเหตุการณ์การจัดการสัมภาระกลับคืนจากข้อมูลเซนเซอร์หลายรูปแบบ | AI NOMAD |
| N02 | การรับรู้สภาพแวดล้อมการเดินทางตามบริบทโดยคุ้มครอง privacy | AI NOMAD |
| V01 | การรับรู้ถนนและอันตรายจากน้ำจากมุมมองยานยนต์ในสภาพแวดล้อมเลวร้าย | PUI89 AI Global SUV |
| V02 | การประเมินความเสี่ยงยานยนต์จากเซนเซอร์หลายชนิดที่ไม่พร้อมกัน พร้อม abstention เมื่อเซนเซอร์ขัดข้อง | PUI89 AI Global SUV |
| M01 | การประมาณความลึกน้ำท่วมจากมุมมองผู้ขับขี่และประเมินอันตรายต่อรถสองล้อ | AI Step-Through Scooter |
| M02 | การตรวจจับความผิดปกติด้านเสถียรภาพรถสองล้อด้วยหลักฟิสิกส์เมื่อเซนเซอร์ขัดข้อง | AI Step-Through Scooter |

**การควบคุม canonical (17 ธันวาคม 2026):** ตารางนี้ต้องตรงกับ `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` นิยาม N01/N02 เดิมที่เกี่ยวกับ wheel–terrain และชื่อหัวข้อรุ่นเก่าถูกแทนที่แล้ว ห้ามใช้วางแผน dataset, GT, experiment หรือ publication ปัจจุบัน ให้ยึด AI NOMAD correction/migration record, `PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md` และ topic protocols รุ่น 1.1

### 5. ตารางการใช้ Stage ตามหัวข้อ

สัญลักษณ์ R = ต้องมีเป็น gate ที่บันทึกไว้, C = ใช้เมื่อโจทย์และหลักฐานรองรับ, — = ไม่ได้กำหนดว่าต้องใช้

| Topic | 01 Synth | 02 GT | 03 Validate | 04 Train | 05 LoRA | 06 Fusion | 07 Temporal | 08 UQ/OOD | 09 Edge | 10 Safety | 11 Eval |
|---|---|---|---|---|---|---|---|---|---|---|
| C01 | R | R | R | R | C | C | R | R | C | C | R |
| C02 | R | R | R | R | C | C | C | R | C | C | R |
| S01 | R | R | R | R | C | C | C | R | C | C | R |
| S02 | R | R | R | R | C | C | R | R | C | R | R |
| H01 | R | R | R | R | C | C | C | R | C | C | R |
| H02 | R | R | R | R | C | C | C | R | C | R | R |
| N01 | R | R | R | R | C | C | R | R | C | C | R |
| N02 | R | R | R | R | C | C | C | R | C | R | R |
| V01 | R | R | R | R | C | R | R | R | C | C | R |
| V02 | R | R | R | R | C | R | C | R | C | C | R |
| M01 | R | R | R | R | C | C | C | R | C | C | R |
| M02 | R | R | R | R | C | C | R | R | C | C | R |

ตารางนี้เป็น baseline สำหรับวางแผน แต่ละ topic protocol ต้องให้เหตุผลสำหรับ Stage ที่เป็น conditional หรือระบุว่าไม่เกี่ยวข้อง

### 6. ทะเบียนกลางและหลักฐานที่ต้องจัดเก็บ

- **Dataset Registry:** dataset ID, source/owner, URL หรือ acquisition record, file-level provenance, license, commercial-use permission, AI-training permission, privacy review, origin/control screening, SHA-256, modality, split, status และ restrictions
- **Ground-Truth Registry:** label schema/version, source type, deterministic rule หรือ simulator version, input hashes, coordinate frame, units, timestamp, generation code version, validation checks, synthetic/physical GT flag และเหตุผล UNKNOWN/abstention
- **Model Registry:** model ID, developer, origin/control review, version, weights hash, license, สิทธิ์ commercial/training/adaptation/deployment, architecture, input/output schema, dependencies, hardware requirements, benchmarks และ limitations
- **Experiment Evidence Passport:** topic/experiment ID, protocol version, dataset/model/code/config hashes, seed, environment, hardware, training/runtime logs, metrics, uncertainty, failure cases, reviewer, acceptance criteria และ status

### 7. คำศัพท์สถานะและกติกา

วงจรสถานะ: `PROPOSED → DISCOVERED → SCREENED → APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`

- `DOCUMENTED` = มีเอกสารข้อกำหนด
- `IMPLEMENTED` = มีโค้ด/ระบบที่ตรวจสอบได้
- `TRAINED` = มี training run จริงและ checkpoint
- `TESTED` = รัน test protocol และมีผล/logs
- `VALIDATED` = ผ่านเกณฑ์ที่กำหนดล่วงหน้าพร้อมหลักฐานทำซ้ำได้

เอกสารอาจ DOCUMENTED แต่การดำเนินงานยัง NOT YET IMPLEMENTED ห้ามอนุมานว่าขั้นตอนถัดไปเสร็จจากความสำเร็จของขั้นตอนก่อนหน้า

### 8. นโยบายทรัพยากรและ dependency

ใช้แนวทาง zero-cost, local-first และรองรับ CPU เป็นค่าเริ่มต้น ใช้ทรัพยากรฟรีเฉพาะที่มีและได้รับอนุญาต ห้ามสมมติว่า free-tier GPU มี quota, uptime หรือประสิทธิภาพเพียงพอ ปัจจุบันห้าม paid APIs, paid cloud/GPU, paid services, purchases และ Kaggle เว้นแต่ผู้ก่อตั้งเปลี่ยนนโยบายอย่างชัดเจน ต้องตรวจ license และ origin/control ของ model, simulator, runtime, library และ hardware dependency ทุกตัว

### 9. ลำดับการพัฒนาที่แนะนำ

1. กำหนด schema/registry กลางสำหรับ dataset, GT, model และ experiment
2. ทำ file integrity, provenance, rights-state และ leakage checks
3. สร้าง deterministic synthetic-to-GT vertical slice สำหรับหัวข้อนำร่อง
4. เพิ่ม baseline training และ reproducible evaluation
5. เพิ่ม uncertainty/OOD tests
6. เพิ่ม LoRA เฉพาะเมื่อ baseline และทรัพยากรสนับสนุน
7. เพิ่ม sensor fusion/temporal เฉพาะหัวข้อที่จำเป็น
8. วัด edge benchmarks บนอุปกรณ์ที่มีและได้รับอนุมัติ
9. กำหนดและทดสอบ local safety controls ที่เป็นอิสระ
10. ทำซ้ำ workflow ที่ผ่าน validation กับหัวข้อที่เหลือ

### 10. Checklist การยอมรับรายหัวข้อ

- [ ] อนุมัติคำถามวิจัย ขอบเขต และสมมติฐานที่วัดผลได้
- [ ] บันทึก literature review และ novelty gap โดยไม่กล่าวอ้าง novelty ล่วงหน้า
- [ ] ผ่าน rights/origin/privacy screening ของ dataset และ model
- [ ] บันทึก provenance และแยก synthetic/physical data
- [ ] ระบุ deterministic GT rules และ UNKNOWN behavior
- [ ] ผ่าน data validation และ leakage-resistant splits
- [ ] กำหนด baselines, metrics และ acceptance criteria ล่วงหน้า
- [ ] มี logs/checkpoints ที่ทำซ้ำได้สำหรับ training/adaptation
- [ ] ให้เหตุผลการใช้ fusion/temporal และตรวจ synchronization
- [ ] ประเมิน uncertainty/OOD และ failure cases
- [ ] มี target-device measurements รองรับ Edge claims
- [ ] มี independent controller และ system-specific tests รองรับ Safety claims
- [ ] จัดเก็บ independent test/validation evidence

### 11. สถานะ implementation ปัจจุบัน (อัปเดต 16 ธันวาคม 2026)

ใน repository มี implementation slices ที่เกี่ยวข้องกัน 2 ส่วน:
- **Stage 01–03:** deterministic synthetic vertical-slice prototype
- **Shared runtime tranche:** `tools/shared_ai_core/shared_runtime.py` มี reusable contracts สำหรับ label-policy validation, training preflight, LoRA planning, timestamp alignment, temporal windowing, robust-distance OOD screening, edge-package preflight, fail-closed safety-interlock decision logic และ classification metrics ที่นับ abstention
- **Portfolio registry:** `tools/shared_ai_core/portfolio_12x6.json` บันทึก 12 canonical topics และ 6 products รวม 72 workstreams
- **Tests:** `tools/shared_ai_core/test_shared_runtime.py` มี unit tests สำหรับ runtime contracts

**ขอบเขต implementation:** Stage 04 เป็น training plan/gate ไม่ใช่ training run; Stage 05 เป็น LoRA configuration plan ไม่ใช่ adapter; Stage 06 เป็น timestamp-nearest alignment ไม่ใช่ sensor calibration; Stage 07 เป็น sequence windowing ไม่ใช่ temporal model; Stage 08 เป็น screening score ไม่ใช่ calibrated OOD probability; Stage 09 เป็น package preflight ไม่ใช่ edge export/deployment; Stage 10 เป็น pure decision function ไม่ใช่ certified controller/actuator; Stage 11 คำนวณ basic metrics แต่ยังไม่ใช่ independent validation

**สถานะการทดสอบและข้อจำกัด:** ไฟล์ runtime tests ถูก commit แล้ว แต่ยังไม่ได้รัน tests ใน GitHub change นี้ ไม่มี training, fine-tuning, model download, edge deployment, hardware actuation, GitHub Actions, paid service หรือ physical validation การอนุมัติ rights/privacy/origin ยังต้องตรวจแยกตามไฟล์และโมเดล ดู `tools/shared_ai_core/SHARED_RUNTIME_IMPLEMENTATION.md` สำหรับคำสั่ง วิธีใช้ และข้อจำกัด

### ข้อกำหนดการตีความสถานะ

การเพิ่มฉบับภาษาไทยเป็นการปรับปรุงเอกสารเท่านั้น ไม่ได้เปลี่ยนสถานะ implementation ไม่ได้อนุมัติ dataset/model และไม่ได้เปิด Training Gate การกล่าวอ้างเรื่อง training, testing, safety, deployment หรือ validation ต้องมีหลักฐานการดำเนินงานจริงตามเกณฑ์ในเอกสารนี้
