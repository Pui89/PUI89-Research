# 05 — AI Robot Car: End-to-End Research Plan

**Working study title:** Evidence-aware road-hazard perception and uncertainty-calibrated driver warnings under adverse conditions.  
**Status:** Proposed research; no autonomous-driving capability is claimed.

## 1. Research question and safety boundary

Can a vision/perception system provide timely, calibrated warnings for pre-defined road hazards and vulnerable road users across unseen routes, weather and lighting? The research scope is driver assistance and warnings only. It does not authorise autonomous steering, throttle or braking.

## 2. Literature and lecturer review

Review road-scene detection/segmentation, hazard prediction, temporal tracking, adverse-weather perception, calibration, uncertainty, warning design, false-alarm burden and edge inference. Compare public benchmarks, geographic coverage, camera placement, event definitions and evaluation protocols. Obtain review from computer vision, transport safety, human factors and privacy experts.

## 3. Data acquisition

Use verified public road datasets, institution partnerships or controlled collection with lawful permissions. Aim for varied countries/regions, road types, traffic density, day/night, rain, glare, road works and camera viewpoints. Record jurisdiction, route/session, vehicle/camera mounting, weather, speed if lawfully available, licence and anonymisation. Public-road images can contain personal data; review applicable privacy law and blur faces/plates where required. Do not publish sensitive locations or identifiable footage.

## 4. Annotation

Define a bounded hazard taxonomy: road users, obstacles, road-surface hazards and selected event types. Label bounding boxes/masks, track IDs, event intervals, hazard severity only when a defensible rubric exists, and warning-relevant time-to-event only with valid geometry/temporal ground truth. Use bilingual instructions and independent review.

## 5. Leakage-resistant split

Group by route, drive, vehicle, camera and recording session. Adjacent frames, overlapping clips and near-duplicates remain in one partition. Hold out routes/geographies/weather for external generalisation. Freeze test manifests and report actual geographic coverage; do not call the corpus global without evidence.

## 6. Baselines and models

Compare conventional object detector, detector plus fixed warning rules, context-only baseline and proposed context/uncertainty-aware warning method. Tracking is evaluated only on video with identity continuity ground truth. Metric depth or time-to-collision claims require calibrated sensor/geometry; monocular estimates must be labelled as estimates. Clear model origin, licence, revision and compute compatibility before use.

## 7. Experiments

- E1: data/annotation audit and benchmark reproduction.
- E2: detector and event baseline on held-out routes.
- E3: warning-rule and context-aware comparison.
- E4: rain/night/glare/occlusion/road-work subgroup evaluation.
- E5: calibration and abstention; false-alert versus missed-hazard trade-off.
- E6: temporal tracking and warning lead-time analysis with valid ground truth.
- E7: sensor/camera fault injection and distribution shift.
- E8: edge latency/resource evaluation on named hardware.
- E9: human warning usability study only with ethics approval and a safe simulator/controlled protocol.

Primary endpoint: hazard-event recall at a predeclared false-alert rate, or a fixed false-alert rate at a minimum recall. Secondary metrics: precision, PR-AUC, false alerts per driving hour, warning lead time, calibration, subgroup performance and edge latency.

## 8. Statistical plan

Use route/drive-level clusters, confidence intervals and event-level matching rules. Report class prevalence and uncertainty for rare hazards. Compare models with paired route-level evaluation where appropriate. Do not treat frames as independent samples. Include failure cases and nuisance-alert analysis.

## 9. Shared AI Core and PUI89 models

Observation stores camera/sensor evidence and provenance. WorldState records road users, hazards, route/time context and uncertainty. ActionProposal contains warning-only advice; execution is false. FailureReport captures missed hazards, false alerts, sensor faults and stale timestamps. Evidence Passport traces every claim to clips and annotations. Register PUI89-owned model artefacts only after rights, lineage, reproducibility, safety boundary and benchmark gates pass.

## 10. Thai edition

Provide Thai hazard taxonomy, traffic vocabulary, road-user annotation manual, driver-warning wording and lecturer materials. Evaluate Thai ASR/OCR/NLP separately if voice or text is used. For visual-only models, assess Thai label consistency and local road-condition coverage; translation is not model validation.

## 11. Risks and controls

Risks: privacy, rare-event underrepresentation, geographic bias, false reassurance, warning distraction and invalid metric geometry. Controls: data minimisation, rights gate, route-held-out test, calibrated uncertainty, human-driver responsibility, no vehicle actuation and safe usability protocol.

## 12. Deliverables

Literature map; scope/safety protocol; data-rights register; bilingual hazard manual; anonymised manifest; route-grouped splits; baselines; warning evaluation; statistical and edge reports; model card; Evidence Passports; manuscript. No autonomous vehicle or safety certification claim follows from this research.


---

## ฉบับภาษาไทย (Thai Edition)

**ชื่อการศึกษา:** การรับรู้ road hazards โดยคำนึงถึงหลักฐานและการแจ้งเตือนผู้ขับขี่ที่ปรับเทียบ uncertainty ภายใต้สภาพแวดล้อมที่ยาก  
**สถานะ:** Proposed research — ไม่ได้อ้างความสามารถ autonomous driving

### 1. คำถามวิจัยและขอบเขตความปลอดภัย

ระบบ vision/perception สามารถแจ้งเตือน road hazards ที่กำหนดไว้ล่วงหน้าและผู้ใช้ถนนกลุ่มเปราะบางได้ทันเวลาและมี calibration ที่เหมาะสม เมื่อเจอเส้นทาง อากาศ และแสงที่ไม่เคยเห็นหรือไม่ งานนี้จำกัดเฉพาะ driver assistance/warnings ไม่อนุญาต autonomous steering, throttle หรือ braking

### 2. วรรณกรรมและผู้เชี่ยวชาญ

ทบทวน road-scene detection/segmentation, hazard prediction, temporal tracking, adverse-weather perception, calibration, uncertainty, warning design, false-alarm burden และ edge inference เปรียบเทียบ public benchmarks, geographic coverage, camera placement, event definitions และ evaluation protocols ขอความเห็น computer vision, transport safety, human factors และ privacy

### 3. การได้มาซึ่งข้อมูล

ใช้ public road datasets ที่ตรวจสิทธิ์แล้ว ความร่วมมือกับสถาบัน หรือ controlled collection ที่ได้รับอนุญาต ครอบคลุมประเทศ/ภูมิภาค ประเภทถนน ความหนาแน่นจราจร กลางวัน/กลางคืน ฝน glare งานซ่อมถนน และ camera viewpoints ตามที่มีจริง บันทึก jurisdiction, route/session, vehicle/camera mounting, weather, speed เมื่อเก็บได้โดยชอบ, license และ anonymisation ภาพถนนอาจมีข้อมูลส่วนบุคคล ต้องตรวจ privacy law และ blur faces/plates เมื่อจำเป็น ห้ามเผยแพร่สถานที่อ่อนไหวหรือภาพระบุตัวบุคคล

### 4. Taxonomy และ Ground Truth

กำหนด hazard taxonomy ที่มีขอบเขต เช่น road users, obstacles, road-surface hazards และ event types ที่เลือกไว้ นโยบายปัจจุบันห้าม human annotation, manual correction และ pseudo-labels ให้สร้าง GT จาก simulator states, calibrated sensor/geometry, deterministic rules และ metadata ที่ตรวจสอบได้เท่านั้น กำหนด event intervals, geometry และ warning-relevant time-to-event เฉพาะเมื่อมี GT ที่เหมาะสม severity ต้องมี rubric ที่มีเหตุผลรองรับ

### 5. Leakage-resistant splits

group ตาม route, drive, vehicle, camera และ recording session เฟรมติดกัน คลิปซ้อน และ near-duplicates ต้องอยู่ partition เดียวกัน hold out เส้นทาง/ภูมิศาสตร์/อากาศสำหรับ external generalisation freeze test manifests และรายงาน coverage จริง ห้ามเรียก corpus ว่า global หากไม่มีหลักฐาน

### 6. Baselines และโมเดล

เปรียบเทียบ conventional detector, detector พร้อม fixed warning rules, context-only baseline และวิธีแจ้งเตือนที่คำนึงถึง context/uncertainty tracking ประเมินเฉพาะเมื่อมี video และ identity continuity GT ที่ได้รับอนุญาต การกล่าวอ้าง metric depth หรือ time-to-collision ต้องมี calibrated sensor/geometry; monocular estimates ต้องระบุว่าเป็นค่าประมาณ ตรวจ model origin, license, revision และ compute compatibility ก่อนใช้

### 7. การทดลอง

- E1 ตรวจ data/GT integrity และทำ benchmark reproduction
- E2 detector/event baseline บน routes ที่ hold out
- E3 เปรียบเทียบ warning rules กับ context-aware method
- E4 subgroup: rain, night, glare, occlusion และ road works
- E5 calibration/abstention และ trade-off ระหว่าง false alert กับ missed hazard
- E6 temporal tracking และ warning lead-time เมื่อมี GT ถูกต้อง
- E7 sensor/camera fault injection และ distribution shift
- E8 edge latency/resource บน hardware ที่ระบุชื่อ
- E9 human warning usability study เฉพาะเมื่อ ethics approval และ safe simulator/controlled protocol ผ่าน

กำหนด primary endpoint ล่วงหน้า เช่น hazard-event recall ที่ false-alert rate ที่กำหนด หรือ fixed false-alert rate ภายใต้ minimum recall ผลรอง: precision, PR-AUC, false alerts ต่อ driving hour, warning lead time, calibration, subgroup performance และ edge latency

### 8. แผนสถิติ

ใช้ route/drive-level clusters, confidence intervals และ event-level matching rules รายงาน class prevalence และ uncertainty สำหรับ rare hazards เปรียบเทียบแบบ paired route-level เมื่อเหมาะสม ห้ามถือว่า frames เป็น independent samples และต้องรายงาน failure cases กับ nuisance alerts

### 9. Shared AI Core และโมเดล PUI89

Observation เก็บ camera/sensor evidence และ provenance; WorldState เก็บ road users, hazards, route/time context และ uncertainty; ActionProposal ให้คำแนะนำเตือนเท่านั้น execution=false; FailureReport บันทึก missed hazards, false alerts, sensor faults และ stale timestamps; Evidence Passport เชื่อม claim กับ clips/records โมเดล PUI89-owned ต้องผ่าน rights, lineage, reproducibility, safety boundary และ benchmark gates ก่อนลงทะเบียน

### 10. ภาษาไทย

จัดทำ Thai hazard taxonomy, คำศัพท์จราจร, คู่มือ GT/การแจ้งเตือนผู้ขับขี่ และสื่อการเรียนการสอน หากใช้ ASR/OCR/NLP ต้องประเมินแยก สำหรับ visual-only models ให้ตรวจความสอดคล้องของ taxonomy ภาษาไทยและ coverage ของสภาพถนนท้องถิ่น การแปลไม่ใช่ model validation

### 11. ความเสี่ยงและการควบคุม

ความเสี่ยง: privacy, rare-event underrepresentation, geographic bias, false reassurance, warning distraction และ metric geometry ที่ไม่ถูกต้อง ควบคุมด้วย data minimisation, rights gate, route-held-out test, calibrated uncertainty, ความรับผิดชอบของผู้ขับขี่, no vehicle actuation และ usability protocol ที่ปลอดภัย

### 12. Deliverables

literature map, scope/safety protocol, data-rights register, bilingual hazard manual, anonymised manifest, route-grouped splits, baselines, warning evaluation, statistical/edge reports, model card, Evidence Passports, manuscript งานนี้ไม่รับรองรถ autonomous หรือ safety certification และต้อง map เอกสาร AI Robot Car นี้เข้ากับผลิตภัณฑ์ปัจจุบัน PUI89 AI Global SUV ตาม canonical registry
