# 02 — PUI89 Sentinel: End-to-End Research Plan

**Working study title:** Evidence-aware multimodal anomaly and event detection for privacy-constrained facility monitoring.  
**Status:** Proposed protocol; no deployment, event benchmark or field validation is claimed.

## 1. Scope and boundaries

Study lawful, privacy-preserving facility observation, event/anomaly detection, evidence provenance, uncertainty and human review. Explicitly exclude narcotics detection/screening, X-ray screening, related datasets and forensic spectral research. Do not reintroduce excluded scopes through renamed tasks or borrowed datasets. Avoid identity recognition, biometric identification, profiling or automated enforcement.

**Research question:** Does an evidence-aware method that preserves source provenance, missingness, conflicting observations and abstention improve event-level reliability and reviewer traceability over score-only or conventional fusion baselines?

## 2. Literature and expert review

Review event detection, video anomaly detection, multimodal sensor fusion, calibration, open-set recognition, privacy-preserving monitoring, human factors, alarm fatigue and evidence provenance. Verify the gap against recent surveys and benchmark papers. Seek review from computer vision, privacy/data-protection, facility operations and human-factors experts. Lecturer review must approve the event taxonomy, legal/ethical scope and false-alarm analysis.

## 3. Data and real-world coverage

Use only public datasets with verified terms, institution-provided data with written permission, or controlled recordings with appropriate notices/consent/legal basis. Record jurisdiction, camera/site, field of view, timestamps, retention, privacy masking, modalities and event prevalence. Cover normal activity as well as rare events; synthetic scenarios may supplement but must be labelled synthetic and never presented as real-world evidence. Do not publish identifiable footage or sensitive facility details.

## 4. Event taxonomy and annotation

Define a narrow, operational event taxonomy with normal, uncertain, out-of-scope and sensor-fault labels. Annotate event start/end, location zone at safe granularity, confidence, evidence source and reviewer decision. Create a bilingual annotation handbook. Use independent reviewers on a subset and adjudicate disagreements. Do not infer intent, guilt or identity from appearance or anomaly scores.

## 5. Dataset splits

Group by site, camera, recording session and time block; avoid adjacent frames crossing partitions. Test on unseen sites/cameras where feasible. Maintain a sealed test set. Report event prevalence, camera-hours, missing streams and privacy filtering. Use an external dataset only after licence, taxonomy compatibility and domain differences are documented.

## 6. Models and baselines

Compare rule-based event logic, single-modality detector/anomaly baseline, late-fusion baseline and proposed evidence-aware fusion. Add uncertainty calibration/abstention as a controlled factor. Use only modalities actually available and approved. Exact model provenance, revision, licence and hardware requirements must be cleared. Do not assume that adding modalities improves performance.

## 7. Experiments

- E1: taxonomy and annotation agreement audit.
- E2: single-modality baselines.
- E3: late-fusion versus evidence-aware fusion on identical data.
- E4: missing modality, timestamp drift, camera outage and conflicting evidence fault injection.
- E5: threshold/calibration/abstention analysis.
- E6: unseen site/camera/time test and event prevalence sensitivity.
- E7: human reviewer study only with ethics approval, informed consent and a predeclared protocol.
- E8: edge resource and latency benchmark where a target device is available.

Primary endpoint: event-level recall at a predeclared false-alarm rate, or false alarms per camera-hour with a fixed minimum recall. Choose one before evaluation. Secondary outcomes: precision, missed-event rate, detection delay, PR-AUC, calibration, abstention, evidence-trace completeness and reviewer agreement.

## 8. Statistical plan

Account for clustering by site/camera/session and event prevalence. Report confidence intervals, false alarms per camera-hour, event-level confusion and subgroup performance. Avoid frame-level accuracy as the sole result. Predefine event matching tolerance and handling of overlapping events. Include negative/failure cases and uncertainty.

## 9. Shared AI Core and model governance

Observation stores each permitted sensor/stream event with provenance, timestamp, quality and uncertainty. WorldState represents current, time-bounded facility context and conflicts. ActionProposal is advisory only (e.g., request human review); no enforcement or autonomous intervention. FailureReport records missing streams, clock drift, model failures and false alerts. Evidence Passport links every paper claim to source segments and reviewer status. PUI89-owned weights require cleared lineage, licence, data manifest, training reproducibility, model card, test evidence and approval.

## 10. Thai edition

Provide Thai/English event definitions, privacy notices, reviewer instructions and incident explanations. If language models or speech/text are included, evaluate Thai separately for local vocabulary, code-switching, dialect, transcription/OCR errors and false interpretation. Do not infer Thai performance from English benchmarks.

## 11. Risks and controls

Key risks: privacy harm, false accusation, alarm fatigue, rare-event bias, camera/site leakage and synthetic-to-real confusion. Controls: data minimisation, lawful basis, human review, abstention, event-level metrics, group splits, independent privacy review and strict no-identity/no-enforcement boundary.

## 12. Deliverables

Literature map; approved scope and risk assessment; bilingual event taxonomy; data-rights register; privacy-reviewed dataset manifest; grouped split hashes; baselines and fault-injection suite; statistical analysis; model card; Evidence Passports; manuscript and reproducibility package.

**Exit criteria:** all portfolio gates G0–G9 are supported by reviewable evidence. A synthetic software test passing is not evidence of model accuracy or field effectiveness.


---

## ฉบับภาษาไทย (Thai Edition)

**ชื่อการศึกษา:** การตรวจจับความผิดปกติและเหตุการณ์หลายโมดัลที่คำนึงถึงหลักฐาน สำหรับการเฝ้าสังเกตสถานที่โดยคุ้มครองความเป็นส่วนตัว  
**สถานะ:** Proposed protocol — ยังไม่มีการอ้างว่าติดตั้งใช้งาน มี benchmark เหตุการณ์ หรือผ่าน field validation แล้ว

### 1. ขอบเขตและข้อยกเว้น

ศึกษาการสังเกตพื้นที่อย่างถูกกฎหมายและคุ้มครอง privacy การตรวจจับเหตุการณ์/ความผิดปกติ ที่มาของหลักฐาน uncertainty และ human review โดย **ไม่รวม** การตรวจจับ/คัดกรองยาเสพติด การตรวจ X-ray, datasets ที่เกี่ยวข้อง และ forensic spectral research ห้ามนำขอบเขตที่ยกเว้นกลับมาในชื่อใหม่ หลีกเลี่ยง identity recognition, biometric identification, profiling และ automated enforcement

**คำถามวิจัย:** วิธีที่รักษา provenance, missingness, conflicting observations และ abstention ช่วยเพิ่มความน่าเชื่อถือระดับเหตุการณ์และการตรวจสอบย้อนหลังของผู้ทบทวน เมื่อเทียบกับ score-only หรือ conventional fusion หรือไม่

### 2. วรรณกรรมและผู้เชี่ยวชาญ

ทบทวน event detection, video anomaly detection, multimodal fusion, calibration, open-set recognition, privacy-preserving monitoring, human factors, alarm fatigue และ evidence provenance ตรวจ research gap จาก survey/benchmark ล่าสุด ขอความเห็นผู้เชี่ยวชาญ computer vision, privacy/data protection, facility operations และ human factors ให้ผู้สอนอนุมัติ event taxonomy, legal/ethical scope และ false-alarm analysis

### 3. ข้อมูลและ coverage

ใช้ public datasets ที่ตรวจเงื่อนไขแล้ว ข้อมูลสถาบันที่มีหนังสืออนุญาต หรือ controlled recordings ที่มี notice/consent/legal basis เหมาะสม บันทึก jurisdiction, camera/site, field of view, timestamp, retention, privacy masking, modality และ event prevalence ครอบคลุมกิจกรรมปกติและเหตุการณ์หายากได้ตามข้อมูลจริง ข้อมูลสังเคราะห์ต้องติดป้าย synthetic และห้ามนำเสนอเป็นหลักฐานจริง ห้ามเผยแพร่ภาพที่ระบุตัวบุคคลหรือรายละเอียดสถานที่อ่อนไหว

### 4. Event taxonomy และ Ground Truth

กำหนด taxonomy แคบและปฏิบัติการได้ มี normal, uncertain, out-of-scope และ sensor-fault states นโยบาย PUI89 ปัจจุบันห้าม human annotation, manual correction และ pseudo-labels ดังนั้น event labels ต้องสร้างจาก simulator states, geometry, sensor measurements, timestamp/metadata และ deterministic rules ที่ตรวจสอบได้เท่านั้น หากไม่มีหลักฐานรองรับให้ UNKNOWN ห้ามอนุมานเจตนา ความผิด หรืออัตลักษณ์จากรูปลักษณ์หรือ anomaly score

### 5. Dataset splits

group ตาม site, camera, recording session และ time block ห้ามเฟรมติดกันข้าม partition ใช้ unseen sites/cameras และ sealed test set เมื่อทำได้ รายงาน event prevalence, camera-hours, missing streams และ privacy filtering ใช้ external dataset เมื่อ license, taxonomy compatibility และ domain differences ผ่านการตรวจ

### 6. Baselines และโมเดล

เปรียบเทียบ rule-based event logic, single-modality detector/anomaly baseline, late-fusion และ evidence-aware fusion เพิ่ม uncertainty calibration/abstention เป็นปัจจัยทดลอง ใช้เฉพาะ modality ที่มีจริงและได้รับอนุมัติ ตรวจ model provenance, revision, license และ hardware ก่อนใช้ อย่าสมมติว่าการเพิ่ม modality ทำให้ผลดีขึ้นเสมอ

### 7. การทดลอง

- E1 ตรวจ taxonomy และความสอดคล้องของ GT ที่สร้างอัตโนมัติ
- E2 ประเมิน single-modality baselines
- E3 เปรียบเทียบ late-fusion กับ evidence-aware fusion บนข้อมูลเดียวกัน
- E4 จำลอง modality หาย, timestamp drift, camera outage และหลักฐานขัดแย้ง
- E5 วิเคราะห์ threshold, calibration และ abstention
- E6 ทดสอบ site/camera/time ที่ไม่เคยเห็นและ sensitivity ต่อ event prevalence
- E7 human reviewer study ทำได้เฉพาะเมื่อ ethics approval, informed consent และ protocol ล่วงหน้าผ่าน — ไม่ใช่การทำ human annotation
- E8 วัด edge resources/latency เมื่อมีอุปกรณ์เป้าหมาย

กำหนด primary endpoint ล่วงหน้า เช่น event-level recall ที่ false-alarm rate ที่กำหนด หรือ false alarms ต่อ camera-hour ภายใต้ minimum recall คงที่ ตัวชี้วัดรอง ได้แก่ precision, missed-event rate, detection delay, PR-AUC, calibration, abstention, evidence-trace completeness และ reviewer agreement

### 8. สถิติ

คำนึงถึง cluster ระดับ site/camera/session และ event prevalence รายงาน confidence intervals, false alarms ต่อ camera-hour, event-level confusion และ subgroup performance ห้ามใช้ frame-level accuracy เป็นผลหลักเพียงอย่างเดียว กำหนด event matching tolerance และการจัดการ overlapping events ล่วงหน้า พร้อมรายงาน failure/negative cases และ uncertainty

### 9. Shared AI Core และ governance

Observation เก็บ stream/event ที่ได้รับอนุญาตพร้อม provenance, timestamp, quality และ uncertainty; WorldState แสดงบริบทสถานที่ตามเวลาและความขัดแย้ง; ActionProposal เป็นเพียงคำแนะนำ เช่น ขอ human review ไม่มี enforcement หรือ autonomous intervention; FailureReport บันทึก stream หาย clock drift, model failure และ false alert; Evidence Passport เชื่อม claim กับ source segments และ reviewer status โมเดลที่อ้างว่า PUI89-owned ต้องมี lineage, license, data manifest, reproducible training, model card, test evidence และ approval

### 10. ภาษาไทย

จัดทำ event definitions, privacy notices, reviewer instructions และ incident explanations ไทย/อังกฤษ หากใช้ language/speech models ให้ประเมินคำศัพท์ท้องถิ่น code-switching, dialect, transcription/OCR errors และ false interpretation แยกจากผลภาษาอังกฤษ ห้ามอนุมานความสามารถภาษาไทยจาก benchmark ภาษาอังกฤษ

### 11. ความเสี่ยงและการควบคุม

ความเสี่ยง ได้แก่ privacy harm, false accusation, alarm fatigue, rare-event bias, camera/site leakage และสับสน synthetic กับ real ควบคุมด้วย data minimisation, lawful basis, human review, abstention, event-level metrics, group splits, independent privacy review และข้อห้ามด้าน identity/enforcement

### 12. Deliverables

literature map, approved scope/risk assessment, bilingual event taxonomy, data-rights register, privacy-reviewed manifest, grouped split hashes, baselines/fault-injection suite, statistical analysis, model card, Evidence Passports, manuscript และ reproducibility package ผ่าน G0–G9 ได้เมื่อมีหลักฐานจริงเท่านั้น การผ่าน software test บน synthetic data ไม่ใช่หลักฐาน model accuracy หรือ field effectiveness
