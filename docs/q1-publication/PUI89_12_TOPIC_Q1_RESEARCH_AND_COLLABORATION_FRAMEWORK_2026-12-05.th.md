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
- **N01 — Learning Adaptive Wheel–Terrain Interaction for a Compact Four-Wheel Mobile Assistant:** เรียนรู้ปฏิสัมพันธ์ระหว่างล้อกับพื้นเพื่อทำนายการลื่นและแรงยึดเกาะ ต้องมี wheel speed/current, IMU, ภาพ/depth, น้ำหนักบรรทุกและข้อมูลพื้นผิว ประเมิน slip MAE/F1, odometry drift และ route completion
- **N02 — Uncertainty-Aware Traversability and Mobility-Failure Prediction for Four-Wheel Outdoor Robots:** ประเมิน traversability และความเสี่ยงติดขัดก่อนเข้าสู่เส้นทาง ต้องมีข้อมูลหญ้า กรวด ดิน ทางลาด พื้นเปียก/แห้ง และ route metadata ประเมิน traversability F1/AP, false-safe rate, stuck/slip events และ edge latency รักษาสถาปัตยกรรมสี่ล้อ

### 5) PUI89 AI Global SUV — ระบบช่วยผู้ขับขี่
- **V01 — Evidence-Grounded, Uncertainty-Aware Multimodal Temporal World Modeling for Predictive Road-Hazard Intelligence:** รวมข้อมูลถนนตามเวลาเพื่อคาดการณ์อันตรายและแจ้งเตือนผู้ขับขี่ ต้องมีข้อมูลหลายโมดัลที่มีสิทธิ์และแบ่งตามเส้นทาง/การขับ ประเมิน event recall, warning lead time, calibration และ false alerts ต่อชั่วโมง เป็นระบบเตือนเท่านั้น เป้าหมายลุยน้ำ 700 มม. ยังไม่ผ่านการยืนยัน
- **V02 — ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence for Reliable Road-Hazard Warnings:** ให้โมเดลตรวจสอบความสอดคล้อง/ความเพียงพอของหลักฐานก่อนแจ้งเตือน ต้องมีข้อมูลกรณีเซนเซอร์ขัดแย้ง ขาดหาย และฉากกำกวม ประเมิน unsupported-alert rate, missed-event rate, calibration และ abstention coverage ห้ามอ้างความสามารถก่อนทดสอบ

### 6) PUI89 AI Step-Through Scooter — Mild Hybrid น้ำมันเป็นหลัก
- **M01 — Uncertainty-Aware Multimodal Flood-Hazard Perception and Water-Depth Estimation for Rider Risk Assessment:** ตรวจจับอันตรายน้ำท่วมจาก rider-view และประมาณระดับน้ำเมื่อมีค่าที่วัดจริง ต้องเก็บข้อมูลอย่างปลอดภัยและมี ground truth ระดับน้ำ ประเมิน hazard precision/recall, depth MAE/RMSE, warning lead time และ false alerts ห้ามขับเข้าไปในน้ำท่วมอันตราย เป้าหมาย 20 ซม. ยังเป็นข้อเสนอ
- **M02 — Action-Conditioned Hybrid World Models for Predictive Mobility in Two-Wheelers:** ผสานแบบจำลองพลวัตยานยนต์กับ temporal learning เพื่อทำนายสถานะรถสองล้อจากอินพุตผู้ขับขี่และสภาพถนน ต้องมี rider input, speed, IMU และ vehicle-state telemetry ที่สอบเทียบแล้ว ประเมิน state-prediction MAE/RMSE, calibration และ OOD detection ใช้เพื่อแจ้งเตือนเท่านั้น ไม่มีการควบคุมพวงมาลัย คันเร่ง หรือเบรก

## 3. ลำดับการทำงาน

| ผลิตภัณฑ์ | หัวข้อเริ่มต้น | หัวข้อต่อยอด | ข้อมูลสำคัญ |
|---|---|---|---|
| Coconut | C01 ลักษณะภายนอก/ข้อมูลตามเวลา | C02 ตำแหน่ง/ระยะ | ภาพจริง + measured visual features/rules; ไม่ใช้ human annotation หรือ pseudo-labels |
| Sentinel | S01 terrain perception/traversability | S02 สมดุล/ฟื้นตัว | telemetry หุ่นยนต์สี่ขา |
| AI HOME | H01 privacy perception | H02 indoor navigation | ข้อมูลพื้นที่ส่วนกลางที่ผ่านการตรวจ |
| NOMAD | N01 wheel-terrain | N02 traversability | telemetry สี่ล้อและเส้นทาง |
| SUV | V01 temporal hazard | V02 ECHO-Safe | ข้อมูลหลายโมดัลแบ่งตามเส้นทาง |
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
