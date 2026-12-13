# มาตรฐานคุณภาพงานวิจัย PUI89 สำหรับเป้าหมายวารสาร Q1 v1.0

**ขอบเขต:** ผลิตภัณฑ์ PUI89 ทั้ง 6 รายการ และหัวข้อวิจัยมาตรฐานทั้ง 12 หัวข้อ  
**สถานะ:** กรอบมาตรฐานเพื่อกำกับคุณภาพงานวิจัย ไม่ใช่การรับรองความใหม่ ความถูกต้องทางวิทยาศาสตร์ สถานะ Q1 หรือความพร้อมส่งตีพิมพ์

## 1. หลักการ

Q1 เป็นควอร์ไทล์ของวารสาร ซึ่งขึ้นกับฐานจัดอันดับ สาขาวิชา และปีที่รายงาน ไม่ใช่คุณสมบัติที่รับประกันให้บทความได้ ทุกหัวข้อต้องแสดงช่องว่างงานวิจัยที่ชัดเจน มีสมมติฐานทดสอบได้ และมีหลักฐานรองรับทุกข้อสรุป ห้ามนำแผนงาน ผลจำลอง ผลวัดจริง และหลักฐานที่ตรวจสอบโดยอิสระมาปะปนกัน

## 2. เกณฑ์คุณภาพบังคับ 10 ด้าน

1. **Research Gap:** ทบทวนวรรณกรรมอย่างเป็นระบบ ระบุคำค้น วันที่ค้น และเปรียบเทียบงานใกล้เคียง
2. **Novelty:** ระบุความแตกต่างจากงานเดิมอย่างตรวจสอบได้ ห้ามอ้างความใหม่เพียงเพราะเปลี่ยนโมเดล
3. **คำถามและสมมติฐาน:** กำหนดผลลัพธ์ หน่วยวิเคราะห์ และสมมติฐานที่หักล้างได้ก่อนเปิดชุดทดสอบ
4. **Baselines:** เปรียบเทียบวิธีพื้นฐานและวิธีที่เกี่ยวข้องอย่างเป็นธรรม พร้อมระบุเวอร์ชันและการตั้งค่า
5. **Ablation:** แยกทดสอบคุณค่าของเซนเซอร์ คุณลักษณะ ข้อมูลเวลา เรขาคณิต และองค์ประกอบแต่ละส่วน
6. **Independent Validation:** ตรวจสอบกับข้อมูลอ้างอิงที่วัดหรือจัดทำแยกจากวิธีสร้าง operational labels
7. **Generalization:** ทดสอบกับพื้นที่ สภาพแวดล้อม อุปกรณ์ เส้นทาง ฤดูกาล หรือสภาพอากาศที่ไม่อยู่ในชุดฝึก
8. **Statistics:** รายงาน effect size, confidence interval, การกระจายข้อผิดพลาด และการทดสอบทางสถิติที่เหมาะสม
9. **Efficiency:** รายงาน latency, memory, CPU/GPU, พลังงานเมื่อวัดได้, ขนาดโมเดล และสภาพการทำงานจริง
10. **Reproducibility:** เก็บ protocol, code/config, เวอร์ชัน, seed, provenance, split, logs, metrics และข้อผิดพลาด

## 3. มาตรฐาน Automatic Label ของ PUI89

**ห้าม Human Annotation 100%** ห้ามคนวาดกรอบ/Mask จัดประเภท แก้ label หรือสร้าง label ด้วยสายตา และ **ห้าม Pseudo-labels ทุกชนิด**

อนุญาตแหล่งสร้าง operational labels เพียง 5 ประเภท:

1. ค่าที่วัดโดยตรงจากเซนเซอร์ (Sensor-derived direct measurements)
2. การคำนวณจากเรขาคณิตที่ผ่านการสอบเทียบ (Geometry-based)
3. กฎที่กำหนดแน่นอนและควบคุมเวอร์ชัน (Deterministic rule-based)
4. สมการและข้อจำกัดทางฟิสิกส์ (Physics-based)
5. ข้อมูลอ้างอิงจาก Metadata ที่ตรวจสอบย้อนกลับได้ (Metadata-based traceable records)

หากข้อมูลขาด ขัดแย้ง ไม่ผ่าน calibration หรือมีคุณภาพต่ำ ให้ระบุ **UNKNOWN / ABSTAIN** ห้ามเดา ทุก label ต้องบันทึกแหล่งข้อมูล ประเภทวิธี เวอร์ชันกฎ/สูตร เวลา สถานะ calibration และ uncertainty ตามความเหมาะสม

ต้องแยก operational labels ออกจาก independent evaluation references อย่างชัดเจน วิธีหรือเซนเซอร์ที่ใช้สร้าง label จะนำมาเป็นหลักฐานอิสระเพื่อยืนยันตัวเองไม่ได้ ห้ามนำผลทำนายจาก test set กลับไปสร้าง label เพื่อประเมินตัวเอง และห้ามถือว่าแหล่งใดเป็น ground truth โดยอัตโนมัติ

## 4. แนวทางความแตกต่างและการประเมินทั้ง 12 หัวข้อ

| หัวข้อ | สิ่งที่ต้องพิสูจน์ | การประเมินหลัก |
|---|---|---|
| C01 มะพร้าว: จำแนกระยะจากรูปลักษณ์และเวลา | จำแนก appearance-stage พร้อม temporal consistency และ UNKNOWN; ไม่อ้างยืนยัน biological maturity หากไม่มีหลักฐานอิสระ | ผลแยกตามระยะ ความทนต่อแสง/ฤดูกาล/พื้นที่ ความเสถียรตามเวลา และ abstention |
| C02 มะพร้าว: ตรวจจับ ระยะ และตำแหน่งเป้าหมาย | localization เชิงพื้นที่พร้อม uncertainty ภายใต้ข้อจำกัดสวนและระยะแขนกล | 2D/3D error, range error, calibration, occlusion และ reachability |
| S01 Sentinel: การรับรู้พื้นผิวและ traversability | ประเมินความผ่านได้พร้อม uncertainty โดยไม่ตีความคะแนนโมเดลเป็นหลักฐานความปลอดภัย | ผลแยกตามพื้นผิว false-safe, abstention, generalization และ ablation |
| S02 Sentinel: คาดการณ์เสียสมดุลและการฟื้นตัว | สัญญาณเตือนล่วงหน้าและการประเมินสถานะ recovery/safe-stop | lead time, stability margin, false alarm และ missed event |
| H01 AI HOME: การรับรู้แบบไม่ระบุตัวตน | เข้าใจ occupancy/สภาพแวดล้อมโดยลดข้อมูลที่ระบุตัวบุคคล | privacy leakage, data minimization, modality ablation; ไม่ทำ face ID |
| H02 AI HOME: นำทางโดยคำนึงถึงมนุษย์ | ประเมินระยะปลอดภัยและตัดสินใจหยุด/รอเมื่อไม่แน่นอน | clearance error, near-miss proxy, safe-hold และ latency |
| N01 AI NOMAD: ปฏิสัมพันธ์ล้อกับพื้นผิว | ประเมิน wheel-terrain interaction และการเคลื่อนที่ปรับตัว | slip/traction error, odometry drift, ผลแยกพื้นผิว และ ablation |
| N02 AI NOMAD: คาดการณ์ mobility failure | คาดการณ์ความเสื่อม/ล้มเหลวพร้อม uncertainty และ abstention | failure lead time, false-safe, calibration และ unseen terrain |
| V01 SUV: temporal world model สำหรับ road hazards | รวมหลักฐานหลายโมดัลตามเวลา พร้อมแสดงที่มา ความขัดแย้ง และ uncertainty | precision/recall, warning lead time, calibration, ablation และ latency |
| V02 SUV: ECHO-Safe | ตัดสินความเพียงพอของหลักฐานและ abstain เมื่อข้อมูลขัดแย้ง | evidence sufficiency, conflict handling, false warning และ missed hazard |
| M01 Scooter: น้ำท่วมและประมาณความลึก | ประเมินระดับน้ำ/ความเสี่ยงพร้อม uncertainty และแหล่งอ้างอิงที่ตรวจสอบได้ | เทียบ gauge หรือค่ารังวัดอิสระ depth error, threshold และ calibration |
| M02 Scooter: action-conditioned hybrid world model | พลวัตที่ขึ้นกับ action พร้อมข้อจำกัดฟิสิกส์ และแยกผลจำลองกับฮาร์ดแวร์ | prediction error ตาม horizon/action, physics violation และ simulation-to-hardware gap |

แนวทางเหล่านี้เป็นสมมติฐานความแตกต่างที่ต้องตรวจสอบกับวรรณกรรมก่อน ห้ามอ้างว่าใหม่แล้วโดยยังไม่เปรียบเทียบงานใกล้เคียง

## 5. การออกแบบการทดลองและป้องกันข้อมูลรั่วไหล

- กำหนดหน่วยอิสระและแบ่งชุดข้อมูลตามต้นไม้/สวน หุ่นยนต์/อุปกรณ์ บ้าน/สถานที่ เส้นทาง รถ ผู้ขับขี่ session กล้อง หรือวัน ตามความเหมาะสม
- ห้ามแบ่งเฟรมวิดีโอที่ติดกันหรือเหตุการณ์เดียวกันข้าม train/test
- แยก train, validation และ sealed test อย่างชัดเจน
- กำหนด primary metrics, thresholds และ hypotheses ก่อนทดสอบชุดสุดท้าย
- รายงาน class imbalance, coverage, abstention, calibration และผลรายกลุ่ม ไม่ใช้ accuracy เพียงค่าเดียว
- รายงานผลลบ ความล้มเหลว ข้อมูลที่ตัดออก และ protocol deviations
- ผลจำลอง/สังเคราะห์ต้องติดป้าย SIMULATED/SYNTHETIC และห้ามอ้างเป็นการทดสอบฮาร์ดแวร์จริง

## 6. สิทธิ์ข้อมูลและทรัพยากร

ข้อมูลที่เข้าถึงได้ฟรีไม่ได้แปลว่าอนุญาตให้ฝึก AI ต้องตรวจ provenance, commercial AI-training/adaptation rights, privacy, redistribution และเงื่อนไขของเจ้าของแหล่งข้อมูลเป็นรายรายการ ใช้ข้อยกเว้นเรื่องแหล่งกำเนิดสื่อและข้อจำกัดเทคโนโลยีที่ไม่ใช่สื่อของ PUI89 แยกจากกัน หากสิทธิ์ไม่ชัดเจนให้ HOLD

ใช้ทรัพยากรไม่มีค่าใช้จ่ายเท่านั้น ห้าม paid API, subscription, cloud GPU, paid service หรือ purchase และห้ามสั่ง GitHub Actions/workflow โดยไม่ได้รับอนุมัติ

## 7. ระดับความพร้อมงานวิจัย

| ระดับ | หลักฐานที่ต้องมี |
|---|---|
| R0 — Gap identified | ค้นวรรณกรรมและเปรียบเทียบงานใกล้เคียงแล้ว แต่ยังไม่ยืนยัน novelty |
| R1 — Method specified | มีสมมติฐาน วิธีสร้าง label, baselines, metrics, split และแผนสถิติ |
| R2 — Pipeline implemented | มีโค้ด/การตั้งค่า automatic-label generator, provenance, tests และ integrity checks |
| R3 — Experiments and independent validation completed | มี run logs, ผล held-out, reference อิสระ, สถิติ, robustness, ablation และ failure analysis |
| R4 — Manuscript ready for submission | หลักฐานครบ ผ่าน independent review และตรวจความเหมาะสมวารสารล่าสุด |

เอกสารอย่างเดียวไม่ทำให้ผ่านระดับที่ต้องอาศัยการรันจริงหรือผู้ตรวจอิสระ ต้องใช้สถานะ PROPOSED / IMPLEMENTED / TESTED / VALIDATED / NOT YET VERIFIED ให้ตรงข้อเท็จจริง

## 8. ชุดเอกสารขั้นต่ำก่อนส่งบทความ

ต้องมี literature search และ gap matrix, novelty statement, hypotheses, data rights/provenance, automatic-label method และ independence statement, protocol/splits, baselines/ablations, metrics/statistical plan, ผลพร้อม uncertainty และ failure analysis, generalization/efficiency, limitations, reproducibility materials, claim-to-evidence matrix และ independent review

## 9. สถานะปัจจุบัน

เอกสารนี้เป็นข้อกำหนดคุณภาพงานวิจัย ไม่ได้หมายความว่าทั้ง 12 หัวข้อผ่าน R3/R4 แล้ว ไม่ได้ยืนยันสิทธิ์ข้อมูล การฝึก การทดสอบ หรือ novelty และไม่รับประกันการตีพิมพ์ Q1 ต้องรายงานหลักฐานจริงแยกเป็นรายหัวข้อ
