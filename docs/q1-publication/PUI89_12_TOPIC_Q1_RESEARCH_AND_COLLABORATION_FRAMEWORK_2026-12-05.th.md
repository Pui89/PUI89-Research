# กรอบหัวข้อวิจัย Q1 จำนวน 12 หัวข้อ และแนวทางความร่วมมือทางวิชาการ PUI89

## 1. วัตถุประสงค์

**การเปลี่ยนแปลงที่ผู้ก่อตั้งอนุมัติ (13 ธันวาคม 2026):** C01 ใช้ชื่อ **Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features** / **การจำแนกระยะลักษณะปรากฏของมะพร้าวโดยอัตโนมัติด้วยคุณลักษณะภาพและข้อมูลตามเวลา** โดยใช้ลักษณะภายนอกและข้อมูลตามเวลาเท่านั้น ไม่ใช้คนกำหนดป้ายกำกับ และไม่อ้างความสุกทางชีวภาพที่ผ่านการยืนยัน

จัดหัวข้อวิจัย 2 เรื่องต่อผลิตภัณฑ์ รวม 12 เรื่องสำหรับ PUI89 ทั้ง 6 ผลิตภัณฑ์ โดย Shared AI Core เป็นโครงสร้างพื้นฐานร่วม ไม่ใช่ผลิตภัณฑ์ที่ 7 แต่ละบทความต้องมีคำถามวิจัย การทบทวนวรรณกรรม ชุดข้อมูลที่มีสิทธิ์ชัดเจน protocol บันทึกการทดลอง การวิเคราะห์สถิติ และตารางเชื่อมโยงข้อกล่าวอ้างกับหลักฐานของตนเอง

12 หัวข้อนี้เป็นแผน ไม่ใช่การทดลองพร้อมกันทั้งหมด ควรเลือกทำทีละงาน และใช้กฎ PUI89: ไม่ใช้บริการมีค่าใช้จ่ายหรือซื้ออุปกรณ์โดยไม่ได้รับอนุมัติ ไม่ใช้ทรัพยากรที่มีต้นกำเนิด/การควบคุมจากจีน และต้องตรวจสิทธิใช้เชิงพาณิชย์และฝึก ML ให้ชัดเจนก่อนใช้งาน

## 2. หัวข้อวิจัย 12 เรื่อง

### 1) Coconut Harvest AI
- **C01 — Automatic Coconut Appearance-Stage Classification Using Visual and Temporal Features (การจำแนกระยะลักษณะปรากฏของมะพร้าวโดยอัตโนมัติด้วยคุณลักษณะภาพและข้อมูลตามเวลา):** จำแนกกลุ่มลักษณะภายนอก 4 กลุ่มจากคุณลักษณะภาพที่วัดได้และข้อมูลตามเวลา โดยไม่ใช้ Human Annotation หรือให้ผู้เชี่ยวชาญกำหนด/แก้ป้ายกำกับ ไม่อ้างว่าเป็นความสุกทางชีวภาพ คุณภาพภายใน หรือความพร้อมเก็บเกี่ยว ใช้คุณลักษณะภาพที่วัดได้ กฎสี/พื้นผิวแบบกำหนดแน่นอน และข้อมูลตามเวลา โดยไม่ใช้ pseudo-labels และกำหนดกรณีหลักฐานไม่พอเป็น `UNKNOWN` ประเมินความสม่ำเสมอข้ามต้น/สวน/รอบถ่าย/สภาพแสง ความคงทนของกลุ่ม การ abstain และความสอดคล้องเชิงเวลา ห้ามรายงาน accuracy เทียบกับ pseudo-labels เสมือนเป็น independent ground truth
- **C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization:** ตรวจจับและประมาณระยะ/ตำแหน่งเป้าหมายสำหรับแขนเก็บเกี่ยวแบบเครนที่ไม่ปีนต้น ต้องมี RGB/depth หรือหลายมุมมองที่สอบเทียบแล้ว และค่าระยะ/ตำแหน่งอ้างอิงที่วัดจริง ประเมิน detection AP, range MAE/RMSE และ 3D target error ซอฟต์แวร์ไม่ใช่หลักฐานความปลอดภัยของแขนจริง

### 2) PUI89 Sentinel — หุ่นยนต์ตรวจสอบสี่ขา
- **S01 — Automatic Terrain Perception and Uncertainty-Aware Traversability Assessment for Quadruped Inspection Robots:** ใช้ RGB/Depth/LiDAR และ IMU/ข้อมูลข้อต่อหรือเท้าเมื่อมี เพื่อจำแนกลักษณะพื้นผิวและประเมินว่าเส้นทางมีโอกาสเคลื่อนผ่านได้เพียงใด พร้อมระบุความไม่แน่นอนและสถานะ Unknown/Abstain สร้าง label จากค่าที่วัดได้โดยตรง เรขาคณิตที่สอบเทียบแล้ว กฎแบบกำหนดแน่นอน ข้อจำกัดทางฟิสิกส์ และ metadata ที่ตรวจสอบที่มาได้เท่านั้น ต้องซิงโครไนซ์และสอบเทียบเซนเซอร์ และแยกผลจำลองออกจากผลฮาร์ดแวร์จริง ประเมิน terrain macro-F1, traversability AUROC/AUPRC/F1 (เมื่อมีผลอิสระ), false-safe rate, calibration error, abstention coverage และ latency; การอ้างผลการเคลื่อนที่จริงต้องทดสอบฮาร์ดแวร์ภายใต้การควบคุม
- **S02 — Balance-Loss Prediction and Recovery-State Assessment for Safe Quadruped Inspection:** ตรวจจับสัญญาณก่อนเสียสมดุลและประเมินสถานะฟื้นตัว ต้องมี IMU/ข้อต่อ/แรงสัมผัสเท้า protocol การทดลองควบคุม และการตรวจสอบความปลอดภัย ประเมิน event F1, warning lead time, recovery success และ safe-stop rate ห้ามอ้างการฟื้นตัวเองก่อนพิสูจน์ด้วยฮาร์ดแวร์

### 3) AI HOME Safety Robot
- **H01 — Privacy-Preserving, Identity-Free Perception for Shared Residential Common Areas:** ประเมินคนอยู่/สิ่งกีดขวางในล็อบบี้และทางเดินโดยไม่ระบุตัวบุคคล ต้องมีข้อมูลที่ผ่าน privacy review และฐานกฎหมาย/ความยินยอม ไม่มี face recognition หรือ resident profiling ประเมิน occupancy/obstacle metrics และ privacy leakage
- **H02 — Uncertainty-Aware Human-Aware Indoor Navigation and Safe-Hold Decisions:** ทดสอบการนำทางใกล้คน ประตู และสิ่งกีดขวาง พร้อม safe-hold เมื่อข้อมูลไม่ชัด ต้องแยก simulation จากการทดลองจริง ประเมิน task completion, intervention, minimum clearance, near-miss และ false safe-go

### 4) AI NOMAD — ผู้ช่วยเคลื่อนที่แนวตั้ง 4 ล้อ
- **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data:** สร้างลำดับเหตุการณ์การยก เอียง ลาก วาง และกระแทกกระเป๋าจากข้อมูล IMU และเซนเซอร์สัมผัสที่ซิงโครไนซ์ โดยใช้สถานะ rigid-body simulator และ contact/impulse rules เป็น Automatic Ground Truth
- **N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage:** ตรวจจับการเสื่อมประสิทธิภาพการระบายความร้อนโดยเปรียบเทียบการตอบสนองทางความร้อนที่สังเกตได้หรือจำลองกับ thermal model ที่ประกาศสมมติฐานชัดเจน ภายใต้การเปลี่ยน workload, ambient conditions และ operating states พร้อมประเมินการควบคุมพัดลมและภาระงาน AI โดยคำนึงถึงพลังงานภายในขอบเขตความร้อนของกระเป๋าเคลื่อนที่ ใช้ deterministic thermal-network simulation, known heat inputs, thermal boundary conditions และ injected cooling faults เป็นแหล่ง Automatic Ground Truth แยกผลจำลองจากการวัดฮาร์ดแวร์อย่างชัดเจน **สถานะ PROPOSED / DOCUMENTED เท่านั้น; Novelty HOLD** จนกว่าจะผ่านการทบทวนวรรณกรรมและสิทธิบัตรระดับข้อกล่าวอ้าง ยังไม่อ้าง implementation, training, testing หรือ physical validation

### 5) PUI89 AI Global SUV — ระบบช่วยผู้ขับขี่
- **V01 — Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence:** รวมข้อมูลถนนตามเวลาเพื่อคาดการณ์อันตรายและแจ้งเตือนผู้ขับขี่ ต้องมีข้อมูลหลายโมดัลที่มีสิทธิ์และแบ่งตามเส้นทาง/การขับ ประเมิน event recall, warning lead time, calibration และ false alerts ต่อชั่วโมง เป็นระบบเตือนเท่านั้น เป้าหมายลุยน้ำ 700 มม. ยังไม่ผ่านการยืนยัน
- **V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention:** ประเมินความเสี่ยงของรถโดยเปิดเผยความไม่แน่นอนของ timestamp, ความขัดแย้งของเซนเซอร์, sensor faults และหลักฐานที่ไม่เพียงพอ ใช้ simulator world/vehicle state, timestamp, calibration state และ injected sensor faults เป็นแหล่ง label แบบกำหนดแน่นอน ประเมิน risk/event metrics, calibration, abstention coverage และ failure cases; ไม่มีอำนาจควบคุมพวงมาลัยหรือเบรก และไม่อ้าง vehicle safety certification

### 6) PUI89 AI Step-Through Scooter — Mild Hybrid น้ำมันเป็นหลัก
- **M01 — Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment:** ตรวจจับอันตรายน้ำท่วมจาก rider-view และประมาณระดับน้ำเมื่อมีค่าที่วัดจริง ต้องเก็บข้อมูลอย่างปลอดภัยและมี ground truth ระดับน้ำ ประเมิน hazard precision/recall, depth MAE/RMSE, warning lead time และ false alerts ห้ามขับเข้าไปในน้ำท่วมอันตราย เป้าหมาย 20 ซม. ยังเป็นข้อเสนอ
- **M02 — Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers:** ผสานแบบจำลองพลวัตยานยนต์กับ temporal learning เพื่อทำนายสถานะรถสองล้อจากอินพุตผู้ขับขี่และสภาพถนน ต้องมี rider input, speed, IMU และ vehicle-state telemetry ที่สอบเทียบแล้ว ประเมิน state-prediction MAE/RMSE, calibration และ OOD detection ใช้เพื่อแจ้งเตือนเท่านั้น ไม่มีการควบคุมพวงมาลัย คันเร่ง หรือเบรก

## 3. ลำดับการทำงาน

| ผลิตภัณฑ์ | หัวข้อเริ่มต้น | หัวข้อต่อยอด | ข้อมูลสำคัญ |
|---|---|---|---|
| Coconut | C01 ลักษณะภายนอก/ข้อมูลตามเวลา | C02 ตำแหน่ง/ระยะ | ภาพจริง + measured visual features/rules; ไม่ใช้ human annotation หรือ pseudo-labels |
| Sentinel | S01 terrain perception/traversability | S02 สมดุล/ฟื้นตัว | telemetry หุ่นยนต์สี่ขา |
| AI HOME | H01 privacy perception | H02 indoor navigation | ข้อมูลพื้นที่ส่วนกลางที่ผ่านการตรวจ |
| NOMAD | N01 handling-event reconstruction | N02 thermal degradation detection and energy-aware control (PROPOSED / NOVELTY HOLD) | IMU/contact telemetry; thermal-network simulation, temperature/fan/power states and injected cooling faults |
| SUV | V01 temporal hazard | V02 fault-aware risk estimation | ข้อมูลหลายโมดัลแบ่งตามเส้นทาง/การขับและ sensor-health telemetry |
| Scooter | M01 flood perception | M02 hybrid world model | rider-view, ระดับน้ำจริง, vehicle-state |

หัวข้อแรกของแต่ละคู่เป็นตัวเลือกเริ่มต้น ไม่ควรทำ 12 งานพร้อมกัน ให้ทบทวนวรรณกรรมและความเป็นไปได้ก่อนเลือกหนึ่งหัวข้อที่มีช่องว่างจริง เข้าถึงข้อมูลโดยชอบ มี ground truth วัดได้ ทำงานแบบไม่เสียค่าใช้จ่าย และตรวจสอบได้

## 4. ความร่วมมือทางวิชาการและการเป็นผู้เขียน

### ผู้ก่อตั้ง/ผู้ริเริ่มงานวิจัย
อาจรับผิดชอบการกำหนดปัญหาจากผลิตภัณฑ์ ทิศทางวิจัย ข้อกำหนดระบบ การประสานแหล่งข้อมูล การกำกับชุดข้อมูล การพัฒนาเทคนิค การทดลอง การตีความผล และการร่างบทความ เฉพาะส่วนที่ทำจริงและมีหลักฐาน

### Dr. Olarik Surinta — ผู้ร่วมวิจัยที่ได้รับเชิญ
**สถานะ: เชิญร่วม / ยังไม่ได้รับการยืนยัน** ไม่ถือว่าท่านตอบรับเป็นที่ปรึกษา ผู้ร่วมวิจัย หรือผู้เขียนแล้ว

หากท่านสนใจ บทบาทที่มีประโยชน์ ได้แก่ (1) ปรับคำถามวิจัยและข้อเสนอผลงานใหม่ (2) ตรวจวรรณกรรมและช่องว่าง (3) วิจารณ์วิธีวิจัย baseline และ ablation (4) ตรวจสถิติ ขนาดตัวอย่างและความไม่แน่นอน (5) ตรวจผล ข้อจำกัดและต้นฉบับ (6) แนะนำวารสารและความพร้อมส่ง ไม่ควรคาดหวังให้ท่านทำข้อมูล/ทดลองทั้งหมดหรือรับประกัน Q1 ต้องตกลงขอบเขตและเวลาร่วมกันก่อน

### กติกาผู้เขียน
- ตัดสินแยกเป็นรายบทความตามการมีส่วนร่วมทางวิชาการจริงและนโยบายวารสาร
- ตำแหน่งผู้เขียนลำดับที่ 2 เป็นเพียงข้อเสนอ ไม่ใช่ตำแหน่งที่จองไว้ ต้องมีส่วนร่วมเพียงพอ ตรวจและอนุมัติฉบับสุดท้าย และรับผิดชอบส่วนงานของตน
- การส่งหัวข้อหรือได้รับเอกสารอย่างเดียวไม่ถือเป็นผลงานผู้เขียน
- ใช้ CRediT contribution statement และยืนยันลำดับผู้เขียนก่อนส่ง
- คำแนะนำเล็กน้อยอาจเหมาะกับ Acknowledgements มากกว่า โดยต้องได้รับอนุญาต
- ห้ามใส่ชื่อบุคคลหรือสถาบันเป็นผู้ร่วมงาน/ผู้เขียนโดยไม่ได้รับความยินยอม

### เป้าหมายการร่วมงานครั้งแรก
เสนอให้ตรวจ brief เพียงหนึ่งหน้าในหัวข้อที่แข็งแรงที่สุด โดยขอความเห็น 4 ประเด็น: ช่องว่างวิจัย ความใหม่เมื่อเทียบงานล่าสุด ระเบียบวิธี และความเหมาะสมต่อการตีพิมพ์ หากสนใจจึงค่อยตกลงงานและความคาดหวังเรื่องผู้เขียนเป็นลายลักษณ์อักษร

## 5. ด่านหลักฐานก่อนส่ง Q1

1. **วรรณกรรม:** สืบค้นปัจจุบันอย่างทำซ้ำได้และมีตารางแหล่งอ้างอิง ความใหม่ยังไม่ยืนยันจนกว่าจะตรวจสอบ
2. **สิทธิและจริยธรรม:** ตรวจสิทธิรายไฟล์สำหรับการใช้เชิงพาณิชย์และฝึก ML ที่มา แหล่งกำเนิด/การควบคุมที่ไม่ขัดกฎ PUI89 ความเป็นส่วนตัว/ความยินยอม และสิทธิตีพิมพ์
3. **Ground truth:** ใช้ค่าที่วัดได้จริงหรือ labels ที่มีหลักฐานจากแหล่งข้อมูลเดิม; ใช้เฉพาะ Sensor-derived, Geometry-based, Rule-based, Physics-based และ Metadata-based references ที่ตรวจสอบได้ ห้ามใช้ Human Annotation หรือ Pseudo-Labels
4. **Protocol:** หน่วยวิเคราะห์ เหตุผลขนาดตัวอย่าง/กำลังทดสอบหรือ precision, primary endpoint, เกณฑ์คัดเข้า/ออก grouped split, baseline และแผนสถิติก่อนเปิด test set
5. **การทดลอง:** code/model/data version ที่ทำซ้ำได้ การรัน local ไม่มีค่าใช้จ่าย baseline, ablation, robustness, failure cases และการวัดทรัพยากร
6. **การตรวจอิสระ:** ผู้ตรวจที่ไม่ได้พัฒนาระบบตรวจ protocol สิทธิข้อมูล สถิติ การตีความ และการเชื่อมข้อกล่าวอ้างกับหลักฐาน
7. **ต้นฉบับ:** รายงานครบ ความยินยอมผู้เขียน คำชี้แจง ethics/data/funding/COI และตรวจวารสาร/ฐานข้อมูล/quartile ของปีปัจจุบัน

เป้าหมาย Q1 ไม่ใช่การรับประกัน ห้ามสร้างผล จำนวนตัวอย่าง ความใหม่ เอกสารอ้างอิง quartile หรือความยินยอมของผู้เขียนขึ้นเอง

## 6. สถานะปัจจุบัน

| งาน | สถานะ |
|---|---|
| จัด 12 หัวข้อครอบคลุม 6 ผลิตภัณฑ์ | DOCUMENTED — PROPOSED |
| ยืนยันช่องว่างวรรณกรรม 12 เรื่อง | NOT YET VERIFIED |
| ตรวจสิทธิ commercial + ML รายไฟล์ | NOT YET VERIFIED |
| จัดหา/ติดป้ายชุดข้อมูล | NOT STARTED / NOT EVIDENCED |
| แบ่ง train/validation/test | NOT STARTED |
| ฝึกและทดสอบโมเดล | NOT STARTED / NOT EVIDENCED |
| ตรวจสอบทางกายภาพ | NOT STARTED / NOT EVIDENCED |
| ความร่วมมือกับ Dr. Olarik | INVITED / ยังไม่มีคำตอบบันทึกไว้ |
| ลำดับผู้เขียน | NOT AGREED |
| ความพร้อมส่งหรือการตอบรับ Q1 | NOT ESTABLISHED |

**ลำดับถัดไป:** ทบทวนวรรณกรรม 12 เรื่อง → ให้คะแนนความเป็นไปได้/สิทธิข้อมูล → เลือกหนึ่งหัวข้อหลัก → ทำ brief หนึ่งหน้าให้ผู้เชี่ยวชาญตรวจ → เคลียร์ข้อมูลและล็อก protocol → ทดลอง pilot ที่ทำซ้ำได้เมื่อผ่านทุกด่าน

## 7. ขอบเขตและสิ่งที่ยังไม่ได้ทำ

เอกสารนี้ไม่ได้ดาวน์โหลดหรืออนุมัติชุดข้อมูล ไม่ได้ให้สิทธิใช้งาน ไม่ได้อนุมัติค่าใช้จ่าย/ซื้อฮาร์ดแวร์ ไม่ได้ฝึกโมเดล ไม่ได้ยืนยันผลทางกายภาพ ไม่ได้ติดต่ออาจารย์หรือส่งอีเมล ไม่ได้แต่งตั้งผู้เขียนร่วม ไม่ได้ merge โค้ด และไม่ได้เผยแพร่คำกล่าวอ้างผลิตภัณฑ์ ให้ใช้ feature branch และ Draft PR เพื่อการตรวจสอบ ห้าม merge หรือ deploy หากไม่มีการอนุมัติจากผู้ก่อตั้งอย่างชัดเจน


## มาตรฐาน PUI89 Automatic Label Generation — ทั้ง 12 หัวข้อ

**ข้อบังคับ:** สร้าง Label อัตโนมัติเท่านั้น ไม่ใช้ Human Annotation, Manual Correction, Expert-created Labels, Model-generated Pseudo-Labels, Clustering-derived Pseudo-Labels หรือ Ground Truth ที่สร้างขึ้นเอง

แหล่งสร้าง Label ที่อนุญาตมี 5 ประเภท: (1) Sensor-derived labels จากค่าที่วัดได้จริง (2) Geometry-based labels จากเรขาคณิตที่สอบเทียบ (3) Rule-based labels จากกฎ deterministic ที่มีเวอร์ชัน (4) Physics-based labels จากสมการ/ข้อจำกัดฟิสิกส์ และ (5) Metadata-based labels จากข้อมูลอ้างอิงที่ตรวจสอบที่มาและสิทธิ์ได้

ทุก Label ต้องบันทึก provenance, calibration, synchronization, เวอร์ชันสูตร/กฎ, timestamp และ uncertainty หากหลักฐานไม่พอให้ใช้ UNKNOWN หรือ abstain ส่วน independent ground truth ต้องมาจากการวัดหรือ reference ที่แยกจากวิธีสร้าง Label หากไม่มี ให้รายงานเฉพาะ repeatability/consistency ห้ามอ้าง accuracy หรือผลทางกายภาพที่ยังพิสูจน์ไม่ได้

ดู [เมทริกซ์ Automatic Label Generation ทั้ง 12 หัวข้อ](PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.th.md).

## 8. Focused Research Methodology — Synthetic Data + Automatic Labeling + AI Model Evaluation

**Implementation reference:** [PUI89 Focused Research Methodology v1.0](PUI89_FOCUSED_RESEARCH_METHODOLOGY_SYNTHETIC_DATA_AUTOMATIC_LABELING_AI_EVALUATION_V1.0.th.md).

The companion document operationalizes three shared engines across the 12 approved topics: Synthetic Data Generation, Automatic Ground-Truth Labeling, and AI Model Evaluation. It includes topic-specific scenario designs, independent label evidence, inputs, baseline candidates, ablations, robustness conditions, primary outcomes, and claim boundaries.

This supplement preserves all approved topic titles and scopes. It does not authorize training or dataset use by itself. Commercial/ML rights, provenance, privacy, and the applicable training gate remain mandatory. Human annotation, manual label correction, expert-created labels, model-generated pseudo-labels, and AI predictions as ground truth remain prohibited. Unsupported cases must be UNKNOWN/abstain. Synthetic and real-world results must be reported separately.

The original execution rule remains: screen literature, feasibility, and rights, then select one topic at a time for protocol and experiments. Reusable preparation and independent design work may proceed in parallel. Documentation of this methodology is not evidence of data acquisition, training, test success, physical validation, novelty, or Q1 readiness.


## 9. Shared Automatic Ground-Truth Labeling + LoRA Training Protocol — ทั้ง 12 หัวข้อ

ส่วนนี้เพิ่ม LoRA เป็นวิธีการฝึกแบบประหยัดพารามิเตอร์ (parameter-efficient fine-tuning) ใน Shared AI Core โดยไม่เปลี่ยนคำถามวิจัยหรือขอบเขตของ 12 หัวข้อ และไม่ถือว่า LoRA เป็นโมเดลหรือผลิตภัณฑ์ใหม่

### 9.1 กฎ Automatic Ground-Truth Labeling

สร้าง label จากข้อมูลที่มีหลักฐานอ้างอิงโดยอัตโนมัติเท่านั้น โดยใช้ Geometry, Physics, Simulator State, Sensor Measurement และ Deterministic Rules ตามความเหมาะสมของแต่ละหัวข้อ ห้าม Human Annotation, Manual Correction, Expert-created Labels, AI/VLM-generated labels, Pseudo-labels, clustering-derived labels หรือการใช้ prediction/reward score เป็น ground truth

| Topic | แหล่ง Ground Truth / Automatic Label ที่อนุญาต |
|---|---|
| C01 | ค่าคุณลักษณะสี/พื้นผิวที่คำนวณจากภาพตามสูตรที่ตรึงเวอร์ชัน และกลุ่มลักษณะปรากฏจาก deterministic thresholds; ไม่อ้าง biological maturity |
| C02 | 3D object coordinates, camera calibration, depth และระยะจาก scene geometry ที่ทราบค่า |
| S01 | terrain geometry, slope, roughness, obstacle clearance และ physics-based traversability constraints |
| S02 | simulator body state, angular velocity, joint state, foot-contact state และเหตุการณ์เสียสมดุลที่กำหนดจาก physics |
| H01 | object/occupancy location, bounding geometry และ occlusion state จาก simulator; ห้าม identity labels |
| H02 | agent/person positions, route geometry, clearance, collision และ safe-hold state จาก simulator |
| N01 | rigid-body state, contact events/impulses, orientation, acceleration/angular velocity และ deterministic handling-event rules |
| N02 | deterministic thermal-network simulator states, known heat inputs, thermal boundary conditions, fan/airflow assumptions, injected cooling faults และ sensor/power telemetry ที่สอบเทียบ; thermal-model residual เป็นตัวชี้วัดความเบี่ยงเบน ไม่ใช่ ground truth ด้วยตัวเอง |
| V01 | object states, trajectories, time-to-collision และ hazard events จาก simulator state ที่กำหนดไว้ |
| V02 | sensor availability, sensor noise/disagreement และ hazard state ที่รู้ค่าจากฉากจำลอง; label ความเพียงพอของหลักฐานต้องมาจากกฎที่ประกาศล่วงหน้า |
| M01 | water-surface level, road geometry และ reference water depth จาก simulator |
| M02 | vehicle pose, velocity, acceleration, yaw rate, steering/action inputs และ dynamic state จากสมการ/physics simulator |

ทุก label ต้องเก็บ source/provenance, scene/configuration ID, random seed, timestamp, calibration, formula/rule version, units และ uncertainty/validity flag หากไม่สามารถคำนวณ label ได้อย่างมีหลักฐาน ให้กำหนด UNKNOWN/ABSTAIN และไม่นำตัวอย่างนั้นไปฝึกแบบ supervised โดยแอบแทนค่าที่คาดเดา

แยก synthetic ground truth ออกจาก physical reference measurements อย่างชัดเจน การประเมินกับ synthetic labels แสดงผลใน simulator domain เท่านั้น หากไม่มี independent reference ห้ามอ้าง physical accuracy หรือ real-world validation

### 9.2 กฎ LoRA / QLoRA

1. LoRA เป็น candidate training method สำหรับ neural models ที่รองรับการเพิ่ม low-rank adapters เท่านั้น ไม่ได้หมายความว่าโมเดลทุกชนิดหรือทุก pipeline จำเป็นต้องใช้ LoRA
2. เริ่มจาก Base Model และ frozen-feature/linear-probe baseline ก่อน จากนั้นเปรียบเทียบ LoRA; ทดลอง QLoRA เฉพาะเมื่อ quantization รองรับ architecture และ runtime โดยไม่ลดความถูกต้องเกินเกณฑ์ที่กำหนด
3. ใช้ adapter แยกตาม topic เป็นค่าเริ่มต้น ห้ามแชร์ adapter ข้ามผลิตภัณฑ์โดยไม่มีการทดลอง cross-topic transfer, negative transfer และ regression
4. บันทึก base model/revision, weight/code/data licenses, model origin, dependency provenance, adapter config (เช่น rank, alpha, dropout, target modules), quantization config, seed, data split, optimizer, training steps, hardware, peak RAM/VRAM, latency และ checkpoint hashes
5. เปรียบเทียบ Base/Frozen หรือ Linear Probe/LoRA และ QLoRA เมื่อทำได้; Full Fine-tuning เป็น reference เฉพาะเมื่อมีทรัพยากรที่อนุมัติ ไม่ใช่ข้อบังคับ
6. วัด trainable parameters, model/adapter size, training time, peak memory, inference latency, task metrics, calibration, OOD/robustness และ failure cases
7. แยก train/validation/test ตาม scene, environment, sequence, route หรือ simulator seed เพื่อป้องกัน data leakage; ตรึง test set ก่อนปรับ hyperparameters
8. LoRA, QLoRA, VLM หรือโมเดลใด ๆ ห้ามสร้าง/แก้ไข ground truth และห้ามใช้ prediction เป็น pseudo-label
9. การใช้ LoRA ไม่รับประกันว่าจะฝึกได้บน CPU หรือทรัพยากรฟรี ต้องทำ feasibility/runtime test ก่อน และห้ามใช้ paid GPU, paid API, paid cloud หรือบริการที่มีค่าใช้จ่าย
10. ปิดการรัน custom remote code เป็นค่าเริ่มต้น; pin revision และตรวจ source, dependencies, license, model origin และข้อจำกัดด้าน commercial use ก่อนดาวน์โหลด/รัน
11. การบันทึกผลการทดลองต้องทำซ้ำได้และไม่อัปโหลดข้อมูลหรือ checkpoint ไปยังบริการภายนอกโดยไม่มีการอนุมัติอย่างชัดเจน

### 9.3 LoRA application map สำหรับ 12 หัวข้อ

| Topic | จุดที่อาจใช้ LoRA (เมื่อ architecture รองรับ) | การประเมินเฉพาะหัวข้อ |
|---|---|---|
| C01 | image/temporal feature encoder หรือ classifier head | group consistency, temporal stability, abstention, illumination robustness |
| C02 | object detector, segmentation/depth encoder หรือ localization head | AP, range MAE/RMSE, 3D localization error |
| S01 | RGB/depth/LiDAR feature encoder หรือ traversability predictor | macro-F1, AUROC/AUPRC, false-safe rate, calibration |
| S02 | temporal IMU/joint/contact encoder หรือ event predictor | event F1, warning lead time, recovery-state error |
| H01 | identity-free detection/occupancy feature encoder | occupancy/obstacle metrics, privacy leakage |
| H02 | perception encoder หรือ navigation/safe-hold policy component | task completion, minimum clearance, near-miss, false safe-go |
| N01 | IMU/contact temporal event-reconstruction model | event Macro-F1, onset/boundary error, impact impulse error and UNKNOWN coverage |
| N02 | thermal time-series encoder, residual/fault-detection head หรือ energy-aware control component เมื่อ architecture รองรับ | cooling-degradation event F1/PR-AUC, detection delay, false alarms, thermal-limit violations, energy per inference/task, workload throughput และ UNKNOWN coverage |
| V01 | multimodal temporal encoder หรือ hazard-event predictor | event recall, warning lead time, calibration, false alerts/hour |
| V02 | evidence-fusion encoder หรือ abstention/decision component | unsupported-alert rate, missed-event rate, abstention coverage |
| M01 | image/depth encoder, segmentation หรือ water-depth estimator | hazard precision/recall, depth MAE/RMSE, warning lead time |
| M02 | temporal/dynamics residual model หรือ action-conditioned world-model component | state MAE/RMSE, calibration, OOD detection |

ตารางนี้เป็น mapping ของจุดที่ควรสำรวจ ไม่ใช่การยืนยันว่าโมเดลที่เลือกมี LoRA module พร้อมใช้ หรือว่าผ่านการฝึกแล้ว

### 9.4 Experimental design ขั้นต่ำ

สำหรับแต่ละหัวข้อที่เข้าสู่การทดลอง ให้กำหนด protocol ล่วงหน้าและเปรียบเทียบอย่างน้อย:
- Baseline ที่ไม่ fine-tune (หรือ deterministic/physics baseline ที่เหมาะกับโจทย์)
- Frozen encoder + linear probe เมื่อเหมาะสม
- LoRA adapter
- QLoRA เมื่อ architecture และทรัพยากรรองรับ
- Full fine-tuning เฉพาะเมื่อเป็นไปได้และได้รับอนุมัติ

ทำ ablation อย่างน้อยกับ adapter configuration/target modules และ input modality ที่เกี่ยวข้อง พร้อม robustness tests ต่อแสง การบังกัน noise, missing sensors, domain shift หรือ OOD ตามโจทย์ บันทึกผลทุก run รวมทั้ง failed runs ห้ามเลือกเฉพาะผลที่ดีที่สุดโดยไม่รายงาน protocol

### 9.5 สถานะและข้อจำกัด

การเพิ่ม protocol นี้มีสถานะ **DOCUMENTED — PROPOSED** เท่านั้น ไม่ได้หมายความว่าได้สร้าง synthetic images, สร้าง labels, ดาวน์โหลดโมเดล, ติดตั้ง LoRA, ฝึก adapter, ทดสอบ QLoRA หรือ validate ผลแล้ว แต่ละหัวข้อต้องผ่าน literature/novelty screening, data rights, model/code/weights license, origin, privacy, compute feasibility และ protocol approval ก่อนเริ่มงานจริง

ลำดับสถานะต้องแยกเป็น Proposed → Discovered → Screened → Approved → Implemented → Trained → Tested → Validated โดยห้ามเลื่อนสถานะหากไม่มี artifact และหลักฐานตรวจสอบได้


### 9.6 Shared LoRaWAN communication protocol — 6 ผลิตภัณฑ์ / 12 หัวข้อ

LoRaWAN เป็นชั้นสื่อสาร IoT เสริม ไม่ใช่ AI model, ไม่ใช่ระบบสร้าง Ground Truth และไม่ใช่ช่องทางส่งภาพ/วิดีโอ/LiDAR ปริมาณมาก การสร้าง Automatic Labels ต้องอาศัยแหล่งอ้างอิงในข้อ 9.1 โดยตรง; การรับส่งแพ็กเก็ตผ่าน LoRaWAN เป็นเพียง telemetry/evidence transport และต้องตรวจสอบ timestamp, device identity แบบไม่ระบุตัวบุคคล, calibration, packet loss และ provenance ก่อนใช้เป็นข้อมูลอ้างอิง

| Product | Topic | LoRaWAN use case ที่ควรศึกษา | ข้อจำกัด/label evidence |
|---|---|---|---|
| Coconut Harvest AI | C01 | ส่งสรุปกลุ่มลักษณะปรากฏ, sensor status และ orchard microclimate | Label มาจาก image features/rules ที่ตรึงเวอร์ชัน ไม่ใช่จากการส่งแพ็กเก็ต |
| Coconut Harvest AI | C02 | ส่งพิกัดเป้าหมายแบบย่อ, machine status และ telemetry | 3D target ground truth มาจาก calibrated geometry/depth; ห้ามส่งภาพดิบผ่าน LoRaWAN |
| Sentinel | S01 | ส่ง terrain summary, robot health และ sensor status | Terrain labels มาจาก geometry/physics/sensor reference ที่ตรวจสอบได้ |
| Sentinel | S02 | ส่ง event summary และ health alert หลัง local detection | Balance/recovery labels มาจาก synchronized simulator/hardware state; safety control ต้อง local real-time |
| AI HOME | H01 | ส่ง occupancy/environment summaries และ sensor health โดยไม่ส่ง identity | ใช้ identity-free labels จาก geometry/occupancy state; ห้ามส่งภาพหรือข้อมูลระบุตัวบุคคล |
| AI HOME | H02 | ส่ง device status และ non-sensitive navigation alerts | Navigation/safe-hold labels มาจาก simulator geometry/state; collision avoidance ต้อง local |
| AI NOMAD | N01 | ส่ง luggage handling-event sequence และ impact exposure summary | Labels มาจาก rigid-body simulator state, contact events/impulses และ deterministic event rules |
| AI NOMAD | N02 | ส่งเฉพาะ thermal status, fan/power summary และ cooling-degradation alert ที่จำเป็น; ห้ามใช้เครือข่ายภายนอกเป็น real-time thermal safety control | Labels มาจาก deterministic thermal-network simulator states, calibrated thermal/fan/power measurements และ injected cooling faults; แยก simulation กับ physical references |
| AI Global SUV | V01 | รับ/ส่ง road-infrastructure hazard alerts แบบข้อความสั้น | Vehicle perception ใช้ onboard sensors; LoRaWAN เป็นข้อมูลเสริม ไม่ใช่ ADAS safety channel |
| AI Global SUV | V02 | รับ hazard evidence metadata และสถานะความพร้อมของ roadside sensors | Evidence sufficiency labels มาจากกฎล่วงหน้าและ known simulator hazard state |
| Step-Through Scooter | M01 | รับระดับน้ำ/สถานะสถานีตรวจวัดจากจุดตรวจน้ำท่วม | Water-depth reference มาจาก calibrated gauge/simulator; ตรวจอายุข้อมูลและตำแหน่งสถานี |
| Step-Through Scooter | M02 | ส่ง vehicle telemetry summary และสถานะระบบ | Dynamic-state labels มาจาก calibrated vehicle sensors/physics simulator; vehicle control ต้อง local |

### 9.7 Cross-product experimental rules

1. ประเมิน LoRaWAN เฉพาะหัวข้อที่มี use case จริง และรายงาน Packet Delivery Ratio, packet loss, latency, airtime/duty-cycle compliance, energy per message และ stale-message rejection แยกจาก AI task metrics
2. ทดสอบ gateway/network outage, delayed/duplicate/out-of-order packets, clock drift, interference และ missing telemetry; ระบบต้องเข้าสู่ safe local behavior เมื่อข้อมูลเครือข่ายหมดอายุหรือขาดหาย
3. ใช้ LoRaWAN ส่งเฉพาะข้อความ/feature summary/alerts ที่จำเป็น ไม่ส่ง raw video, images หรือ high-rate LiDAR; เลือก radio technology อื่นสำหรับข้อมูลปริมาณสูงตามความเหมาะสม
4. อย่าใช้ LoRaWAN เป็นเส้นทางควบคุม real-time หรือ safety-critical actuator commands สำหรับแขนเก็บเกี่ยว การทรงตัว/เดินของหุ่นยนต์ การหลบคนในบ้าน ADAS การควบคุมรถยนต์/สกูตเตอร์
5. ทำ ablation เปรียบเทียบ local-only, local + LoRaWAN telemetry และ local + delayed/lossy network เพื่อวัดว่าการสื่อสารเพิ่มประโยชน์จริงหรือไม่
6. LoRaWAN hardware, radio modules, gateways, network server และ dependencies ต้องผ่านข้อกำหนดแหล่งกำเนิด/การควบคุมของ PUI89, license/security review และ zero-cost approval ก่อนเลือกใช้ ห้ามถือว่าผ่านเพียงเพราะเป็นมาตรฐานเปิด
7. LoRaWAN integration มีสถานะ PROPOSED เท่านั้น จนกว่าจะมีอุปกรณ์/ชุดทดลองที่ได้รับอนุมัติ การทดสอบจริง และ artifacts ที่ตรวจสอบได้

### 9.8 สถานะรวมของ Automatic Labeling, LoRA และ LoRaWAN

- Automatic Ground-Truth Labeling: DOCUMENTED — PROPOSED สำหรับทั้ง 12 topics; ยังไม่มีหลักฐานว่าผลิต labels หรือ datasets ครบแล้ว
- LoRA/QLoRA: DOCUMENTED — PROPOSED เป็น candidate fine-tuning methods; ยังไม่มีหลักฐานการฝึก adapter
- LoRaWAN: DOCUMENTED — PROPOSED เป็น optional communication layer; ยังไม่มีหลักฐานการเลือกฮาร์ดแวร์ ติดตั้ง gateway หรือทดสอบเครือข่าย
- ทั้งสามส่วนไม่เปลี่ยนข้อห้าม Human Annotation, Manual Correction, Pseudo-labels หรือ AI Prediction as Ground Truth และไม่อนุญาตให้กล่าวอ้าง physical validation หรือ Q1 novelty ก่อนมีหลักฐาน
