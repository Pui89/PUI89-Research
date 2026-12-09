# เมทริกซ์ความสามารถ AI และการประเมินโมเดลสำหรับผลิตภัณฑ์ PUI89 ทั้ง 6 รายการ

**รหัสเอกสาร:** PUI89-AI-MATRIX-001  
**เวอร์ชัน:** 0.1  
**วันที่:** 3 ธันวาคม 2026  
**สถานะ:** กรอบวางแผนวิศวกรรม/วิจัยที่เสนอ — รอเจ้าของโครงการทบทวน  
**ขอบเขตพอร์ต:** ผลิตภัณฑ์ที่ดำเนินการอยู่มี 6 รายการเท่านั้น Shared AI Core เป็นโครงสร้างพื้นฐานร่วม ไม่ใช่ผลิตภัณฑ์ลำดับที่ 7

> **ข้อกำหนดด้านความถูกต้องและการอนุมัติ:** เมทริกซ์นี้ระบุความสามารถที่ควรศึกษาและวิธีทดสอบ ไม่ได้ยืนยันว่ามีการเลือกโมเดล ตรวจสอบสิทธิ์ ตรวจสอบประเทศต้นกำเนิด ติดตั้ง benchmark หรือ validate แล้ว โมเดล ชุดข้อมูล เครื่องมือ เซนเซอร์ และฮาร์ดแวร์ทุกชนิดยังมีสถานะ **Candidate — unverified (ตัวเลือกที่ยังไม่ตรวจสอบ)** จนกว่าจะตรวจสอบเวอร์ชัน สิทธิ์เชิงพาณิชย์ ประเทศต้นกำเนิด และหลักฐานทางเทคนิคครบถ้วน เอกสารนี้ไม่อนุมัติการดาวน์โหลด ซื้อ ใช้บริการภายนอก หรือนำระบบไปใช้งานจริง

## 1. วิธีใช้เมทริกซ์

- รหัส Requirement เชื่อมโยงกับ PRS ของแต่ละผลิตภัณฑ์ โดย PRS เป็นเอกสารควบคุมข้อกำหนดผลิตภัณฑ์
- งานในตารางเป็นชุดงานวิจัยและประเมินผล ไม่ใช่คำรับรองว่าทุกความสามารถจะอยู่ในรุ่นผลิตภัณฑ์แรก
- เริ่มจาก baseline ที่เรียบง่ายและวัดผลได้ ก่อนเพิ่มโมเดลขนาดใหญ่หรือระบบหลายโมดัล
- ทดสอบบนฮาร์ดแวร์เป้าหมายจริง ห้ามอนุมานสมรรถนะ Edge จากจำนวนพารามิเตอร์หรือผลบน Desktop
- แยกผลตามคลาส ระยะ/ช่วงการมองเห็น แสง สภาพอากาศ พื้นผิว ความหนาแน่นของฉาก และสถานะเซนเซอร์
- แยกหลักฐานภาพนิ่ง วิดีโอ ข้อมูลสังเคราะห์ Simulation, Bench และ Field ออกจากกัน
- เลือกโมเดลหลังผ่านการตรวจสอบสิทธิ์/ต้นกำเนิดและการเปรียบเทียบที่ทำซ้ำได้เท่านั้น

## 2. กลุ่มงาน AI และแนวทางกลุ่มโมเดลร่วม

| กลุ่มงาน | แนวทางที่อาจศึกษา (ยังไม่ใช่การอนุมัติ) | การประเมินขั้นต่ำ | ความล้มเหลว / การตอบสนอง |
|---|---|---|---|
| จำแนกภาพ | CNN, Compact Vision Transformer, Visual Encoder + Linear/Boosted Head | Precision/Recall/F1 รายคลาส, Macro-F1, Confusion Matrix, Calibration, Latency | ภาพนอกขอบเขตหรือกำกวม → งดตอบและให้มนุษย์ตรวจ |
| ตรวจจับวัตถุ | One-stage, Two-stage, Transformer Detector | AP@[.5:.95], AP50, Recall รายคลาส, วัตถุเล็ก/ถูกบัง, Latency | ตรวจไม่พบหรือความเชื่อมั่นต่ำ → แจ้งเตือนแบบระมัดระวัง/ให้มนุษย์ตรวจ ห้ามสรุปว่าไม่มีวัตถุ |
| Segmentation / Free-space | Semantic/Instance Segmentation, Depth/Geometry Baseline | mIoU, IoU รายคลาส, Boundary Quality, Depth Error เมื่อมี Ground Truth | Depth ใช้ไม่ได้หรือทัศนวิสัยต่ำ → ระบุ Unknown |
| Tracking / Temporal | Detection + Association, Kalman/Geometry Baseline, Learned Tracker | HOTA/IDF1/MOTA ตามความเหมาะสม, ID Switches, Fragmentation, Event Lead Time | Track หายหรือเวลาไม่ตรงกัน → ยกเลิก Track เก่าและแจ้ง Degraded |
| Depth / 3D / Spatial | Stereo/Depth Sensor, Calibrated Geometry, Point Cloud; Monocular Depth ใช้เป็นสัญญาณประกอบจนกว่าจะพิสูจน์เชิงเมตริก | Abs-rel/RMSE, Completeness, Error ตามระยะ, Calibration | ไม่มีค่ามาตรฐานจริงหรือเซนเซอร์ผิดปกติ → ห้ามรายงานระยะ/ความลึกเชิงเมตริก |
| Multimodal Fusion | เริ่มจาก Late Fusion, Confidence-aware Fusion, Cross-modal Model เมื่อมีเหตุผลรองรับ | Sensor Ablation, Disagreement, Calibration, Fault Injection, Latency | เซนเซอร์ขัดแย้ง/ขาดหาย → ลดระดับไปใช้โมดัลที่ตรวจสอบแล้วหรือ Abstain |
| Vision-Language | Grounded VLM สำหรับคำอธิบาย/QA แบบโครงสร้าง | Grounding Accuracy, Factuality, Hallucination, Abstention, Latency | ข้อความไม่มีหลักฐานรองรับ → ไม่แสดง และห้ามแทนที่กฎความปลอดภัย |
| Anomaly / Condition | Rules + Signal Thresholds, Statistical/One-class Baseline, Temporal Model เมื่อมีข้อมูลเพียงพอ | Event Precision/Recall, False Alarms/Hour, Detection Delay | สภาวะที่ไม่เคยพบ → รายงาน Anomaly/Unknown ไม่วินิจฉัย |
| Prediction / World Model | Kinematic Baseline, Probabilistic Temporal Model, Action-conditioned Model ใน Simulation แบบ Offline | ADE/FDE หรือตัวชี้วัดเฉพาะงาน, Calibration, Horizon-wise Performance | ความไม่แน่นอนสูง/ข้อมูลต่างโดเมน → ลดช่วงคาดการณ์หรือ Abstain ห้ามสั่งการ |
| Uncertainty / OOD / Abstention | Temperature Scaling, Ensembles, Conformal เมื่อสมมติฐานเหมาะสม, OOD Score + Policy Gate | ECE/Brier/NLL, Risk-Coverage, OOD AUROC/AUPR, Selective Risk | Confidence ไม่ใช่หลักฐานความปลอดภัย ต้องทดสอบเกณฑ์แยกต่างหาก |

**กฎการเลือกโมเดล:** กลุ่มสถาปัตยกรรมข้างต้นเป็นเพียงตัวเลือกวิจัย ต้องบันทึกชื่อ/เวอร์ชัน/Commit ที่แน่นอน ผู้ดูแล License ของโค้ดและ Weight สิทธิ์เชิงพาณิชย์ ที่มาข้อมูลฝึกเท่าที่ตรวจสอบได้ ประเทศต้นกำเนิด/การควบคุม Dependencies ความปลอดภัย ความเข้ากันได้กับฮาร์ดแวร์ และ Benchmark ที่ทำซ้ำได้ ก่อนอนุมัติ License ของโค้ดไม่ได้หมายความว่าครอบคลุม Weight หรือ Training Data โดยอัตโนมัติ

## 3. เมทริกซ์ความสามารถผลิตภัณฑ์ทั้ง 6

### P01 — Coconut Harvest AI

| ความสามารถ / PRS | ข้อมูลนำเข้าและความครอบคลุม | แนวทางที่อาจศึกษา | การประเมิน / หลักฐาน |
|---|---|---|---|
| จำแนกความแก่ 4 ระยะ (COC-REQ-001) | ภาพผล/ทะลายความละเอียดสูง: Young Green, Mature Green, Yellow, Brown; หลายพันธุ์ มุมมอง การบัง แดด/ร่ม และเปียก/แห้ง | Fine-grained Classifier; Detector + Per-fruit Classifier; Visual Embedding + Supervised Head | Precision/Recall/F1 รายคลาส, Macro-F1, Confusion Matrix, Calibration, ความเห็นผู้เชี่ยวชาญสอดคล้องกัน และคุณภาพ Abstention |
| ตรวจจับผล/ทะลายและนับผลที่มองเห็น (COC-REQ-002/003) | ผลรายลูกและทะลาย ผลซ้อนกัน หลายขนาด/ระยะ และบริบททั้งทะลาย | Object Detector; Instance Segmentation เมื่อจำเป็นต้องแยกขอบเขตผล | AP@[.5:.95], Recall รายคลาส, Count MAE, Bias, วิเคราะห์นับซ้ำ/นับตก |
| บริบทต้นสูงและเรือนยอด | ภาพสวนจริง รวมต้นสูงและผลตำแหน่งสูง บันทึกความสูงต้น/เรือนยอดแยกจากระยะกล้องถึงผล | Detection + Geometry; Depth/Range Sensor ที่ Calibrate; VLM เฉพาะคำอธิบายที่มีหลักฐาน | แยกผลตามความสูงต้น/เรือนยอดที่วัดจริงและระยะกล้องถึงเป้าหมาย รายงาน Recall และ Uncertainty ตามระยะ เป้าหมายข้อมูลความสูงต้น/เรือนยอด 0–30 ม.; ชุดเริ่มต้น 0–20 ม. ยอมรับได้ ห้ามใช้ขนาดพิกเซลแทนความสูงจริง |
| สนับสนุนการตัดสินใจเก็บเกี่ยว (COC-REQ-004) | หลักฐานความแก่ จำนวนผล ความไม่แน่นอน และบริบทสวน พร้อมผลเก็บเกี่ยวที่มนุษย์ยืนยัน | Rule-based Policy บนผลโมเดลที่ตรวจสอบแล้ว; Grounded VLM แบบจำกัดรูปแบบเป็นส่วนเสริม | ความสอดคล้องกับผู้ประเมินที่มีคุณสมบัติ, Decision Confusion Matrix, Abstention, Calibration; มนุษย์ยังเป็นผู้ตัดสินใจ |
| คุณภาพภาพและความสมบูรณ์ข้อมูล | ภาพ/วิดีโอต้นฉบับพร้อมสิทธิ์ แหล่งที่มา วันที่ สวน/ต้น/Session Metadata ความสูง และที่มาป้ายกำกับ | Quality Rules, Duplicate/Perceptual Hash Audit, Annotation QA | สถิติ Blur/Exposure/Occlusion, Inter-annotator Agreement, Duplicate/Leakage Audit, แบ่งชุดตามต้น/พื้นที่ |

**แนวทางเก็บภาพ:** ให้ความสำคัญกับภาพมะพร้าวจริงบนต้น จากระดับพื้นและมุมสูงที่ปลอดภัย รวมถึงเรือนยอดสูงและต้นสูง บันทึก (1) ความสูงต้นหรือเรือนยอดที่วัด/ประเมิน พร้อมวิธีและความไม่แน่นอน (2) ระยะกล้องถึงผล พร้อมวิธีวัด (3) มุม/ระดับกล้อง (4) ระยะความแก่ที่ผู้เชี่ยวชาญยืนยัน และ (5) รหัสสวน/ต้น/Session ห้ามปีนต้นไม้หรือใช้วิธีเก็บภาพที่ไม่ปลอดภัย ไม่รวมการตัด ปีน หรือเก็บเกี่ยวอัตโนมัติ

**Compute ที่อาจใช้:** CPU สำหรับตรวจคุณภาพภาพ Metadata และ Baseline ขนาดเล็ก; GPU/NPU สำหรับฝึกหรือ Detection ที่หนักขึ้น; MCU สำหรับ I/O และฟังก์ชันความปลอดภัยแบบ Deterministic ไม่ถือว่า MCU ใช้ Vision Model ได้โดยอัตโนมัติ อุปกรณ์จริงยัง TBD

### P02 — Sentinel All-Terrain Inspection Robot Dog

| ความสามารถ / PRS | ข้อมูลนำเข้าและความครอบคลุม | แนวทางที่อาจศึกษา | การประเมิน / หลักฐาน |
|---|---|---|---|
| รับรู้พื้นผิวและความสามารถในการเคลื่อนที่ (SEN-REQ-001/002) | RGB, Depth/Stereo, LiDAR/Point Cloud และ IMU เฉพาะที่ติดตั้งจริง; ใน/นอกอาคาร กรวด หญ้า โคลน ทางลาด และพื้นไม่เรียบ | Geometric Terrain Features, Point-cloud Segmentation, Image Segmentation, Late Fusion | IoU/F1 รายคลาส, Traversability Precision/Recall, ค่าคลาดเคลื่อนความชัน/ความขรุขระเทียบค่าจริง |
| ตรวจจับสิ่งกีดขวางและระยะผ่าน | มุมมองรอบทิศทางระดับพื้นตามตำแหน่งเซนเซอร์จริง; วัตถุต่ำ บาง ยื่นเหนือหัว ถูกบังบางส่วน | Detector + Depth/Geometry; Point-cloud Clustering | Recall ตามขนาด/ความสูง/ระยะ, False Alarm, ขนาดเล็กสุดที่ตรวจได้, Blind-spot Map |
| ระบุตำแหน่งและสร้างแผนที่ | LiDAR/Visual-Inertial Odometry, IMU และ Wheel/Leg Odometry เท่าที่มี | Geometry/SLAM Baseline, Loop Closure และ Map Consistency | ATE/RPE, Map Drift, Relocalisation Success, ผลในฝุ่น/แสงน้อย/ฉากเคลื่อนไหว |
| หลักฐานการตรวจและสัญญาณผิดปกติ | ภาพ/ข้อมูลตามเวลา Pose สถานะเซนเซอร์ และเหตุการณ์ที่ Operator ระบุ | Rules + Anomaly Detection; Grounded VLM สรุปให้ Operator เป็นทางเลือก | Event Precision/Recall, False Alarms/Hour, การตรวจสอบย้อนกลับ, ความสอดคล้องกับผู้ตรวจ |
| การลดระดับอย่างปลอดภัย (SEN-REQ-005/006) | เซนเซอร์/สื่อสารขาดหาย Compute Overload แบตเตอรี่ต่ำ และ Localization ไม่แน่นอน | Deterministic State Machine และ Watchdog; AI Confidence Gate | Fault-injection Pass/Fail, Stop/Hold Latency, ปฏิเสธข้อมูลเก่า, Recovery และ Operator Override |

**Compute ที่อาจใช้:** CPU สำหรับ ROS 2, State Estimation และ Orchestration; GPU/NPU สำหรับ Perception เมื่อผ่านการวัดพลังงาน/ความร้อน; MCU สำหรับ Motor Control และความปลอดภัยอิสระ AI ต้องไม่แทนการออกแบบ Motor Control หรือ Emergency Stop ที่ผ่านการรับรอง/ตรวจสอบ ขอบเขตยาเสพติดและ X-ray ไม่รวมอยู่ในงาน

### P03 — AI HOME Indoor Assistance Robot

| ความสามารถ / PRS | ข้อมูลนำเข้าและความครอบคลุม | แนวทางที่อาจศึกษา | การประเมิน / หลักฐาน |
|---|---|---|---|
| รับรู้คน/วัตถุ/สิ่งกีดขวางในอาคาร (HOME-REQ-001/002) | RGB และ Depth ตามอุปกรณ์จริง; Lobby, Corridor, Doorway, เฟอร์นิเจอร์ รถเข็น กระจก และวัตถุถูกบัง | Compact Detector, Segmentation, Depth Geometry | AP/Recall รายคลาส, Near-field Recall, False Alert, ผลแยกตามระยะ |
| เข้าใจทางเดิน ประตู และพื้นที่ว่าง | RGB/Depth, Odometry และ Map หากมี; แสงเปลี่ยน พื้นสะท้อน ทางแคบ | Geometric Free-space Baseline, Segmentation, SLAM | Free-space IoU, Doorway Width Error, Localization ATE/RPE, Route Completion ใน Simulation/Bench ที่ควบคุม |
| สัญญาณช่วยเหลือที่คำนึงถึงมนุษย์ | ตำแหน่งคน/ท่าทางเท่าที่จำเป็นต่อระยะปลอดภัย ไม่มีการระบุตัวตน | Person Detector, Coarse Pose/Occupancy Zones, Proximity Rules แบบ Deterministic | Recall ตามระยะ/การบัง, Privacy Review, False Proximity Events, Human-factors Review |
| ประมวลผลในเครื่องและคุ้มครองความเป็นส่วนตัว (HOME-REQ-005/006) | ประมวลผลเซนเซอร์ภายในเครื่อง ไม่ระบุใบหน้า ไม่บังคับใช้กฎกับบุคคล แจ้งเตือนบนเครื่อง | On-device Processing, Privacy Filters, Event Minimisation | Data-flow Audit, ทดสอบไม่มี Face ID, Network Isolation, Retention/Deletion Verification |
| นำทางและ fallback อย่างปลอดภัย | สถานะสิ่งกีดขวาง Localization สุขภาพเซนเซอร์ และคำสั่งผู้ใช้ | Navigation Stack แบบทั่วไป + Deterministic Safety State Machine | Stop Distance/Latency บนแท่นทดสอบ, Obstacle Avoidance Success, Fault Injection, Manual Override |

**Compute ที่อาจใช้:** CPU สำหรับ Orchestration/Navigation ภายในเครื่อง; GPU/NPU สำหรับ Vision เมื่อวัด Latency/ความร้อน/พลังงานแล้ว; MCU สำหรับความปลอดภัยและการควบคุมระดับล่าง เน้นจอและการแจ้งเตือนบนตัวเครื่อง ไม่เปิดกล้องจากระยะไกล

### P04 — AI NOMAD Compact Four-Wheel Mobile Assistant

| ความสามารถ / PRS | ข้อมูลนำเข้าและความครอบคลุม | แนวทางที่อาจศึกษา | การประเมิน / หลักฐาน |
|---|---|---|---|
| รับรู้พื้นผิว/ภูมิประเทศ (NOM-REQ-001/002) | RGB/Depth/IMU และ Wheel Odometry ตามที่ติดตั้ง; กระเบื้อง คอนกรีต แอสฟัลต์ ทางลาด ธรณีประตู หญ้า และทางนอกอาคาร | Image Classifier/Segmenter, Geometric Depth, Sensor Fusion | F1/IoU รายคลาส, ค่าคลาดเคลื่อนความชัน/ขั้นต่างระดับ, แยกตามระยะ/แสง/อากาศ |
| รับรู้สิ่งกีดขวางและเส้นทาง | วัตถุต่ำ เสา ขอบทาง ประตู คน และวัตถุเคลื่อนที่; ครอบคลุมด้านหน้า/ข้าง/หลังตามเซนเซอร์จริง | Detector + Depth Geometry, Occupancy Grid, SLAM | Recall ตามขนาด/ระยะ, Free-space IoU, Route Completion, Collision/Near-miss ในการทดสอบควบคุม |
| ความผิดปกติของล้อ/การเคลื่อนที่ | Wheel Encoder/Current/IMU หากติดตั้ง; ลื่น ติดขัด ล้อถูกกีดขวาง | Signal Rules/Statistical Anomaly | Detection Delay, Precision/Recall, False Alarms/Hour, Fault Injection |
| สัญญาณด้ามจับ/น้ำหนักบรรทุก/เสถียรภาพ | สถานะด้ามจับ น้ำหนัก หรือ Mechanical Sensor เมื่อกำหนดจริง | Deterministic Limits + Anomaly Detection | Calibration Error, Overload Detection, การทดสอบการพลิกคว่ำโดยวิศวกรเครื่องกล |
| หยุดอย่างปลอดภัยและผู้ใช้ควบคุมได้ | Perception เก่า เส้นทางถูกปิด เซนเซอร์ขัดแย้ง สื่อสารขาดหาย | Deterministic State Machine/Watchdog | Stop/Hold Latency, Fail-safe State, Override และ Restart Tests |

**ขอบเขตรูปทรง:** ผู้ช่วยเคลื่อนที่ 4 ล้อ ทรงตั้งคล้ายกระเป๋าเดินทาง มีด้ามจับยืดหดได้ ไม่ใช่หุ่นยนต์สี่ขา Humanoid บอดี้การ์ด หรือกระเป๋าถือขึ้นเครื่อง ขนาด/น้ำหนัก/น้ำหนักบรรทุกเป็นเป้าหมายเบื้องต้น รอแบบเครื่องกลและทดสอบ Compute ใช้แนวทาง CPU + GPU/NPU เสริม + MCU อิสระ

### P05 — AI Global SUV

| ความสามารถ / PRS | ข้อมูลนำเข้าและความครอบคลุม | แนวทางที่อาจศึกษา | การประเมิน / หลักฐาน |
|---|---|---|---|
| รับรู้ผู้ใช้ถนนและสิ่งกีดขวาง (SUV-REQ-001) | Camera และ Radar/LiDAR เฉพาะที่เลือก; รถ คนเดินเท้า จักรยาน มอเตอร์ไซค์ สัตว์ งานถนน และสิ่งกีดขวาง ทั้งกลางวัน/คืน/อากาศต่างกัน | Detector, Radar-camera Late Fusion, Tracking | AP, Precision/Recall รายคลาส, Recall ตามระยะ, False Alerts/Distance |
| เข้าใจเลน ขอบถนน และพื้นที่ว่าง (SUV-REQ-002) | Camera และ Geometry ที่ Calibrate; เส้นจาง ถนนไม่มีเส้น แสงจ้า ฝน | Lane/Road-edge Segmentation, Geometry Baseline | IoU/F1, Lateral Error, Availability แยกตามสภาพ, Uncertainty |
| คาดการณ์อันตรายตามเวลา (SUV-REQ-003) | Track หลายเฟรม Ego-motion และ Sensor Data ที่มี Timestamp | Kinematic Baseline, Probabilistic Temporal Model, Action-conditioned World Model สำหรับ Offline Research | HOTA/IDF1, ADE/FDE, Event Precision/Recall, Lead Time, Calibration, False Alerts/km |
| ประเมินน้ำท่วม/น้ำบนถนน (SUV-REQ-004) | ข้อมูลเฉพาะเซนเซอร์และค่าความลึกอ้างอิงที่วัดจริง รูปทรงถนนและการเคลื่อนของน้ำ | Geometry/Depth Sensor, Calibrated Multimodal Estimation | MAE/RMSE, Bias, Confidence Interval แยกสภาพ ห้ามกล่าวอ้างความลึกเชิงเมตริกหากไม่มี Ground Truth |
| HMI แบบแจ้งเตือนและสุขภาพเซนเซอร์ (SUV-REQ-005/006/007) | Alerts, Uncertainty, Sensor Status และ Driver Input | Rule-based Alert Prioritisation, Deterministic Health Monitor | Human-factors, ปฏิเสธข้อมูลเก่า, Fault Injection และ Negative Test ยืนยันว่าไม่มีช่องสั่งพวงมาลัย/คันเร่ง/เบรก |

**ขอบเขต:** AI ให้คำแนะนำเท่านั้น ไม่มีการควบคุมพวงมาลัย คันเร่ง หรือเบรก RWD-first/AWD-capable, Full HEV และการลุยน้ำ 700 มม. เป็นความต้องการ/เป้าหมายแนวคิด ไม่ใช่สมรรถนะฮาร์ดแวร์ที่พิสูจน์แล้ว Compute ต้องผ่านการทบทวนด้านสภาพแวดล้อมยานยนต์ Cybersecurity และ Functional Safety โดยผู้เชี่ยวชาญ มาตรฐานและสถาปัตยกรรมจริงยัง TBD

### P06 — AI Step-Through Scooter

| ความสามารถ / PRS | ข้อมูลนำเข้าและความครอบคลุม | แนวทางที่อาจศึกษา | การประเมิน / หลักฐาน |
|---|---|---|---|
| รับรู้ผู้ใช้ถนนและสิ่งกีดขวาง (SC-REQ-001) | กล้องหน้า/ข้างและเซนเซอร์อื่นเมื่อจัดวางได้จริง; มอเตอร์ไซค์ รถยนต์ คนเดินเท้า สัตว์ และสิ่งกีดขวาง | Compact Detector, Tracking, Radar-camera Late Fusion เป็นทางเลือก | Precision/Recall/F1 รายคลาส แยกตามระยะ/แสง/อากาศ และ False Alerts/Distance |
| รับรู้ความเสี่ยงบนพื้นถนน (SC-REQ-002) | หลุม กรวด เศษวัสดุ น้ำขัง พื้นไม่เรียบ งานถนน; มุมมองผู้ขับและแรงสั่น | Detector/Segmenter, Temporal Classifier, IMU Cue หลัง Calibration | F1 รายคลาส, Event Recall, False Alerts/km, Detection Lead Time, Route-held-out Test |
| ประเมินน้ำ/น้ำท่วม (SC-REQ-003) | Depth/Geometry ที่ Calibrate และค่ามาตรฐานวัดจริง; ผิวน้ำและรูปทรงถนน | Sensor Geometry หรือ Calibrated Depth Model | MAE/RMSE และ Uncertainty ตามระดับน้ำ/สภาพ ห้ามสรุปว่าผ่านน้ำได้อย่างปลอดภัย |
| แจ้งเตือนผู้ขับและวินิจฉัยยานยนต์ (SC-REQ-004/007) | HMI, Sensor Health และสัญญาณรถที่ผ่านการตรวจสอบ | Rules-based Alerting, Signal Diagnostics | การมองจอ/สิ่งรบกวน/ความเข้าใจ, Fault Detection Delay, False Alerts/Hour |
| ขอบเขตระบบขับเคลื่อน (SC-REQ-006) | เครื่องยนต์น้ำมันเป็นกำลังหลักและมีระบบช่วยด้วยไฟฟ้า; ใช้สัญญาณหลังระบุสถาปัตยกรรมไฟฟ้า | Deterministic Energy/Thermal Monitoring; Predictive Model เมื่อมีข้อมูลติดป้ายกำกับ | ตรวจสอบข้อกำหนด/แบบ ห้ามอ้างประหยัดน้ำมัน ระยะทาง หรือกำลังจนกว่าจะทดสอบด้วยเครื่องมือวัด |

**ขอบเขต:** Mild Hybrid หมายถึงใช้น้ำมันเป็นกำลังขับเคลื่อนหลักและมีระบบช่วยด้วยไฟฟ้า ไม่ใช่ไฟฟ้าล้วน AI เป็นระบบให้คำแนะนำ ไม่สั่งพวงมาลัย คันเร่ง หรือเบรก ต้องทดสอบท่านั่ง/การขึ้นลงแบบ Step-through ที่เหมาะกับการสวมกระโปรง การทนน้ำไม่ใช่การอนุญาตให้ขี่ฝ่าน้ำท่วม

## 4. ข้อกำหนดการเก็บชุดข้อมูลภาพและวิดีโอ

สำหรับทุกไฟล์หรือการบันทึก ต้องมี Asset ID ที่ไม่เปลี่ยนแปลง และบันทึก:
- URL/เจ้าของ/ผู้สร้าง/วันที่ถ่าย/วันที่เข้าถึง License และเวอร์ชันที่แน่นอน พร้อมหลักฐานหรือสำเนาข้อความ License
- สิทธิ์เชิงพาณิชย์ การแก้ไข การฝึก/ประเมิน ML และการเผยแพร่ต่อ (แยกตรวจแต่ละสิทธิ์) พร้อมข้อจำกัดและ Attribution
- ประเทศต้นกำเนิด สถานที่ Hosting เมื่อเกี่ยวข้อง หน่วยงานควบคุม และที่มาของ Supplier/Model หากเป็นจีนหรือควบคุมจากจีน หรือไม่ทราบที่มา ให้ปฏิเสธตามนโยบาย PUI89
- ชื่อไฟล์ต้นฉบับ SHA-256 ขนาดภาพ Frame Rate/Duration/Codec ของวิดีโอ Metadata และประวัติการแปลงไฟล์
- ผลิตภัณฑ์ เซนเซอร์/มุมมอง สถานที่/สวน/เส้นทาง/ต้นไม้/Session สภาพแวดล้อม ป้ายกำกับ ผู้ Annotate เวอร์ชัน Annotation และวิธีสร้าง Ground Truth
- สถานะ Privacy/Consent การจัดการใบหน้า/ป้ายทะเบียน/ข้อมูลในบ้าน และนโยบายเก็บรักษา/ลบ
- กลุ่มที่ใช้แบ่ง Train/Validation/Test และเหตุผล

**แนวทางวิดีโอ:** เก็บวิดีโอต้นฉบับเฉพาะเมื่อสิทธิ์อนุญาต บันทึกอัตราการดึงเฟรมและ Timestamp พร้อม Source Video ID ห้ามแบ่งเฟรมติดกันจากวิดีโอเดียวกันไปอยู่ทั้ง Train และ Test ควรแบ่งตามสวน/ต้น/Session, อาคาร/พื้นที่/Session, เส้นทาง/วัน/Session หรือรถ/ผู้ขับ/Session ตามลักษณะงาน และแยกข้อมูลสังเคราะห์/Simulation จาก Test ข้อมูลจริง

**ข้อมูลความสูงมะพร้าวเป็น Metadata บังคับสำหรับตัวอย่างเรือนยอดสูง:** ความสูงต้น/เรือนยอดและระยะกล้องถึงเป้าหมายเป็นคนละตัวแปร ต้องระบุวิธีวัด หน่วย ความไม่แน่นอน และมุมกล้อง การคาดเดาความสูงจากภาพที่ไม่มีการ Calibrate ไม่ใช่ Ground Truth

## 5. การออกแบบ Benchmark และกฎ Metric

1. กำหนดนิยามงาน Taxonomy กฎรวม/ไม่รวม และคู่มือ Annotation ก่อนติดป้ายกำกับ
2. ใช้ผู้ Annotate อิสระกับข้อมูลตัวอย่างที่เหมาะสม และรายงาน Agreement/การตัดสินข้อขัดแย้ง
3. ตรวจภาพซ้ำและเฟรมวิดีโอซ้ำ/ใกล้เคียงก่อนแบ่งชุดข้อมูล
4. แบ่งตามหน่วยอิสระจริง เช่น ต้น สวน สถานที่ อาคาร เส้นทาง Session รถ หรือผู้ขับ ไม่ใช่สุ่มเฟรมติดกัน
5. ล็อก Test Set ห้ามใช้เลือก Threshold, Prompt หรือปรับโมเดล
6. รายงาน Precision, Recall, F1 รายคลาส, Macro-F1, Confusion Matrix และ Confidence Interval; Detection เพิ่ม AP และ Recall ของวัตถุเล็ก/ถูกบัง
7. รายงาน Calibration (ECE/Brier/NLL ตามความเหมาะสม), Risk-Coverage, Abstention, OOD/Domain Shift และตัวอย่างความล้มเหลว
8. วัด End-to-end Latency (p50/p95/p99), Throughput, RAM/VRAM สูงสุด, พลังงาน, อุณหภูมิ, เวลาเริ่มต้น และ Thermal Throttling บนฮาร์ดแวร์ที่ระบุ
9. ทำ Ablation: ถอดเซนเซอร์ ทำให้โมดัลเสียหาย แสงน้อย แสงจ้า ฝน การบัง Motion Blur Timestamp Drift และ Domain Shift
10. เผยแพร่ผลลบและข้อจำกัด Metric ที่ไม่มีนิยาม Test Set จำนวนตัวอย่าง Ground Truth และ Configuration ไม่ถือเป็นหลักฐานสมรรถนะ

**ไม่มีการกำหนดค่า F1 เป้าหมายเดียวสำหรับทุกผลิตภัณฑ์** ค่าเป้าหมายชั่วคราวใน PRS ต้องผ่านการทบทวนและกำหนดแยกตามงาน/โดเมนก่อนทดสอบอย่างเป็นทางการ งานที่เกี่ยวข้องกับความปลอดภัยต้องใช้ Threshold จากการวิเคราะห์อันตรายและผู้เชี่ยวชาญ F1 สูงเพียงอย่างเดียวไม่เพียงพอ

## 6. ระดับ Compute และการนำไปใช้งาน

| ระดับ | บทบาท | งานที่อาจใช้ | สิ่งที่ต้องวัด/ข้อจำกัด |
|---|---|---|---|
| CPU | Baseline และการทำงานในเครื่องต้นทุนต่ำ | Data QA, Metadata, Rules, Compact Classification/Detection, ROS 2, Geometry | รุ่น CPU, จำนวน Thread, p50/p95/p99 Latency, RAM, Power, Sustained Load |
| GPU | ฝึกโมเดลและ Perception Offline ที่หนัก | Training, Detector/Segmenter ขนาดใหญ่, Point Cloud, Temporal Model | รุ่น/ผู้ผลิต/ต้นกำเนิด GPU, VRAM, Watt, Thermal, Throughput, Reproducibility; ไม่ซื้อ Cloud GPU |
| NPU | Inference บนอุปกรณ์เมื่อเข้ากันได้ | Classification/Detection/Segmentation ที่ Quantize แล้ว | Supported Ops, Quantization Drift, Accuracy Delta, License ของ Compiler/Runtime, Latency, Power, Thermal |
| MCU | ควบคุมระดับล่างและความปลอดภัยอิสระ | Watchdog, E-stop Chain, Motor/Sensor I/O, Deterministic Interlock | Timing Determinism, Fault Response, Safety Analysis; ไม่สมมติว่ารัน Vision/VLM ทั่วไปได้ |

ฮาร์ดแวร์ทุกชิ้นต้องผ่านนโยบายประเทศต้นกำเนิดและสิทธิ์เชิงพาณิชย์ของ PUI89 ยังไม่มี Vendor, Board หรือ Compute Module ใดได้รับอนุมัติล่วงหน้า เน้น Offline/Local Processing; Paid API, Subscription และ Cloud Inference อยู่นอกขอบเขต เว้นแต่เจ้าของโครงการเปลี่ยนนโยบายโดยชัดแจ้ง

## 7. ประตูอนุมัติโมเดล ชุดข้อมูล และ Dependencies

รายการจะเปลี่ยนจาก **Candidate — unverified** เป็น **Approved for a defined experiment** ได้เมื่อผ่านครบทุกข้อ:
- ชื่อ/เวอร์ชัน/Release หรือ Commit ที่แน่นอนและ Repository ต้นทาง
- License แยกสำหรับโค้ด Weight Tokenizer Configuration Training Data และ Dependencies
- มีสิทธิ์ใช้เชิงพาณิชย์ชัดเจน ไม่ใช่ Non-commercial, Research-only, Personal-use หรือข้อความกำกวม
- ตรวจประเทศต้นกำเนิดและการควบคุมของผู้สร้าง ผู้ดูแล องค์กร Hosting Supplier และที่มาของ Model/Data ที่เกี่ยวข้อง; ปฏิเสธรายการที่มาจาก/ควบคุมโดยจีนหรือยังไม่ทราบที่มา
- ตรวจความปลอดภัย: Dependency Inventory, Vulnerability, Update Path, Model-file Integrity และกระบวนการสแกนมัลแวร์
- ตรวจเทคนิค: Input/Output Contract, Hardware Support, Reproducible Environment และ Benchmark Protocol
- มีบันทึกอนุมัติโดยมนุษย์ พร้อมผู้ตรวจ วันที่ ลิงก์หลักฐาน และขอบเขตการใช้งานที่อนุญาต

**ห้ามอนุมานสิทธิ์จาก Badge ใน Model Card การเปิด Repository ให้ดูได้ การดาวน์โหลดฟรี License ของ Wrapper หรือการเข้าถึง Dataset** หากหลักฐานไม่ครบ ให้คงสถานะ **Rejected / Hold — rights or origin unresolved** และห้ามนำเข้า Build

## 8. การจัดการความล้มเหลวและ Shared AI Core Contracts

Adapter ของแต่ละผลิตภัณฑ์ควรส่งข้อมูลแบบมีชนิดและ Timestamp ให้สอดคล้องกับแนวคิด Shared AI Core:
- **Observation:** ตัวตนเซนเซอร์ เวลา Frame/Measurement, Calibration และ Health
- **WorldState:** วัตถุ/สภาพแวดล้อมที่ประเมินได้ แหล่งที่มา Uncertainty และช่วงเวลาที่ข้อมูลยังใช้ได้
- **ActionProposal:** ข้อเสนอแนะเท่านั้น พร้อมเงื่อนไข Confidence และเวลาหมดอายุ โดยระบุอำนาจของมนุษย์ในแต่ละผลิตภัณฑ์
- **FailureReport:** ความผิดปกติของเซนเซอร์/โมเดล/Compute/ข้อมูล สถานะข้อมูลเก่า เหตุผล ระดับความรุนแรง และแนวทางกู้คืน

พฤติกรรมบังคับ:
- ยกเลิกข้อมูลที่เก่า หาย เสียหาย หรือ Calibration ไม่ถูกต้อง
- แสดงความขัดแย้งของเซนเซอร์ ห้าม Fusion ซ่อนความขัดแย้ง
- Confidence ต่ำ/OOD/สภาวะที่ไม่รองรับ ต้อง Abstain หรือเข้าสู่ Degraded State ที่กำหนด
- Output จากโมเดลห้าม Override E-stop, Manual Override, Deterministic Interlock หรืออำนาจมนุษย์
- SUV และ Scooter ไม่มีช่องสั่งพวงมาลัย/คันเร่ง/เบรก; HOME, NOMAD และ Sentinel ต้องมีระบบ Stop/Hold และ Low-level Control ที่ออกแบบแยกอิสระ; Coconut ไม่มีการตัดหรือปีนเก็บเกี่ยวอัตโนมัติ

## 9. ระดับหลักฐานและประตูปล่อยงาน

| Gate | หลักฐานขั้นต่ำ | ป้ายสถานะ |
|---|---|---|
| G0 — Defined | นิยามงาน PRS Domain และขอบเขตความเสี่ยงที่อนุมัติ | **Specified** |
| G1 — Rights cleared | License รายไฟล์ สิทธิ์เชิงพาณิชย์ ประเทศต้นกำเนิด และ Provenance ผ่านการตรวจ | **Rights-reviewed** |
| G2 — Reproducible baseline | Split ที่ล็อก Baseline Code/Config Experiment Record และ Run ที่ทำซ้ำได้ | **Implemented** เฉพาะโค้ดที่มีอยู่จริง |
| G3 — Offline benchmark | ผลบน Test ที่ล็อก Metric Uncertainty Failure Analysis และ Hardware Record | **Tested** เมื่อรันจริงแล้วเท่านั้น |
| G4 — Integration/bench | Configuration เซนเซอร์/Compute จริง Fault Injection และ Safety Review | **Integrated / Bench-tested** เมื่อมีหลักฐาน |
| G5 — Field validation | Protocol ที่อนุมัติ หลักฐานภาคสนามที่เป็นตัวแทน การทบทวนอิสระ และข้อจำกัด | **Validated** เมื่อเสร็จสิ้นจริงเท่านั้น |

เอกสาร แผนภาพสถาปัตยกรรม รายการโมเดลที่อาจใช้ หรือค่าเป้าหมายที่เสนอ ไม่ใช่หลักฐานว่า Implemented ห้ามยกระดับสถานะจากความตั้งใจ

## 10. ลำดับงานถัดไป

1. **เจ้าของโครงการทบทวน:** อนุมัติ/แก้ไขขอบเขตงาน Operating Domain ข้อยกเว้น และค่าเป้าหมาย PRS ชั่วคราว
2. **ค้นหาสิทธิ์ก่อน:** สร้าง Candidate Register เท่านั้น ห้ามดาวน์โหลด Asset หรือ Weight ก่อนผ่าน G1
3. **Dataset Schema:** กำหนด Metadata, Annotation Handbook และ Split Group แยกตามผลิตภัณฑ์
4. **เลือก Baseline:** เลือก Baseline ที่โปร่งใสหนึ่งรายการต่องาน หลังตรวจ License/Origin พร้อมบันทึกทางเลือก
5. **Evaluation Harness:** ทำมาตรฐาน Experiment Record, Metrics, Calibration, Leakage Audit และ Hardware Profiling
6. **Pilot ขนาดเล็ก:** ใช้เฉพาะ Asset ที่เจ้าของอนุมัติและผ่านสิทธิ์แล้ว แยกจาก Locked Test Set
7. **ทบทวนผล:** รายงานความล้มเหลวและตัดสินใจเดินหน้า ปรับข้อกำหนด หรือหยุด

**การตัดสินใจถัดไปที่ต้องการ:** ให้เจ้าของโครงการทบทวนเมทริกซ์และอนุญาตให้เริ่มตรวจสอบ Candidate ด้านสิทธิ์/ต้นกำเนิดก่อนเท่านั้น เอกสารนี้ไม่ได้อนุมัติการจัดหา Asset ติดตั้งโมเดล ใช้จ่ายเงิน หรือทดสอบฮาร์ดแวร์จริง

---
**PUI89 — Independent AI & Robotics Initiative**  
**Build the Core. Prove the Products. Scale Globally.**
