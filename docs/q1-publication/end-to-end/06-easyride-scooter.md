# 06 — EasyRide AI Step-Through Scooter: End-to-End Research Plan

**Working study title:** Rider-view road-hazard perception and warning reliability for two-wheel mobility under real traffic variation.  
**Status:** Proposed research; no road validation or vehicle-control capability is claimed.

## 1. Research question and boundary

Which road hazards and traffic-context cues can be detected reliably from a two-wheel rider viewpoint, and how do camera mounting, vibration, weather and traffic conditions affect warning quality? The product direction is a practical step-through scooter. Research is advisory only: no autonomous throttle, steering or braking.

**Central comparison:** Does rider-view-specific training and evaluation outperform transfer from generic/car-view data on genuinely independent rider-view routes?

## 2. Literature and expert review

Review motorcycle/scooter rider-view datasets, road hazard detection, two-wheel camera vibration, helmet/handlebar mounting, road-surface defect detection, vulnerable road users, warning usability, adverse-weather vision and edge inference. Seek review from transport safety, motorcycle human factors, computer vision, privacy and vehicle engineering specialists.

## 3. Real-world data acquisition

Prioritise licensed rider-view datasets and permissioned controlled collection. Cover road types, traffic density, country/region, wet/dry surfaces, rain, night, glare, potholes, debris, lane markings, vehicles, pedestrians and camera positions (helmet/handlebar/vehicle-fixed). Record vehicle type, mount, field of view, vibration, speed where lawful, route/session, weather, licence, consent and privacy processing. Car dashcam data is useful as a comparison domain but is not a substitute for scooter rider-view validation.

## 4. Annotation and ground truth

Create a bilingual taxonomy for road users, obstacles, surface defects and warning-worthy events. Annotate event intervals, bounding boxes/masks, distance only when calibrated, and warning lead time only when valid temporal ground truth exists. Define uncertain/unknown classes. Use independent annotators and adjudication. Avoid severity labels without a validated rubric.

## 5. Split design

Group by rider, vehicle, camera mount, route, recording session and date. Hold out entire riders/routes/mount types for generalisation. Do not split frames from one ride across train and test. Keep test data sealed and record manifest hashes. Compare car-view and rider-view domains explicitly.

## 6. Baselines and methods

Compare generic detector, car-view pretrained detector where rights permit, rider-view fine-tuned detector and proposed context/uncertainty-aware warning method. Include camera-motion stabilisation only as a separately evaluated factor. Track objects only where continuous video and valid identity annotations exist. Verify exact model lineage, licence, non-Chinese provenance policy and edge compatibility.

## 7. Experiments

- E1: rider-view dataset audit and annotation agreement.
- E2: generic/car-view transfer baseline.
- E3: rider-view fine-tuning comparison.
- E4: mounting position, vibration, lighting and weather robustness.
- E5: warning threshold, calibration and abstention.
- E6: unseen rider/route external test.
- E7: controlled simulator/usability test for warnings, with ethics approval.
- E8: edge latency, memory and power benchmark on actual hardware.
- E9: sensor failure and degraded-camera tests.

Primary endpoint: event-level hazard recall at a predeclared nuisance-warning rate, or warning lead-time under a valid protocol. Secondary outcomes: precision, false alerts per riding hour, missed-event rate, calibration, per-hazard performance, edge latency and reviewer workload.

## 8. Statistical plan

Account for clustering by rider, ride, route and camera mount. Report confidence intervals, per-condition results and uncertainty for rare events. Compare car-view and rider-view results on matched event categories. Do not claim a benefit from fine-tuning if the test routes/riders overlap with training.

## 9. Shared AI Core

Observation stores rider-view sensor evidence, mount metadata, timestamp and uncertainty. WorldState represents road context and hazards with explicit unknowns. ActionProposal is warning-only and advisory; no actuation is permitted. FailureReport captures missed hazards, false warnings, camera vibration, occlusion and sensor faults. Evidence Passport links paper claims to the exact ride/event records. PUI89-owned weights require full data rights, provenance, training recipe, hash, licence and held-out rider-view evaluation.

## 10. Thai edition

Develop Thai road-hazard terms, bilingual annotation instructions, Thai warning messages, rider study materials and lecturer notes. Include Thai roads and locally relevant traffic conditions only where permissions and data quality permit. If speech or language is included, test Thai ASR/NLU separately, including dialect and code-switching. Report language results separately.

## 11. Safety and ethics

No data collection by an operator while actively riding and interacting with equipment. Use passive, securely mounted recording under an approved safety protocol, or controlled closed-course testing with trained personnel and protective equipment. Follow local road law, consent and privacy rules. Human-subject warning studies require ethics approval. Never test autonomous actuation on public roads.

## 12. Deliverables

Literature map; lecturer-approved protocol; data-rights and safety register; bilingual rider-view taxonomy; anonymised manifest; rider/route-held-out splits; baseline and ablation results; warning usability evidence; statistical/edge reports; model card; Evidence Passports; manuscript and reproducibility materials. No vehicle safety certification or autonomous-driving claim is implied.


---

## ฉบับภาษาไทย (Thai Edition)

**ชื่อการศึกษา:** การรับรู้ road hazards จากมุมมองผู้ขับขี่และความน่าเชื่อถือของคำเตือนสำหรับการเดินทางสองล้อ ภายใต้สภาพจราจรจริงที่หลากหลาย  
**สถานะ:** Proposed research — ยังไม่มีการยืนยัน road validation หรือความสามารถควบคุมรถ

### 1. คำถามวิจัยและขอบเขต

ศึกษาว่าอันตรายบนถนนและบริบทจราจรใดตรวจจับได้จากมุมมองผู้ขับขี่รถสองล้อ และตำแหน่งกล้อง การสั่นสะเทือน อากาศ และการจราจรส่งผลต่อคุณภาพการเตือนอย่างไร ทิศทางผลิตภัณฑ์คือ step-through scooter การวิจัยเป็น advisory เท่านั้น ไม่มี autonomous throttle, steering หรือ braking

**การเปรียบเทียบหลัก:** การฝึกและประเมินที่ออกแบบสำหรับ rider-view ให้ผลดีกว่าการถ่ายโอนจาก generic/car-view data บนเส้นทาง rider-view ที่เป็นอิสระจริงหรือไม่

### 2. วรรณกรรมและผู้เชี่ยวชาญ

ทบทวน motorcycle/scooter rider-view datasets, road hazard detection, two-wheel camera vibration, helmet/handlebar mounting, road-surface defects, vulnerable road users, warning usability, adverse-weather vision และ edge inference ขอความเห็น transport safety, motorcycle human factors, computer vision, privacy และ vehicle engineering

### 3. การได้มาซึ่งข้อมูลจริง

ให้ความสำคัญกับ rider-view datasets ที่มี license และ controlled collection ที่ได้รับอนุญาต ครอบคลุมชนิดถนน ความหนาแน่นจราจร ภูมิภาค พื้นเปียก/แห้ง ฝน กลางคืน glare potholes debris lane markings ยานพาหนะ คนเดินเท้า และตำแหน่งกล้อง helmet/handlebar/vehicle-fixed บันทึกชนิดรถ mount, field of view, vibration, speed เมื่อชอบด้วยกฎหมาย, route/session, weather, license, consent และ privacy processing ข้อมูล car dashcam ใช้เป็น comparison domain ได้ แต่แทนการ validate rider-view ไม่ได้

### 4. Taxonomy และ Ground Truth

กำหนด taxonomy สองภาษา สำหรับ road users, obstacles, surface defects และ warning-worthy events ภายใต้นโยบายปัจจุบันห้าม human annotation, manual correction และ pseudo-labels สร้าง GT จาก simulator geometry/states, calibrated measurements, sensor signals และ deterministic rules เท่านั้น กำหนด event intervals, bounding geometry, distance เมื่อ calibrated และ warning lead time เมื่อมี temporal GT ที่ถูกต้อง กรณีไม่แน่นอนให้ UNKNOWN หลีกเลี่ยง severity labels ที่ไม่มี rubric ผ่านการตรวจสอบ

### 5. การแบ่งชุดข้อมูล

group ตาม rider, vehicle, camera mount, route, recording session และ date hold out ทั้ง rider/routes/mount types เพื่อทดสอบ generalisation ห้ามแยกเฟรมจาก ride เดียวกันข้าม train/test เก็บ test data แบบ sealed พร้อม manifest hashes และเปรียบเทียบ car-view กับ rider-view domains อย่างชัดเจน

### 6. Baselines และวิธีการ

เปรียบเทียบ generic detector, car-view pretrained detector เมื่อ rights ผ่าน, rider-view fine-tuned detector และ context/uncertainty-aware warning method การทำ camera-motion stabilisation เป็นปัจจัยแยกที่ต้องประเมิน tracking ทำเฉพาะเมื่อมี continuous video และ valid reference ตรวจ model lineage, license, non-Chinese provenance policy และ edge compatibility ก่อนใช้

### 7. การทดลอง

- E1 ตรวจ rider-view dataset และ GT integrity
- E2 generic/car-view transfer baseline
- E3 เปรียบเทียบ rider-view adaptation/fine-tuning เมื่อมีสิทธิ์และ baseline
- E4 robustness ตาม mounting position, vibration, lighting และ weather
- E5 warning threshold, calibration และ abstention
- E6 external test บน rider/route ที่ไม่เคยเห็น
- E7 simulator/usability test ในสภาพควบคุมและมี ethics approval
- E8 วัด edge latency, memory และ power บน hardware จริง
- E9 sensor failure และ degraded-camera tests

กำหนด primary endpoint ล่วงหน้า เช่น event-level hazard recall ที่ nuisance-warning rate ที่กำหนด หรือ warning lead-time ภายใต้ protocol ที่มี GT ถูกต้อง ผลรอง: precision, false alerts ต่อ riding hour, missed-event rate, calibration, per-hazard performance, edge latency และ reviewer workload

### 8. แผนสถิติ

คำนึงถึง cluster ตาม rider, ride, route และ camera mount รายงาน confidence intervals, per-condition results และ uncertainty ของ rare events เปรียบเทียบ car-view/rider-view บน event categories ที่ matched กัน ห้ามกล่าวอ้างประโยชน์จาก fine-tuning หาก routes/riders ใน test ซ้ำกับ training

### 9. Shared AI Core

Observation เก็บ rider-view sensor evidence, mount metadata, timestamp และ uncertainty; WorldState แสดง road context/hazards และ unknowns; ActionProposal เป็น warning-only advisory ไม่มี actuation; FailureReport บันทึก missed hazards, false warnings, camera vibration, occlusion และ sensor faults; Evidence Passport เชื่อม claims กับ ride/event records โมเดล PUI89-owned ต้องมี data rights, provenance, training recipe, hash, license และ held-out rider-view evaluation

### 10. ภาษาไทย

จัดทำศัพท์ road hazards ภาษาไทย คู่มือสองภาษา ข้อความเตือนผู้ขับขี่ เอกสารผู้เข้าร่วม และ lecturer notes รวมสภาพถนนไทยและบริบทท้องถิ่นเฉพาะเมื่อสิทธิ์และคุณภาพข้อมูลรองรับ หากมี speech/language ให้ทดสอบ Thai ASR/NLU แยก รวม dialect และ code-switching และรายงานผลแยก

### 11. ความปลอดภัยและจริยธรรม

ห้ามผู้เก็บข้อมูลใช้อุปกรณ์โต้ตอบขณะกำลังขับขี่ ให้ใช้การบันทึกแบบ passive ที่ยึดติดแน่นตาม safety protocol ที่อนุมัติ หรือ closed-course testing ที่มีบุคลากรผ่านการฝึกและอุปกรณ์ป้องกัน ปฏิบัติตามกฎหมายจราจร consent และ privacy rules การศึกษาผู้เข้าร่วมต้องมี ethics approval ห้ามทดสอบ autonomous actuation บนถนนสาธารณะ

### 12. Deliverables

literature map, lecturer-reviewed protocol, data-rights/safety register, bilingual rider-view taxonomy, anonymised manifest, rider/route-held-out splits, baselines/ablations, warning usability evidence, statistical/edge reports, model card, Evidence Passports, manuscript และ reproducibility materials ไม่มีการรับรองความปลอดภัยยานยนต์หรือ autonomous driving จากงานนี้
