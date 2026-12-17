# 03 — AI HOME: End-to-End Research Plan

**Working study title:** Evidence-grounded perception and human-aware navigation for a compact indoor mobile assistant.  
**Status:** Proposed research; physical robot capability and safety are not established by this plan.

## 1. Research question

How do perception reliability, uncertainty handling and environment-aware navigation affect task success and safe clearance in indoor spaces with people, furniture and changing layouts? Focus on a compact four-wheel indoor assistant; distinguish it from outdoor AI NOMAD. The current design target is approximately 8 kg payload with a 10 kg maximum target, not a validated specification.

## 2. Literature and lecturer review

Review indoor mobile robotics, SLAM/localisation, dynamic obstacle avoidance, human-aware navigation, assistive robotics, uncertainty-aware planning, safety metrics and sim-to-real evaluation. Compare sensors, robot footprint, speed, test environments and human participation. Obtain robotics, HRI and safety-engineering review before physical trials.

## 3. Data and scenarios

Create a scenario matrix for rooms, corridors, doorways, furniture, floor surfaces, reflective/glass surfaces, lighting, clutter, moving people and sensor dropouts. Use permissioned indoor datasets or controlled recordings with privacy notices/consent and de-identification. Synthetic simulation data must be labelled separately. Avoid collecting unnecessary identifiable human data.

## 4. Annotation and ground truth

Record traversable regions, static/dynamic obstacles, people as anonymous detections where needed, robot pose, map, route, minimum clearance, interventions and trial outcome. Establish ground truth using calibrated measurement or a documented reference system. Version scenario definitions and bilingual instructions.

## 5. Splits and leakage control

Group by physical site/layout, route, trial session and recording device. Keep the same room/map or near-identical simulation seeds out of both train and test when claiming unseen-layout generalisation. Use held-out layouts and, if feasible, a separately operated site. Do not split adjacent video frames randomly.

## 6. Methods and baselines

Compare a conventional geometric navigation baseline, standard perception-plus-planner, fixed-threshold obstacle policy and proposed uncertainty-aware perception/planning. Candidate ROS 2/Nav2, SLAM and simulation frameworks require provenance/licence/resource checks before adoption. Treat VLM/VLA outputs as advisory research signals, not trusted low-level control.

## 7. Experiments

- E1: mapping/localisation baseline and sensor calibration.
- E2: static obstacle navigation across held-out layouts.
- E3: dynamic people/obstacle scenarios under approved controlled conditions.
- E4: uncertainty, occlusion, reflective surface and sensor dropout ablations.
- E5: recovery and safe-stop/fallback tests.
- E6: simulation-to-physical comparison, reported as separate evidence strata.
- E7: resource benchmark on the intended CPU/GPU/NPU hardware.

Primary outcomes: task success rate and intervention rate on predeclared scenarios. Secondary outcomes: collision/contact and near-miss counts, minimum clearance, path length, time-to-goal, localisation error, recovery rate, latency, peak memory and energy if directly measured. Define what counts as contact, near miss and intervention before testing.

## 8. Statistical plan

Use repeated trials across independent layouts and scenario seeds. Account for clustering by layout and trial operator. Report confidence intervals and distributions, not just averages. For rare safety events, report exposure counts and uncertainty; absence of a collision in a small number of trials does not prove safety.

## 9. Shared AI Core integration

Observation represents sensor/map observations with calibration and freshness. WorldState carries pose, obstacles, free-space estimates and uncertainty. ActionProposal contains a candidate navigation intent with preconditions, risk and human approval; execution remains false in research adapters. FailureReport captures localisation loss, collision, near miss, sensor dropout and unsafe proposal. Evidence Passport links claims to scenario and trial records.

## 10. Thai edition and HRI

Provide Thai voice/text prompts only if the relevant interface is in scope; evaluate Thai ASR/NLU/TTS separately if used. Include Thai participant materials, consent, safety instructions and reviewer explanations. Do not claim language support without user testing.

## 11. Safety and risk

Physical tests require a documented risk assessment, low-speed controlled environment, emergency stop, safety observer, exclusion zones, secured payload and approved procedures. No unsupervised operation around vulnerable people. Simulation is not physical safety evidence.

## 12. Deliverables and gates

Literature map; scenario protocol; privacy/ethics review; bilingual annotation and participant material; site-grouped dataset; baseline and planner configs; safety/fault test reports; statistical analysis; model card; Core adapter conformance evidence; manuscript. Pass G0–G9 only with actual evidence, including independent layout testing and approved physical trials where claimed.


---

## ฉบับภาษาไทย (Thai Edition)

**ชื่อการศึกษา:** การรับรู้ที่มีหลักฐานรองรับและการนำทางที่คำนึงถึงมนุษย์ สำหรับหุ่นยนต์ผู้ช่วยเคลื่อนที่ภายในอาคารขนาดกะทัดรัด  
**สถานะ:** Proposed research — แผนนี้ยังไม่ยืนยันสมรรถนะหุ่นยนต์จริงหรือความปลอดภัยทางกายภาพ

### 1. คำถามวิจัย

ศึกษาว่าความน่าเชื่อถือของ perception, uncertainty handling และ environment-aware navigation ส่งผลต่อ task success และ safe clearance อย่างไร ในพื้นที่ภายในอาคารที่มีคน เฟอร์นิเจอร์ และ layout เปลี่ยนแปลง ขอบเขตคือผู้ช่วยภายในอาคารแบบสี่ล้อขนาดกะทัดรัด แยกจาก AI NOMAD ซึ่งเป็นอุปกรณ์เดินทาง/กระเป๋าอัจฉริยะ เป้าหมายการออกแบบเดิมประมาณ payload 8 kg และเป้าหมายสูงสุด 10 kg ยังไม่ใช่สเปกที่ผ่านการทดสอบ

### 2. วรรณกรรมและการทบทวน

ทบทวน indoor mobile robotics, SLAM/localisation, dynamic obstacle avoidance, human-aware navigation, assistive robotics, uncertainty-aware planning, safety metrics และ sim-to-real evaluation เปรียบเทียบ sensor, robot footprint, speed, environment และ human participation ขอความเห็นผู้เชี่ยวชาญ robotics, HRI และ safety engineering ก่อน physical trials

### 3. ข้อมูลและสถานการณ์ทดสอบ

สร้าง scenario matrix ครอบคลุมห้อง โถง ประตู เฟอร์นิเจอร์ พื้นผิวสะท้อน/กระจก แสง สิ่งกีดขวาง คนเคลื่อนที่ และ sensor dropout ใช้ indoor datasets ที่ได้รับอนุญาตหรือ controlled recordings ที่มี privacy notice/consent และ de-identification ข้อมูล simulation ต้องระบุว่าเป็น synthetic และแยกจาก real data หลีกเลี่ยงการเก็บข้อมูลระบุตัวบุคคลเกินจำเป็น

### 4. Ground Truth

ข้อมูลที่ต้องการ ได้แก่ traversable regions, static/dynamic obstacles, anonymous person detections เมื่อจำเป็น, robot pose, map, route, minimum clearance, interventions และ trial outcome สร้าง GT จาก calibrated measurements หรือ reference system ที่มีเอกสารกำกับ พร้อม version ของ scenario และคำแนะนำสองภาษา ภายใต้นโยบายปัจจุบันห้าม human annotation/pseudo-labels; ใช้ simulator state, geometry, calibrated sensors และ deterministic rules เท่านั้น

### 5. การแบ่งชุดข้อมูล

group ตาม physical site/layout, route, trial session และ recording device หากอ้าง unseen-layout generalisation ต้องแยกห้อง/map หรือ simulation seeds ที่ใกล้เคียงออกจาก train/test ใช้ held-out layouts และ site แยกเมื่อทำได้ ห้ามสุ่มแยกเฟรมวิดีโอที่ติดกัน

### 6. วิธีและ baseline

เปรียบเทียบ geometric navigation baseline, standard perception-plus-planner, fixed-threshold obstacle policy และ uncertainty-aware perception/planning ตรวจ provenance/license/resource ของ ROS 2/Nav2, SLAM และ simulation frameworks ก่อนเลือกใช้ VLM/VLA outputs เป็นเพียง research signals ไม่ใช่ low-level control ที่เชื่อถือได้

### 7. การทดลอง

- E1 baseline mapping/localisation และ sensor calibration
- E2 นำทางหลบสิ่งกีดขวางคงที่บน layout ที่กันไว้
- E3 สถานการณ์คน/สิ่งกีดขวางเคลื่อนที่ในสภาพควบคุมที่ได้รับอนุมัติ
- E4 ablation ด้าน uncertainty, occlusion, reflective surfaces และ sensor dropout
- E5 recovery, safe-stop และ fallback tests
- E6 เปรียบเทียบ simulation กับ physical tests โดยรายงานเป็น evidence strata แยกกัน
- E7 วัด resource บน CPU/GPU/NPU เป้าหมายจริง

ผลหลัก: task success rate และ intervention rate บน scenarios ที่กำหนดล่วงหน้า ผลรอง: collision/contact, near miss, minimum clearance, path length, time-to-goal, localisation error, recovery rate, latency, peak memory และ energy เมื่อวัดจริง ต้องกำหนดนิยาม contact, near miss และ intervention ก่อนทดลอง

### 8. สถิติ

ทำ repeated trials บน layout และ scenario seeds ที่เป็นอิสระ คำนึงถึง cluster ตาม layout และ operator รายงาน confidence intervals และ distribution ไม่ใช่ค่าเฉลี่ยอย่างเดียว สำหรับเหตุการณ์ความปลอดภัยที่พบยาก ให้รายงาน exposure และ uncertainty การไม่เกิด collision ในการทดลองจำนวนน้อยไม่ได้พิสูจน์ว่าปลอดภัย

### 9. Shared AI Core

Observation เก็บ sensor/map observations พร้อม calibration และ freshness; WorldState เก็บ pose, obstacles, free-space และ uncertainty; ActionProposal เสนอ navigation intent พร้อม preconditions/risk และต้องมี human approval โดย execution=false ใน research adapters; FailureReport บันทึก localisation loss, collision, near miss, sensor dropout และ unsafe proposal; Evidence Passport เชื่อม claim กับ scenario/trial records

### 10. ภาษาไทยและ HRI

ใช้ Thai voice/text prompts เมื่อ interface อยู่ในขอบเขตเท่านั้น หากใช้ ASR/NLU/TTS ต้องประเมินแยก จัดทำเอกสารผู้เข้าร่วม consent, safety instructions และคำอธิบายสำหรับ reviewer ภาษาไทย ห้ามอ้างว่ารองรับภาษาไทยหากยังไม่มี user testing

### 11. ความปลอดภัย

physical tests ต้องมี risk assessment, พื้นที่ควบคุมความเร็วต่ำ, emergency stop, safety observer, exclusion zones, payload ที่ยึดแน่น และขั้นตอนอนุมัติ ห้ามทำงานโดยไม่มีผู้ควบคุมใกล้กลุ่มเปราะบาง Simulation ไม่ใช่หลักฐานความปลอดภัยทางกายภาพ

### 12. Deliverables

literature map, scenario protocol, privacy/ethics review, bilingual materials, site-grouped dataset, baseline/planner configs, safety/fault test reports, statistical analysis, model card, Core adapter conformance, manuscript และหลักฐาน G0–G9 รวม independent layout testing และ physical trials ที่ได้รับอนุมัติเมื่อมีการกล่าวอ้าง
