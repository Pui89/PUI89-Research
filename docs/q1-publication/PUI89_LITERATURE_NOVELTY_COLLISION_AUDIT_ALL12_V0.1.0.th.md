# PUI89 Literature & Novelty Collision Audit — ทั้ง 12 Topics

วันที่: 18 ธันวาคม 2026 | เวอร์ชัน: 0.1.0  
**สถานะ: สแกนวรรณกรรมเบื้องต้นแล้ว ยังไม่ใช่ Systematic Review และยังยืนยัน Novelty ไม่ได้**

## วัตถุประสงค์

เอกสารนี้เป็นการคัดกรองงานที่ใกล้เคียงจากการค้นหาเฉพาะหัวข้อ ไม่ใช่การอ่านฉบับเต็มทั้งหมด การพบ DOI หรือ Abstract ไม่ถือว่าได้ตรวจสอบวิธีวิจัยอย่างครบถ้วน ต้องตรวจ Version of Record และอ่านงานใกล้เคียงก่อนนำไปอ้างในต้นฉบับ

การรวมวิธีเดิมหลายวิธี เพิ่ม Uncertainty ใช้ Synthetic Data หรือเปลี่ยนไปใช้กับผลิตภัณฑ์ใหม่ ไม่ได้ทำให้งานใหม่โดยอัตโนมัติ ต้องพิสูจน์ความแตกต่างที่วัดผลได้และเปรียบเทียบกับงานเดิมที่ใกล้ที่สุด

บทความจากทุกประเทศสามารถใช้เป็นแหล่งอ้างอิงได้ แต่ไม่ได้อนุญาตให้ใช้ Dataset/Model/Hardware/Infrastructure จากแหล่งที่ PUI89 จำกัดไว้ การใช้ข้อมูลและซอฟต์แวร์ต้องตรวจสิทธิ์แยกเป็นรายไฟล์

## ตารางคัดกรองทั้ง 12 หัวข้อ

| Topic | งานเดิมที่ใกล้เคียง | ความเสี่ยง | แนวทางปรับ Novelty |
|---|---|---:|---|
| C01 | Coconut Maturity Classification: [2024](https://doi.org/10.1016/j.matpr.2023.09.071), [2024](https://doi.org/10.14569/IJACSA.2024.0151175) | สูง | จำแนก 4 กลุ่มรูปลักษณ์ภายนอกที่สังเกตได้เท่านั้น ไม่อ้าง Biological Maturity/Harvest Readiness; ทดสอบแสง มุม สิ่งบดบัง และ Abstention |
| C02 | Multi-view RGB-D 3D Fruit Localization: [2026](https://doi.org/10.1016/j.compag.2025.111221), [2026](https://doi.org/10.3390/robotics15020047) | สูง | ส่งผ่าน Uncertainty จาก Detection, Depth, Calibration ไปยัง 3D Pose และ Reachability พร้อม Geometric Reference อิสระ |
| S01 | Quadruped Traversability แบบ Real-world/Policy-dependent: [IEEE TRO](https://doi.org/10.1109/TRO.2025.3645885), [IEEE TASE](https://doi.org/10.1109/TASE.2026.3696520) | สูงมาก | Generic Terrain Perception ไม่ใช่ Novelty; วัด False-safe Risk เมื่อเซนเซอร์เสื่อมคุณภาพหรือเจอพื้นผิวใหม่ |
| S02 | การแยกแรงสั่นจากพื้นผิวออกจากความผิดปกติของหุ่นยนต์/ระบบ; งาน Fall Prediction เป็นขอบเขตเก่าที่ไม่ใช่ collision โดยตรง | HOLD / ต้องค้นเพิ่ม | แยก Terrain Excitation และ Robot Fault อย่างอิสระ เปรียบเทียบ Physics/Signal Baselines และวัด Attribution Error, False Alarm, UNKNOWN Coverage |
| H01 | Privacy-preserving ToF Occupancy: [2025](https://doi.org/10.4218/etrij.2025-0022), [2024](https://doi.org/10.1016/j.buildenv.2024.111382) | สูง | นิยาม Threat Model และวัด Identity/Linkability Leakage พร้อม Privacy–Utility Frontier |
| H02 | การตรวจจับภัยในบ้านหลายเซนเซอร์ภายใต้ Sensor Fault และหลักฐานขัดแย้ง; งาน Social Navigation เป็นขอบเขตเก่าที่ไม่ใช่ collision โดยตรง | HOLD / ต้องค้นเพิ่ม | กำหนด Hazard-specific Sensor Response และ Fault Model แยก Supported Hazard / Supported No-hazard / UNKNOWN และวัด False-safe/False-alarm |
| N01 | การสร้างเหตุการณ์จัดการสัมภาระจาก IMU/Contact Sensor, Temporal Event Classification และ Event-boundary Estimation; ต้องค้นงานใกล้เคียงโดยตรงเพิ่ม | HOLD / ต้องค้นเพิ่ม | ทดสอบ Payload, Orientation, Contact Surface และ Event Sequence พร้อม Boundary Uncertainty; แยก Impact Exposure จาก Damage Diagnosis |
| N02 | Thermal Observer/RC Model, Residual-based Fault Diagnosis, Fan/Airflow Degradation และ Energy-aware Cooling Control; ต้องค้นงานใกล้เคียงโดยตรงเพิ่ม | HOLD / ต้องค้นเพิ่ม | ทดสอบ Residual และ Fault Identifiability ภายใต้ Ambient/Workload เปรียบเทียบ Thermal-model และ Rule Baselines พร้อมวัด Thermal/Energy Trade-off |
| V01 | Multimodal Hazard Prediction/Video Crash Prediction: [2025](https://doi.org/10.1109/TIV.2024.3417353), [2024](https://doi.org/10.1016/j.trc.2024.104794) | สูงมาก | กำหนด World-state ที่วัดได้ ช่วงเวลาพยากรณ์ และ Sensor Evidence เปรียบเทียบกับ Event/Trajectory Baselines |
| V02 | Uncertainty/OOD/Conformal/Abstention: [2024 review](https://doi.org/10.3390/e26080634), [IEEE COINS 2025](https://ieeexplore.ieee.org/abstract/document/11125785) | สูงมาก | Abstention อย่างเดียวไม่ใหม่ ต้องทดสอบ Evidence Sufficiency ก่อนออกคำเตือนด้วย Counterfactual Challenge |
| M01 | Road Flood Depth Estimation: [2026](https://doi.org/10.1016/j.rsase.2025.101827), [2024](https://doi.org/10.1117/12.3028126), [2024](https://doi.org/10.1007/s43762-024-00123-3) | สูงมาก | จำกัดเป็น Rider-view + Local Road Reference + Metric Depth Uncertainty ไม่ใช่แค่ Water-level Classification |
| M02 | Grey-box Motorcycle NMPC/Digital Twin: [2024](https://doi.org/10.1016/j.conengprac.2023.105837), [2024](https://doi.org/10.1016/j.trc.2024.104569), [2024](https://doi.org/10.1299/mej.24-00297) | สูงมาก | Hybrid Model ไม่ใช่ความใหม่ ต้องกำหนด Action-conditioned Prediction, Physics Residual และ OOD Validation |

ระดับความเสี่ยงสะท้อนความซ้ำซ้อนที่พบในรอบค้นหา ไม่ได้แปลว่าหัวข้อไม่มีโอกาสตีพิมพ์

## งานใกล้เคียงรายหัวข้อและช่องว่างที่ต้องพิสูจน์

### C01
งานเดิม: [Mandava et al. 2024](https://doi.org/10.1016/j.matpr.2023.09.071), [IJACSA 2024](https://doi.org/10.14569/IJACSA.2024.0151175), [Sattar 2024](https://doi.org/10.3390/IOCAG2023-16880)  
แนวทาง: 4 กลุ่มลักษณะภายนอกที่นิยามซ้ำได้ สร้าง Synthetic Scene และ Deterministic GT ทดสอบแสง/มุม/สิ่งบดบังและ Abstention ห้ามสรุปเป็น Biological Maturity หรือ Harvest Readiness หากไม่มีข้อมูลชีวภาพอิสระ

### C02
งานเดิม: [Hu et al. 2026](https://doi.org/10.1016/j.compag.2025.111221), [Hossain et al. 2026](https://doi.org/10.3390/robotics15020047)  
แนวทาง: วัดการส่งผ่าน Uncertainty จาก Detection/Depth/Camera Extrinsics ไปยัง 3D Pose และ Reachability ตรวจสอบกับ Geometric Reference อิสระ

### S01
งานเดิม: [IEEE TRO](https://doi.org/10.1109/TRO.2025.3645885), [IEEE TASE](https://doi.org/10.1109/TASE.2026.3696520), [Xie et al.](https://doi.org/10.1109/LRA.2024.3486211), [Vecchio et al.](https://doi.org/10.1007/s10514-024-10158-4)  
แนวทาง: Generic Traversability มีงานเดิมแล้ว อาจเหลือช่องว่างเฉพาะ False-safe Risk ภายใต้ Sensor Degradation/Unseen Terrain ที่สอบเทียบและตรวจสอบอิสระได้

### S02
งานเดิม: [Sun et al.](https://doi.org/10.1016/j.isatra.2024.05.039), [Field fall prediction 2025](https://doi.org/10.6041/j.issn.1000-1298.2025.02.017), [RL fall recovery](https://pubmed.ncbi.nlm.nih.gov/38667204/)  
แนวทาง: กำหนด Time-to-Balance-Loss ภายใต้แรงรบกวนที่ระบุ แยกจาก Recovery Controller และรายงาน Lead-time/False-alarm

### H01
งานเดิม: [Jeong & Park](https://doi.org/10.4218/etrij.2025-0022), [Occupancy modelling](https://doi.org/10.1016/j.buildenv.2024.111382), [Privacy-preserving building framework](https://doi.org/10.1016/j.enbuild.2026.117817)  
แนวทาง: กำหนด Threat Model สำหรับพื้นที่ส่วนกลาง วัด Identity/Linkability Leakage จริง และวัด Privacy–Utility Frontier

### H02
งานเดิม: [Uncertainty-aware social navigation 2026](https://doi.org/10.1016/j.neucom.2026.132702), [Human-aware navigation 2025](https://doi.org/10.1109/TCSS.2025.3627386), [Safe/social multi-agent navigation 2022](https://doi.org/10.1016/j.robot.2021.103979)  
แนวทาง: Safe-hold Gate ที่บล็อกการเคลื่อนที่เมื่อหลักฐานไม่เพียงพอ วัด False-safe-go, Hold Coverage และ Latency

### N01
งานเดิม: [Nourizadeh et al.](https://doi.org/10.1002/rob.22141), [Korayem et al.](https://doi.org/10.1016/j.isatra.2024.02.008), [Sakayori & Ishigami](https://doi.org/10.3389/frobt.2024.1320261)  
แนวทาง: ทดสอบ Transfer เมื่อเปลี่ยนน้ำหนักบรรทุก สภาพล้อ และพื้นผิว พร้อม Independent Reference และ Calibrated Uncertainty

### N02
งานเดิม: [Slip-dependent traversability](https://doi.org/10.3389/frobt.2024.1320261), [Robot-dependent traversability](https://doi.org/10.1109/ICRA57147.2024.10609988), [Quadruped trafficability anticipation](https://doi.org/10.1002/rob.22292)  
แนวทาง: นิยามเหตุการณ์ Mobility Failure ที่ตรวจสอบได้จริงในระดับช่วงเส้นทาง และพิสูจน์ว่ามีประโยชน์เพิ่มจาก N01 และ Geometry

### V01
งานเดิม: [Multimodal hazard prediction](https://doi.org/10.1109/TIV.2024.3417353), [Video crash prediction](https://doi.org/10.1016/j.trc.2024.104794), [Driving risk assessment](https://doi.org/10.1016/j.tre.2024.103678)  
แนวทาง: กำหนด Temporal World-state ที่วัดจาก Sensor/Physics/Deterministic Rule ไม่ใช้คำบรรยายจากมนุษย์เป็น Ground Truth

### V02
งานเดิม: [UQ/OOD review](https://doi.org/10.3390/e26080634), [Conformal abstention](https://ieeexplore.ieee.org/abstract/document/11125785), [Calibrated safety prediction](https://proceedings.mlr.press/v242/mao24c.html), [Latent safety filters](https://proceedings.mlr.press/v305/seo25a.html)  
แนวทาง: สร้าง Protocol ตรวจความเพียงพอของหลักฐานก่อนออกคำเตือน ท้าทายด้วย Sensor Disagreement, Missing/Stale Evidence และ Cue ที่ดูสมเหตุผลแต่ไม่มีหลักฐาน

### M01
งานเดิม: [Roadway flood depth 2026](https://doi.org/10.1016/j.rsase.2025.101827), [Ampofo et al.](https://doi.org/10.1117/12.3028126), [Akinboyewa et al.](https://doi.org/10.1007/s43762-024-00123-3)  
แนวทาง: Rider-view และ Local Road Reference พร้อม Metric Depth Uncertainty ห้ามอนุมานว่าขับผ่านได้ปลอดภัยจากภาพเพียงอย่างเดียว

### M02
งานเดิม: [Grey-box GP motorcycle NMPC](https://doi.org/10.1016/j.conengprac.2023.105837), [Motorcycle digital twin](https://doi.org/10.1016/j.trc.2024.104569), [Motorcycle NMPC simulation](https://doi.org/10.1299/mej.24-00297), [2025 steering-input study](https://doi.org/10.1299/mej.25-00135)  
แนวทาง: กำหนด Action-conditioned Prediction ให้ชัด มี Physics Residual, Multi-horizon Error และ OOD Envelope เปรียบเทียบ Physics-only กับ Learned-only

## การป้องกันหัวข้อทับซ้อนกัน

- C01 = รูปลักษณ์ภายนอก; C02 = ตำแหน่ง 3D/Reachability
- S01 = Terrain/Gait Traversability; S02 = Balance-loss/Recovery
- N01 = Slip/Traction ต่อเนื่อง; N02 = Mobility Failure ระดับเส้นทาง
- V01 = พยากรณ์ Hazard/World-state; V02 = ตรวจหลักฐานก่อนออกคำเตือน
- M01 = ความลึกน้ำเทียบกับระดับถนน; V01 = Hazard บนถนนทั่วไป
- H01 = Privacy/Identity Leakage; H02 = Safe-hold ระหว่าง Navigation

## งานที่ต้องทำให้ครบก่อนเรียกว่า Systematic Review

1. ค้นฐานข้อมูลที่เข้าถึงได้จริง เช่น Scopus/Web of Science หากมีสิทธิ์ หรือ OpenAlex, Crossref, PubMed, IEEE Xplore, ACM DL และสำนักพิมพ์
2. เก็บ Search String, ฐานข้อมูล, วันที่ค้น และจำนวนผลลัพธ์
3. กำหนด Inclusion/Exclusion Criteria และบันทึกเหตุผลการคัดออก
4. อ่าน Full-text ของงานใกล้เคียง ไม่สรุปจาก Abstract อย่างเดียว
5. เก็บ DOI, Venue, วิธีวิจัย, Dataset, Ground Truth, Baseline, Metrics, Validation Domain, Limitations และ Rights
6. ตรวจ References และ Citing Papers
7. เปรียบเทียบ Claim-by-Claim อย่างน้อย 5–10 งานต่อ Topic
8. ใช้ PRISMA 2020 เฉพาะเมื่อรูปแบบการทบทวนเข้าเกณฑ์และมี Flow Counts/Screening Records จริง

## ลำดับดำเนินการต่อ

1. ขยายการค้นและอ่านฉบับเต็ม H01, H02, V02
2. ปรับ C01 เป็น Observable Appearance ไม่ใช่ Biological Maturity
3. แยก S01/S02 และ N01/N02 ด้วยเป้าหมายและ Reference ที่ไม่ซ้ำกัน
4. คง V01/M01/M02 เป็น HOLD ด้าน Novelty จนตรวจงานใกล้เคียงเพิ่ม
5. เลือกบทความแรกหลังตรวจสิทธิ์ข้อมูล Ground Truth และความเป็นไปได้ในการทดลอง

## สถานะจริง

| รายการ | สถานะ |
|---|---|
| Initial Targeted Scan | IMPLEMENTED |
| Collision Register ครบ 12 Topics | IMPLEMENTED |
| DOI/Publisher Links | DOCUMENTED — ตรวจ Version of Record ก่อนอ้าง |
| อ่าน Full-text งานใกล้เคียงทั้งหมด | NOT YET DONE |
| Systematic Search / PRISMA Flow | NOT YET DONE |
| ยืนยัน Novelty | ยังไม่ได้ยืนยัน |
| Dataset Rights/Provenance | ไม่ได้ยืนยันในเอกสารนี้ |
| Training/Experiments | ยังไม่ได้ทำ |
| Quartile/Scope/Fees | ยังไม่ได้ตรวจ |
| Q1 Acceptance | ไม่รับประกัน |

ไม่มีการอ้างผลทดลอง จำนวนตัวอย่าง ประสิทธิภาพ หรือการตรวจสอบทางวิทยาศาสตร์จากเอกสารนี้


## การแก้ไขให้ตรงกับทะเบียนหัวข้อวิจัยฉบับหลัก — 18 ธันวาคม 2026

**แหล่งอ้างอิงชื่อหัวข้อที่มีอำนาจสูงสุด:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` บน branch `feat/master-gap-execution-control-20261216` ให้ยึดทะเบียนนี้เป็นหลักสำหรับรหัสหัวข้อ ผลิตภัณฑ์ และชื่อหัวข้อ หัวข้อหรือชื่อเก่าในเอกสารนี้เป็นเพียงคำอธิบาย/คำค้น ไม่สามารถใช้แทนทะเบียนหลักได้

โดยเฉพาะเนื้อหา N01/N02 เดิมที่กล่าวถึง Wheel–Terrain **ถูกยกเลิกสำหรับรหัสหัวข้อ AI NOMAD ปัจจุบัน** ห้ามนำไปใช้เป็นนิยาม N01/N02 ชุดข้อมูล Ground Truth การทดลอง หรือข้อกล่าวอ้างในบทความ นิยามปัจจุบันคือ N01 การสร้างเหตุการณ์การจัดการสัมภาระจากข้อมูลเซนเซอร์หลายชนิด และ N02 การรับรู้สภาพแวดล้อมการเดินทางโดยคุ้มครองความเป็นส่วนตัว ส่วนงาน Wheel–Terrain อาจเป็นเพียงวรรณกรรมพื้นหลัง หากอนาคตมีการอนุมัติหัวข้อใหม่แยกต่างหาก

ให้ใช้ชื่อมาตรฐานต่อไปนี้ในเอกสารใหม่ ชื่อเก่าในส่วนอื่นของเอกสารนี้เป็นเพียงคำย่อสำหรับการค้นวรรณกรรมเท่านั้น

| ID | ชื่อหัวข้อมาตรฐาน |
|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | Privacy-Preserving Context-Aware Travel Environment Perception |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

การแก้ไขนี้เป็นการปรับ taxonomy ให้ตรงกันเท่านั้น ไม่ได้ยืนยัน Novelty การอนุมัติสิทธิ์ข้อมูล การทดลองที่เสร็จสิ้น การตรวจสอบความถูกต้อง หรือการตอบรับจากวารสาร Q1


## การแก้ไขขอบเขตให้ตรงกับ Canonical Registry ฉบับ 19 ธันวาคม 2026 — 20 ธันวาคม 2026

**ข้อกำหนด:** ใช้ `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md` เป็นแหล่งอ้างอิงหลักเพียงแห่งเดียว ข้อความรายละเอียดเดิมในเอกสารฉบับนี้ที่กล่าวถึง S02 แบบ Fall Prediction, H02 แบบ Social Navigation และ N01/N02 แบบ Wheel–Terrain เป็นขอบเขตเก่าที่ถูกยกเลิก ไม่ใช่คำจำกัดความหรือหลักฐาน Novelty ของหัวข้อปัจจุบัน

- **S02:** Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies — ค้นงานด้านการแยกแรงกระตุ้นจากพื้นผิว/Contact Dynamics ออกจากความผิดปกติของหุ่นยนต์และระบบ
- **H02:** Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment — ค้นงานด้าน Home Hazard Sensing, Sensor Fault Diagnosis, Contradictory Evidence และ UNKNOWN
- **N01:** Luggage Handling-Event Reconstruction from Multimodal Sensor Data — ค้นงานด้าน IMU/Contact Sensing, Handling-event Recognition และ Event-boundary Reconstruction
- **N02:** Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage — ค้นงานด้าน Thermal Observer/RC Model, Cooling-fault Diagnosis, Fan/Airflow Degradation และ Energy-aware Thermal Control

การแก้ไขนี้เป็นการจัดแนว taxonomy และแผนค้นวรรณกรรมเท่านั้น ไม่ใช่ Systematic Review, Claim-level Patent Clearance หรือ Novelty PASS ทุกหัวข้อยังคง HOLD จนกว่าจะมีหลักฐานเพียงพอ
