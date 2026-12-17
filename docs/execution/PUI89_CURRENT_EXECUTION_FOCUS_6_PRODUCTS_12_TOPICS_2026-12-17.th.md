# PUI89 — จุดโฟกัสการดำเนินงานปัจจุบัน: 6 ผลิตภัณฑ์ × 12 หัวข้อ
**วันที่:** 17 ธันวาคม 2026  
**สถานะ:** DOCUMENTED / EXECUTION CONTROL — ไม่ใช่หลักฐานว่ามีการทดสอบ ดาวน์โหลดข้อมูล ฝึกโมเดล สร้างต้นแบบจริง หรือ Validate แล้ว

## 1. มติ
ตรึงขอบเขตที่ผลิตภัณฑ์ 6 รายการและหัวข้อวิจัยมาตรฐาน 12 หัวข้อ ไม่เพิ่มผลิตภัณฑ์ หัวข้อ โมเดล หรือแดชบอร์ดคู่ขนานในรอบนี้ ใช้ Canonical 12-Topic Research Registry, Research Alignment Matrix, Protocols, Master Gap Register และ Execution Board ที่มีอยู่เป็นเอกสารอ้างอิงหลัก เอกสารนี้ทำหน้าที่จัดลำดับงานเท่านั้น

**หลักการ: ทำขอบเขตเดิมให้มีหลักฐานก่อนขยายขอบเขต**

## 2. ขอบเขตมาตรฐาน

| ผลิตภัณฑ์ | หัวข้อ |
|---|---|
| Coconut Harvest AI | C01 — Automatic Coconut Appearance-Group Classification under Visual Variations; C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| PUI89 Sentinel | S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation; S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| AI HOME | H01 — Privacy-Preserving Identity-Free Occupancy Estimation; H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| AI NOMAD | N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data; N02 — Privacy-Preserving Context-Aware Travel Environment Perception |
| PUI89 AI Global SUV | V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions; V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| AI Step-Through Scooter | M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment; M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

Shared AI Core, PIRB, Data/Ground-Truth, Simulation และ Verification เป็นโครงสร้างพื้นฐานร่วม ไม่ใช่ผลิตภัณฑ์หรือหัวข้อเพิ่ม

## 3. คลื่นการดำเนินงาน

| คลื่น | หัวข้อ | วัตถุประสงค์ / เกณฑ์จบ |
|---|---|---|
| 0 — ควบคุมพอร์ตโฟลิโอ | ทั้ง 6 ผลิตภัณฑ์ / 12 หัวข้อ | ตรวจรหัส ชื่อ ข้อกำหนด Dependency สถานะ และหลักฐานให้ตรงกัน |
| 1 — Vertical Slice ชุดแรก | N01, H02, C01 | สร้างและทดสอบ pipeline เหตุการณ์สัมภาระ, หลักฐานภัยในบ้านที่คำนึงถึงเซนเซอร์ขัดข้อง และการจำแนกลักษณะปรากฏด้วยกฎ deterministic พร้อม GT/Manifest/Validator/Baseline |
| 2 — การรับรู้และมิติพื้นที่ | C02, S01, H01, N02 | ทดสอบ Geometry, Depth, Occupancy, Privacy และ Dynamic Scene ด้วย GT เฉพาะหัวข้อ |
| 3 — รถยนต์และการเคลื่อนที่ | S02, V01, V02, M01, M02 | ทดสอบพลวัตตามเวลา ถนน/น้ำ การรวมเซนเซอร์ไม่พร้อมกัน และเสถียรภาพรถสองล้อ |
| ต่อเนื่อง — วิศวกรรมผลิตภัณฑ์ | ทั้ง 6 ผลิตภัณฑ์ | ข้อกำหนดที่วัดได้ สถาปัตยกรรม Safety, Privacy, Cost และ Requirement-to-Test |

การแบ่งคลื่นเป็นการจัดตาราง ไม่ใช่การเปลี่ยนชื่อหรือความสำคัญของหัวข้อ

## 4. Pipeline มาตรฐานสำหรับทุกหัวข้อ

1. **ล็อกขอบเขต:** ใช้ ID ชื่อ คำถามวิจัย และข้อยกเว้นจาก Canonical Registry
2. **G1 Novelty:** เปรียบเทียบโจทย์ เป้าหมาย GT วิธีการ และการประเมินกับงานใกล้เคียง ปัจจุบัน G1 ยัง HOLD จนกว่าจะมีหลักฐานวรรณกรรมเพียงพอ
3. **G2 Rights/Data/Model:** ตรวจที่มา แหล่งกำเนิด/การควบคุม สิทธิ์เชิงพาณิชย์ สิทธิ์ฝึก/ปรับแต่ง AI ความเป็นส่วนตัว และต้นทุน
4. **G3 Automatic GT:** ใช้ Geometry, Simulator State, Physics, calibrated sensor measurement หรือ deterministic rules เท่านั้น ห้าม Human Annotation, Manual Correction และ Pseudo-labels; AI Prediction ไม่ใช่ GT; หลักฐานไม่พอให้ UNKNOWN
5. **G4 Evaluation Design:** ล็อก Grouped Splits, Baselines, Metrics, Ablation, Counterfactual, Robustness, เกณฑ์ยอมรับ และ Test Set
6. **G5 Implement & Execute:** บันทึกคำสั่ง Revision, Environment, Seed, Input/Output, Failures, Resource Use และ Hash การมี Source/Test ไม่ได้แปลว่ารันแล้ว
7. **G6 Independent Validation:** ใช้ Reference หรือการทำซ้ำอิสระ รายงานข้อจำกัด และแยก Synthetic GT จาก Physical GT
8. **Product Transfer:** ส่งต่อเฉพาะผลที่มีหลักฐาน พร้อมทบทวนความปลอดภัยและการเชื่อมระบบของผลิตภัณฑ์นั้น

## 5. งานที่ต้องทำก่อน

| ลำดับ | งาน | หลักฐานเมื่อจบ |
|---:|---|---|
| 1 | ตรวจความสอดคล้อง README, Canonical Registry, Alignment Matrix, Protocols, Migration Index, Completeness Matrix และ Publication Board | รายงาน consistency; ระบุ N01/N02 แบบ Wheel–Terrain เดิมว่า deprecated สำหรับ AI NOMAD |
| 2 | ตรวจ Requirements และ Architecture ของผลิตภัณฑ์ทั้ง 6 | ตารางสถานะ 6 ผลิตภัณฑ์พร้อมหลักฐาน ข้อยกเว้น และค่าที่ขาด |
| 3 | รัน Local/Offline Tests โดยไม่ใช้ GitHub Actions | คำสั่ง Environment Exit Code จำนวน Test และ Log |
| 4 | ทำ N01/H02/C01 Vertical Slice | Fixture, GT Validator, Manifest พร้อม Hash และ Baseline ที่รันจริง |
| 5 | ล็อก Evaluation Protocol ทั้ง 12 หัวข้อ | Grouped Split, Baseline, PIRB P1–P7, Ablation, Counterfactual และ OOD Plan |
| 6 | ตรวจสิทธิ์ Dataset/Model ราย Asset | PASS / CONDITIONAL-HOLD / REJECT; เฉพาะ PASS จึงขออนุมัติ Training |
| 7 | ฝึกเมื่อ Gate ข้อมูล โมเดล และ Compute ผ่านครบ | Run Config, Logs, Checkpoint Hash และ Load Test |
| 8 | ส่งผลวิจัยที่ผ่านการตรวจสอบเข้าสู่วิศวกรรม | Requirement-to-Test และ Product Review |

### คำสั่งทดสอบ Local ที่เสนอ
รันจาก root ของ repository ใน Python environment ฟรี หาก dependency หรือ environment ล้มเหลวให้หยุดและบันทึก ห้ามรายงานคำสั่งที่ยังไม่รันว่า PASS

```bash
python -m pytest -q tests/test_visual_scenes.py
python -m pytest -q tests/test_pirb_engine.py tests/test_pirb_scenarios.py
python -m pytest -q tools/ground_truth/tests/test_engine.py
python -m pytest -q tools/training/tests
```

เมื่อยืนยัน prerequisite แล้วจึงตรวจเครื่องมือ smoke:

```bash
python tools/training/run_canonical_task_contract_smoke.py
python tools/training/run_all_synthetic_smoke.py --help
```

Visual Scene Generator ปัจจุบันเป็นภาพ Schematic 96×72 ไม่ใช่ Photorealistic, calibrated sensor output, ROS Bag หรือ physical dynamics การทดสอบผ่านยืนยันได้เฉพาะซอฟต์แวร์ ไม่ใช่ความแม่นยำโมเดล ความถูกต้องเซนเซอร์ ความปลอดภัย หรือประสิทธิภาพจริง

## 6. ข้อกำหนดบังคับ
- คง 6 ผลิตภัณฑ์และ 12 หัวข้อเท่านั้น
- ฟรีเป็นหลัก: ไม่มี Paid API/Cloud GPU/Service/Purchase/Kaggle
- ไม่ใช้ GitHub Actions ที่ไม่ได้รับอนุมัติ
- ไม่แก้ main, Merge, Deploy หรือเผยแพร่คำกล่าวอ้างโดยไม่มีอนุมัติ
- ตรวจสิทธิ์ ที่มา แหล่งกำเนิด/การควบคุม และ Privacy ราย Asset; ไม่ชัดเจน = HOLD
- ไม่มี Human Annotation, Manual Label Correction หรือ Pseudo-labels
- แยก Synthetic GT จาก Physical Measured GT
- ห้ามกล่าวอ้าง Training, Checkpoint, Runtime Test, Prototype, Certification, Customer Acceptance หรือ Validation หากไม่มีหลักฐานโดยตรง

## 7. รูปแบบรายงาน
สำหรับทุกหัวข้อ/ผลิตภัณฑ์ ให้ระบุ **Status**, **Evidence** (path/commit/PR/command/run/artifact/hash), **Blocker** และ **Next Action** ที่มีเงื่อนไขจบตรวจสอบได้ ใช้สถานะ PROPOSED / DISCOVERED / SCREENED / APPROVED / IMPLEMENTED / TRAINED / TESTED / VALIDATED / HOLD / NOT YET VERIFIED

เอกสาร PR, Source Code หรือ Test ที่เพียงเขียนไว้ไม่ใช่หลักฐานการรัน Synthetic Pipeline ไม่ใช่ Physical Validation และยังไม่มีหัวข้อใดพร้อมตีพิมพ์จนกว่าจะผ่าน Novelty, Rights, Method, Experiments และ Independent Evidence

## 8. เกณฑ์จบรอบ
1. Requirements ของ 6 ผลิตภัณฑ์และ Canonical IDs ของ 12 หัวข้อตรงกันในเอกสารหลัก
2. ทุกหัวข้อมี Research Question, Automatic GT, Exclusions, Grouped Split, Baseline, Metrics และ Falsification Criteria
3. N01/H02/C01 ผ่านการรันจริงและมีหลักฐานซอฟต์แวร์ที่ทำซ้ำได้พร้อมข้อจำกัด
4. Dataset/Model ที่ใช้ผ่านการตรวจสอบสิทธิ์ ที่มา แหล่งกำเนิด/การควบคุม และ Privacy
5. ไม่มีการกล่าวอ้าง Training, Physical Validation หรือ Product Capability โดยไม่มีหลักฐานเฉพาะ

**การตัดสินใจถัดไป:** ทำงานแรกที่ไม่มี Blocker ในลำดับงาน ไม่สร้างเอกสารกลยุทธ์ซ้ำ และไม่ขยายพอร์ตโฟลิโอ
