# PUI89 — ระเบียบวิธีวิจัย 12 หัวข้อ (ฉบับภาษาไทย)
**เวอร์ชัน:** 1.1-TH  
**วันที่:** 17 ธันวาคม 2026  
**ขอบเขต:** ผลิตภัณฑ์ 6 รายการ × หัวข้อวิจัยหลักรายการละ 2 หัวข้อ รวม 12 หัวข้อ  
**แนวทางวิจัย:** เริ่มจากข้อมูลสังเคราะห์ (synthetic-first), ใช้ทรัพยากรฟรีและประมวลผลในเครื่องเป็นหลัก (zero-cost/local-first), และควบคุมความคืบหน้าด้วยหลักฐาน (evidence-gated)

> เอกสารนี้เป็นฉบับภาษาไทยคู่กับ [ระเบียบวิธีฉบับภาษาอังกฤษ](./PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) หากมีความคลาดเคลื่อนด้านความหมาย ให้ตรวจเทียบกับฉบับภาษาอังกฤษและทะเบียนหัวข้อหลักฉบับล่าสุดก่อนดำเนินงาน

## 1. กติกาวิจัยร่วมกัน

### 1.1 นโยบาย Ground Truth
แหล่งกำเนิด Ground Truth อัตโนมัติที่อนุญาต:
- เรขาคณิตของฉากที่สร้างด้วยกระบวนการ (procedural geometry) และทรานส์ฟอร์มของวัตถุที่ทราบค่าแน่นอน
- สถานะจากเครื่องจำลอง สมการฟิสิกส์ และกฎเหตุการณ์แบบกำหนดแน่นอน (deterministic rules)
- ค่าพารามิเตอร์กล้องภายใน/ภายนอก (intrinsics/extrinsics), depth buffer และแบบจำลองเซนเซอร์สังเคราะห์ที่ผ่านการสอบเทียบ
- ค่าที่วัดจากเซนเซอร์ เฉพาะกรณีที่นิยามการวัดได้อย่างเป็นอิสระและเก็บหลักฐานแหล่งที่มา/การสอบเทียบไว้
- การสกัดคุณลักษณะและเกณฑ์ตัดสินแบบ deterministic สำหรับป้ายกำกับเชิงปฏิบัติการที่นิยามไว้อย่างชัดเจน

สิ่งที่ไม่อนุญาต:
- การติดป้ายกำกับโดยมนุษย์หรือการแก้ไขป้ายกำกับด้วยมือ
- Pseudo-labels หรือผลทำนายจากโมเดลที่นำมาใช้เสมือนเป็น Ground Truth
- การอนุมานความแก่/ความสุกทางชีวภาพ คุณภาพภายใน พันธุ์ หรือความพร้อมเก็บเกี่ยวจากรูปลักษณ์ภายนอก
- การแปลงสถานะที่ไม่ทราบหรือสังเกตไม่ได้ให้เป็นป้ายกำกับเชิงลบ ให้ใช้ `UNKNOWN` หรือไม่นำมาคำนวณตัวชี้วัดที่เกี่ยวข้อง พร้อมรายงานจำนวนที่ตัดออก

ข้อมูลที่สร้างแต่ละรายการต้องเก็บ: รหัสฉาก/ลำดับข้อมูลต้นทาง, seed, เวอร์ชันตัวสร้าง, เวลา, กรอบพิกัด, หน่วย, แหล่งที่มาของ label, เวอร์ชันสูตร/กฎ, สถานะ known/unknown, metadata ของเซนเซอร์/การตั้งค่า และ SHA-256 ต้องแยก Synthetic GT ออกจาก Ground Truth ที่วัดจากอุปกรณ์จริงอย่างชัดเจน

### 1.2 การออกแบบการทดลอง
- แบ่งชุดข้อมูลตามฉาก ต้นไม้ ผังภูมิประเทศ เส้นทาง seed สภาพแวดล้อม หรือ episode ของเครื่องจำลอง ไม่แบ่งจากเฟรมที่อยู่ติดกันแบบสุ่ม เพื่อป้องกัน data leakage
- ล็อกชุดทดสอบไว้ และรายงานตัวอย่างที่ตัดออกกับเป้าหมายที่เป็น UNKNOWN ทั้งหมด
- เปรียบเทียบ baseline แบบ deterministic/คลาสสิกที่เรียบง่ายก่อนโมเดล neural network ขนาดใหญ่
- ใช้หลาย seed และรายงานค่าเฉลี่ย การกระจาย และช่วงความเชื่อมั่นเมื่อขนาดตัวอย่างเอื้ออำนวย
- รายงานผลแยกตามเงื่อนไข ไม่ใช่เฉพาะคะแนนรวม เช่น แสง การบดบัง สภาพอากาศ ภูมิประเทศ น้ำหนักบรรทุก การขาดหายของเซนเซอร์ ระยะ และความเร็ว
- มีการทดสอบ counterfactual และ out-of-distribution (OOD)
- รายงาน coverage/abstention ควบคู่กับ accuracy ห้ามซ่อนกรณียากที่ระบบเลือกไม่ตอบ
- กำหนดเกณฑ์ยอมรับก่อนประเมินชุดทดสอบสุดท้าย ห้ามปรับ threshold ด้วยชุดทดสอบที่ล็อกไว้
- ชื่อโมเดลในเอกสารเป็นเพียงตัวเลือกสำหรับศึกษา ไม่ใช่ dependency ที่อนุมัติแล้วหรือหลักฐานว่าเหมาะสม ต้องตรวจสอบ license สิทธิ์เชิงพาณิชย์ เงื่อนไขการฝึก/ปรับแต่ง AI แหล่งที่มา แหล่งกำเนิด/ผู้ควบคุม และข้อกำหนดฮาร์ดแวร์ก่อนใช้
- ห้ามพึ่งพา paid API, paid cloud/GPU, บริการเสียเงิน การซื้อ หรือ Kaggle ให้เริ่มจาก Python/OpenCV/scikit-learn แบบ deterministic และการจำลองในเครื่องก่อน

### 1.3 การแก้ไขรหัสหัวข้อและแหล่งอ้างอิงหลัก
การจับคู่หัวข้อหลักที่เป็นมาตรฐานคือผลิตภัณฑ์ละ 2 หัวข้อ รวม 12 หัวข้อ สำหรับ AI NOMAD หัวข้อที่ใช้งานอยู่คือ **N01 — การสร้างลำดับเหตุการณ์การจัดการสัมภาระกลับคืนจากข้อมูลเซนเซอร์หลายรูปแบบ** และ **retired topic — การรับรู้สภาพแวดล้อมการเดินทางโดยคำนึงถึงบริบทและคุ้มครองความเป็นส่วนตัว** นิยามเดิมเกี่ยวกับปฏิสัมพันธ์ล้อกับพื้นผิว การประเมินความสามารถในการผ่านภูมิประเทศ และความล้มเหลวในการเคลื่อนที่ที่เคยอยู่ใต้ N01 ให้ถือเป็นขอบเขตเดิมที่ยกเลิกแล้ว (deprecated legacy scope) ห้ามใช้เลือกชุดข้อมูล Ground Truth โมเดล ตัวชี้วัด หรือบทความของ AI NOMAD การแก้ไขนี้เปลี่ยนเฉพาะอัตลักษณ์/ขอบเขตหัวข้อ ไม่ได้หมายความว่ามีการพัฒนา ฝึก ทดสอบ ตรวจสอบความใหม่ หรือยืนยันผลแล้ว โปรดอ้างอิง `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` เป็นแหล่งข้อมูลหลักระดับพอร์ตโฟลิโอ

### 1.4 สถานะหลักฐาน
`PROPOSED → DISCOVERED → SCREENED → RIGHTS_APPROVED → IMPLEMENTED → TRAINED → TESTED → VALIDATED`

วิธีการในเอกสารนี้เป็นแผนวิจัย ไม่ใช่หลักฐานว่าโค้ด การฝึก การทดสอบ หรือการตรวจสอบความถูกต้องเสร็จสิ้นแล้ว ห้ามเลื่อนสถานะหากไม่มี log, hash, artifact และคำสั่งที่ทำซ้ำได้

---

## 2. Coconut Harvest AI

### C01 — การจำแนกกลุ่มรูปลักษณ์ภายนอกของมะพร้าวโดยอัตโนมัติภายใต้ความแปรผันของภาพ
**คำถามวิจัย:** ตัวบ่งชี้รูปลักษณ์ภายนอกและหลักฐานเชิงเวลาที่คำนวณแบบ deterministic สามารถจัดมะพร้าวเป็น 4 กลุ่มรูปลักษณ์ที่กำหนดไว้อย่างชัดเจนได้สม่ำเสมอหรือไม่ เมื่อสภาพการถ่ายภาพเปลี่ยนแปลง?

**ขอบเขต:** ทั้ง 4 กลุ่มอธิบายเฉพาะรูปลักษณ์ภายนอกที่สังเกตได้ ห้ามอ้างว่าเป็นระดับความแก่ทางชีวภาพ คุณภาพภายใน พันธุ์ ความพร้อมเก็บเกี่ยว หรือการตัดสินใจเก็บเกี่ยวที่ปลอดภัย

**วิธีการ**
1. นิยามกลุ่มรูปลักษณ์เชิงปฏิบัติการ 4 กลุ่มด้วยคุณลักษณะสังเคราะห์ที่วัดได้ เช่น ช่วงสี พื้นผิว และรูปแบบที่มองเห็น พร้อมบันทึกเวอร์ชันกฎและช่วงพารามิเตอร์
2. สร้างวัตถุคล้ายมะพร้าวแบบ procedural โดยควบคุมสี ความหยาบ/พื้นผิว แสงสะท้อน เงา ฉากหลัง มุมกล้อง ระยะ ความเบลอ และการบดบัง รวมถึงลำดับภาพที่รูปลักษณ์เปลี่ยนอย่างค่อยเป็นค่อยไปหรือฉับพลัน
3. สร้าง label จากพารามิเตอร์วัสดุที่ตัวสร้างทราบและเกณฑ์ HSV/สถิติสี/GLCM แบบ deterministic กรณีใกล้เส้นแบ่งที่กำกวมให้เป็น `UNKNOWN`
4. สกัดคุณลักษณะ HSV histogram, colour moments, GLCM contrast/homogeneity/energy/correlation และสถิติพื้นผิวที่มีคำอธิบายชัดเจน
5. ตั้ง baseline ด้วยตัวจำแนกตามกฎ, SVM และ Random Forest
6. ศึกษา DINOv2 embeddings และ CNN/ResNet ขนาดเล็กหลังตรวจ license และทรัพยากรประมวลผลในเครื่องเท่านั้น เริ่มจาก freeze encoder และเปรียบเทียบ linear probe กับ fine-tuning แบบจำกัดเมื่อได้รับอนุญาต
7. สร้างตัวบ่งชี้เชิงเวลาต่อ track/sequence เปรียบเทียบการทำนายรายเฟรมกับ temporal smoothing, TCN และ LSTM/GRU ตามทรัพยากรที่มี
8. ปรับเทียบความเชื่อมั่นจาก validation split และ abstain เมื่อความเชื่อมั่นต่ำ รูปลักษณ์อยู่นอกช่วง หรือข้อมูลขัดแย้งกัน

**Ground Truth อัตโนมัติ:** พารามิเตอร์วัสดุ/รูปลักษณ์และ mapping ไปยังคลาสแบบ deterministic; HSV/texture descriptors จากภาพที่ render ด้วยโค้ดระบุเวอร์ชัน; สถานะรูปลักษณ์ตามเวลาจากตัวสร้าง ห้ามใช้ผลโมเดลสร้างหรือซ่อม label

**โมเดลที่ศึกษาได้:** HSV/GLCM, SVM, Random Forest, CNN/ResNet, DINOv2 embeddings, TCN, LSTM/GRU และ temperature scaling/isotonic calibration เมื่อปริมาณข้อมูลรองรับ

**การประเมิน:** Macro-F1, precision/recall รายคลาส, confusion matrix, ความสอดคล้องของกลุ่มเมื่อมองวัตถุเดียวกันหลายมุม, จำนวนการเปลี่ยนคลาสที่ไม่มีเหตุผลต่อ sequence, ความทนทานต่อแสง เงา มุม ระยะ blur และ occlusion, calibration error/Brier score, coverage/selective risk/abstention rate และรายงานช่องว่าง synthetic-to-real แยกต่างหาก ความสำเร็จบนข้อมูลสังเคราะห์ไม่ใช่การยืนยันผลทางกายภาพ

**Ablation:** handcrafted เทียบ embedding; RGB เทียบ HSV; มี/ไม่มี texture; รายเฟรมเทียบ temporal; ภาพปกติเทียบการเพิ่มความแปรผันของแสง; มี/ไม่มี abstention

**ความเสี่ยง/การควบคุม:** รูปลักษณ์สังเคราะห์อาจไม่ครอบคลุมความหลากหลายของมะพร้าวจริง ห้ามเรียกกลุ่มเหล่านี้ว่าระยะความแก่ ชุดทดสอบต้องกันชุดพารามิเตอร์และอัตลักษณ์วัตถุที่ไม่เคยเห็น หากเส้นแบ่งคลาสนิยามไม่ได้โดยไม่ใช้ความเห็นเชิงอัตวิสัย ให้กำหนดเป็น UNKNOWN และทบทวนคำถามวิจัย

### C02 — การระบุตำแหน่งมะพร้าวสามมิติและการสร้างเรขาคณิตกลับคืนโดยคำนึงถึงการบดบัง
**คำถามวิจัย:** การรับรู้ที่มีเรขาคณิตเป็นตัวกำกับสามารถระบุตำแหน่งเป้าหมายมะพร้าวที่มองเห็นใน 3 มิติ พร้อมวัดความไม่แน่นอนของระยะ/ตำแหน่งในฉากสวนได้หรือไม่?

**วิธีการ**
1. สร้างฉากสวน 3 มิติแบบ procedural มีลำต้น ใบ กิ่ง ทะลายมะพร้าว ฉากหลัง ตำแหน่งกล้อง และระดับการบดบังที่ควบคุมได้
2. render RGB, depth, instance masks, 2D boxes, จุดศูนย์กลางวัตถุ 3D, จุดพื้นผิวที่มองเห็น และระยะกล้องถึงเป้าหมายจากสถานะฉากเดียวกัน
3. สร้าง label โดยฉายเรขาคณิต 3D ที่ทราบค่าผ่าน camera intrinsics/extrinsics ที่ทราบ กำหนดกฎ visibility สำหรับเป้าหมายที่ถูกบดบังทั้งหมดหรือถูกตัดขอบภาพ
4. ตั้ง baseline เรขาคณิตคลาสสิกและ detector อย่างง่าย
5. ศึกษา DETR/D-FINE สำหรับ detection, SAM 2.1 สำหรับข้อเสนอ mask/segmentation เสริม และ DINOv2 embeddings
6. เปรียบเทียบ RGB-D localization กับตัวเลือก depth จาก RGB เช่น Depth Pro/DPT โดย depth จาก RGB เป็นค่าประมาณ ไม่ใช่ Ground Truth
7. สำหรับหลายมุมมอง ใช้ camera poses ที่สอบเทียบแล้ว การคำนวณ triangulation/point-cloud registration และพิกัดฉากที่ทราบ
8. ส่งผ่านความไม่แน่นอนจาก detection, depth และ calibration พร้อมทดสอบ error ตามระยะและความไวต่อ occlusion

**Ground Truth อัตโนมัติ:** เรขาคณิต/ทรานส์ฟอร์ม 3D, camera calibration, z-buffer/depth buffer, boxes/masks ที่ฉายแล้ว, ระยะสังเคราะห์ที่แน่นอน และ coordinate transforms ต้องเก็บหน่วยและกรอบพิกัด (กล้อง ฐานหุ่นยนต์ โลก)

**โมเดลที่ศึกษาได้:** DETR/D-FINE, SAM 2.1, DINOv2, Depth Pro/DPT, OpenCV calibration, point-cloud และ multi-view geometry

**การประเมิน:** Detection AP ที่ IoU threshold ระบุไว้และแยกตามระยะ/occlusion; range MAE/RMSE; error ของจุดศูนย์กลาง/pose 3D พร้อมหน่วยและกรอบพิกัด; 2D box/mask IoU; uncertainty calibration, interval coverage และ error เทียบ confidence; runtime/memory บนอุปกรณ์ที่ระบุ; แยกเป้าหมายที่มองเห็นจากเป้าหมายที่ถูกบังทั้งหมดหรือเป็น UNKNOWN

**Ablation:** RGB เทียบ RGB-D; มุมเดียวเทียบหลายมุม; detector อย่างเดียวเทียบ detector+geometry; depth ทำนายเทียบ depth สังเคราะห์ที่วัดได้; perturbation ของ calibration; stress test ด้าน occlusion/แสง

**ความเสี่ยง/การควบคุม:** การระบุตำแหน่งเป้าหมายไม่ได้แปลว่าปลอดภัยต่อการเก็บเกี่ยว การเอื้อมถึง การชนกิ่ง พลวัตแขน และขีดจำกัดแรงเป็นงานวิศวกรรม/ความปลอดภัยแยกต่างหาก ห้ามอ้างการเก็บเกี่ยวจริงหากไม่มีหลักฐานจากฮาร์ดแวร์ภายใต้การควบคุม

---

## 3. PUI89 Sentinel — หุ่นยนต์สี่ขา

### S01 — การประเมินความสามารถในการเคลื่อนผ่านภูมิประเทศตามคุณลักษณะหุ่นยนต์พร้อมประมาณความไม่แน่นอน
**คำถามวิจัย:** คุณลักษณะภาพและเรขาคณิตของพื้นผิวสามารถประเมินประเภทภูมิประเทศและความสามารถในการเคลื่อนผ่านสำหรับหุ่นยนต์รุ่นที่กำหนด พร้อมระบุพื้นที่ที่ไม่แน่นอนหรือไม่ควรอนุมานได้หรือไม่?

**วิธีการ**
1. สร้างพื้นแข็ง ดิน หญ้า กรวด หิน ทางลาด ขั้น ช่องว่าง และพื้นผิวผสมแบบ procedural โดยเปลี่ยนสเกล แรงเสียดทาน compliance ความชื้น และสิ่งกีดขวางอย่างเป็นอิสระ
2. จำลอง RGB, depth, LiDAR และ IMU ที่ซิงโครไนซ์ พร้อม noise, dropout, extrinsics และ timestamps ที่บันทึกไว้
3. สร้าง geometry maps และ label จากฟิสิกส์ ได้แก่ ความชันเฉพาะจุด ความขรุขระ ความสูงขั้น ระยะหลบสิ่งกีดขวาง พื้นที่รองรับ และ traversability ตาม footprint ของหุ่นยนต์
4. นิยาม traversability ตามเรขาคณิต ขอบเขต gait และข้อจำกัดทางกายภาพของหุ่นยนต์รุ่นนั้น ห้ามเรียกพื้นผิวใดว่าปลอดภัยสำหรับทุกหุ่นยนต์
5. เปรียบเทียบ geometry/physics baseline, handcrafted features และ classical classifiers ก่อนศึกษา DINOv2, DETR/D-FINE หรือ SAM 2.1
6. สอบเทียบเซนเซอร์และซิงโครไนซ์เวลาก่อน fusion เก็บ flag ของเซนเซอร์ที่ขาด ห้าม interpolate ข้อมูลเสียโดยไม่แจ้ง
7. เปรียบเทียบ early/late fusion และ temporal aggregation ให้ผล safe/risky/unknown พร้อม uncertainty ที่ปรับเทียบแล้ว
8. ทดสอบ distribution shift ของพื้นผิว ความชัน noise แสง และ configuration ของหุ่นยนต์

**Ground Truth อัตโนมัติ:** ground mesh/height map, local plane fits, slope, roughness, obstacle clearance, simulated contact/support และข้อจำกัดฟิสิกส์ ต้องบันทึก footprint สมมติฐาน center of mass และ gait/configuration ที่ใช้คำนวณ

**โมเดลที่ศึกษาได้:** geometry/physics rules, DINOv2, DETR/D-FINE, SAM 2.1, point-cloud processing, sensor fusion, TCN/temporal models

**การประเมิน:** Terrain macro-F1; traversability AUROC/AUPRC และ metrics รายคลาส; false-safe rate (กรณีไม่ปลอดภัยแต่ถูกระบุว่าปลอดภัย) เป็นตัวชี้วัดสำคัญแยกต่างหาก; calibration error และ UNKNOWN/abstention coverage; ความทนทานตาม terrain/slope/friction/moisture/sensor fault; latency และ memory แบบ end-to-end บนอุปกรณ์เป้าหมาย

**Ablation:** RGB/depth/LiDAR; เซนเซอร์เดี่ยวเทียบ fusion; geometry-only เทียบ learned; มี/ไม่มี IMU; extrinsics ปกติเทียบ perturbation; เซนเซอร์ปกติเทียบเสื่อมสภาพ

**ความเสี่ยง/การควบคุม:** Traversability ขึ้นกับตัวหุ่นยนต์และ gait ป้ายกำกับฟิสิกส์สังเคราะห์มีความน่าเชื่อถือเท่ากับสมมติฐานของ simulator เท่านั้น การทดสอบภูมิประเทศจริงต้องแยกต่างหาก

### S02 — การแยกแรงสั่นสะเทือนจากภูมิประเทศออกจากความผิดปกติของหุ่นยนต์ด้วยฟิสิกส์
**คำถามวิจัย:** สัญญาณที่ซิงโครไนซ์จากตัวหุ่นยนต์ IMU ข้อต่อ และจุดสัมผัส สามารถแยกแรงสั่นจากภูมิประเทศออกจากความผิดปกติของหุ่นยนต์/ระบบ ภายใต้การเปลี่ยนพื้นผิว gait น้ำหนักบรรทุก และสภาพเซนเซอร์ได้หรือไม่?

**สมมติฐาน:** โมเดลเชิงเวลาที่ใช้ข้อมูลฟิสิกส์และเงื่อนไขการกระตุ้นจากพื้นผิว/จุดสัมผัส จะลดสัญญาณเตือนความผิดปกติของหุ่นยนต์ที่ผิดพลาด และเพิ่มการตรวจจับ fault ที่ฉีดเข้าไป เมื่อเทียบกับ threshold จากแรงสั่นอย่างเดียวและ baseline ที่ไม่คำนึงถึงพื้นผิว ภายใต้งบ false alarm ที่กำหนดล่วงหน้า

**วิธีการ**
1. จำลองการทำงานปกติของหุ่นยนต์สี่ขาในโปรไฟล์พื้นผิว gait ความเร็ว payload และ contact ที่ควบคุมได้
2. บันทึก IMU, body motion, joint position/velocity/torque, foot contact/force, โปรไฟล์พื้นผิว และสถานะ fault ของ simulator แบบซิงโครไนซ์
3. สร้าง event labels แบบ deterministic แยกแรงกระตุ้นจากพื้นผิวภายนอก การตอบสนองปกติของหุ่นยนต์ ความผิดปกติที่ฉีดเข้าไป sensor fault และ UNKNOWN
4. ฉีด fault ที่มีขอบเขต เช่น actuator degradation, joint friction/torque change, parameter shift คล้ายการหลวม และ sensor bias/dropout โดยแยกพารามิเตอร์ fault ออกจากการเปลี่ยนพื้นผิว
5. ตั้ง baseline จาก vibration threshold, spectral features และ physics residual ก่อน TCN/LSTM/GRU หรือ hybrid model
6. เปรียบเทียบ residual ที่มีเงื่อนไขพื้นผิวกับ anomaly detection ที่ไม่ใช้เงื่อนไข เก็บ timestamp และ sensor calibration metadata
7. แบ่งชุดตาม terrain layout, gait, payload และ episode พร้อมกัน combination บางส่วนไว้ทดสอบ OOD
8. ประเมิน source attribution, fault detection และเวลาเริ่ม anomaly แยกกัน ห้ามอ้างวินิจฉัยความเสียหายจริงหรือกู้คืนอัตโนมัติได้

**Ground Truth อัตโนมัติ:** การกระตุ้นจาก terrain/contact, body/joint dynamics, actuator/system parameters, ตารางเวลาฉีด fault และ sensor fault พร้อมกฎ deterministic ที่แยก terrain event, robot anomaly, sensor fault และ UNKNOWN ผลทำนาย AI ไม่ใช่ label

**โมเดลที่ศึกษาได้:** vibration/spectral thresholds, physics residuals, Random Forest/XGBoost, TCN/temporal CNN, LSTM/GRU และ hybrid physics-plus-temporal residual models

**การประเมิน:** precision/recall/F1/PR-AUC ของ anomaly; source-attribution macro-F1 ระหว่าง terrain/robot/sensor; onset delay และ warning lead-time; false alarms ต่อชั่วโมงจำลอง; physics/dynamics residual ในสภาวะปกติ; calibration, UNKNOWN coverage, risk-coverage; generalization ไปยัง terrain/gait/payload/fault ที่กันไว้

**Ablation:** IMU-only เทียบ IMU+joint เทียบ telemetry จุดสัมผัสทั้งหมด; threshold เทียบ physics residual เทียบ learned temporal; มี/ไม่มี terrain conditioning; stream ปกติเทียบ sensor fault; gait/payload ที่เห็นแล้วเทียบชุดที่กันไว้

**ความเสี่ยง/การควบคุม:** fault ที่ฉีดใน simulator อาจไม่แทนลักษณะความเสียหายจริง แรงกระตุ้นจากพื้นผิวและ fault อาจเกิดพร้อมกัน ให้เก็บ multi-cause/UNKNOWN แทนการบังคับเลือกสาเหตุเดียว ห้ามอ้างวินิจฉัยทางกายภาพหรือรับรองความปลอดภัยจาก simulation อย่างเดียว

---

## 4. AI HOME

### H01 — การประเมินการมีคนอยู่ในพื้นที่โดยไม่ระบุตัวตนและคุ้มครองความเป็นส่วนตัว
**คำถามวิจัย:** หุ่นยนต์ภายในบ้านสามารถรับรู้การมีคนอยู่และสิ่งกีดขวาง โดยไม่สร้างหรือเก็บ representation ที่ใช้ระบุตัวบุคคลได้หรือไม่?

**วิธีการ**
1. สร้างฉากภายในบ้าน เช่น ห้อง โถง ประตู เฟอร์นิเจอร์ agent รูปร่างคล้ายคน อุปกรณ์ช่วยเคลื่อนไหว สัตว์เลี้ยงเมื่อเกี่ยวข้อง การบดบัง และแสงหลายสภาพ
2. ส่งออกเรขาคณิตวัตถุ occupancy grid ตำแหน่ง/ความเร็ว agent obstacle masks และสถานะ occlusion จาก simulator
3. ฝึก/ประเมินเฉพาะ occupancy และ obstacle outputs ที่จำเป็น ตัด face recognition, identity classification, demographic inference และ re-identification ออก
4. เปรียบเทียบ geometry/occupancy baselines กับ DETR/D-FINE detection และ SAM 2.1 segmentation
5. ศึกษา ByteTrack เฉพาะ track ID นิรนามอายุสั้นที่จำเป็นต่อการหลบชน รีเซ็ต ID เมื่อจบ session และห้ามเชื่อมโยงข้าม session
6. ประเมิน privacy transformations และการประมวลผลบนอุปกรณ์ ลดการเก็บ raw frames เลือกใช้ transient features และ occupancy maps
7. ทดสอบ occlusion คนหลายคน แสงน้อย พื้นผิวสะท้อน และ sensor failure
8. กำหนดการเก็บรักษาข้อมูล การเข้าถึง การ pause/cover และ local-only processing ก่อนติดตั้งจริงในบ้าน

**Ground Truth อัตโนมัติ:** เรขาคณิตวัตถุ occupancy cells ตำแหน่ง agent obstacle geometry visibility/occlusion และ track continuity ชั่วคราวจาก simulator identity เพื่อการประเมินเท่านั้น ห้ามส่ง persistent identity labels ให้โมเดล

**โมเดลที่ศึกษาได้:** DETR/D-FINE, SAM 2.1, DINOv2, ByteTrack สำหรับ anonymous tracking ภายใน episode และ MediaPipe เฉพาะงาน geometry ที่ไม่ระบุตัวตนและเหมาะกับอุปกรณ์เบา

**การประเมิน:** occupancy precision/recall/IoU; obstacle recall และ false-obstacle rate; track continuity/ID switches ภายใน episode เดียว; privacy leakage audit (ไม่มี identity output/head, face embeddings, persistent identifiers หรือ cross-session linkage); ทดสอบ retention/deletion ของ raw data; latency, memory และ offline operation

**Ablation:** occupancy-only เทียบ detection+tracking; raw เทียบ privacy-minimized input; มี/ไม่มี temporal tracking; stress test แสงและ occlusion

**ความเสี่ยง/การควบคุม:** detector อาจเรียนรู้คุณลักษณะที่สื่อถึงตัวตนโดยไม่ใช้ identity label ต้องตรวจ outputs, logs และ storage การทดสอบ privacy ด้วยข้อมูลสังเคราะห์ไม่ใช่หลักฐานการปฏิบัติตามกฎหมาย/ความเป็นส่วนตัวในบ้านจริง ต้องมี consent และ legal/privacy review ก่อนเก็บข้อมูล

### H02 — การตรวจจับอันตรายในบ้านหลายเซนเซอร์ที่รับรู้ความผิดพลาดของเซนเซอร์และประเมินความเพียงพอของหลักฐาน
**คำถามวิจัย:** ระบบติดตามบ้านหลายรูปแบบสามารถแยกอันตรายที่มีหลักฐานรองรับ ไม่มีอันตรายที่มีหลักฐานรองรับ และหลักฐานไม่เพียงพอ พร้อมตรวจพบ sensor faults และหลักฐานขัดแย้งได้หรือไม่?

**สมมติฐาน:** วิธี evidence fusion ที่รับรู้ fault จะลดการแจ้งเตือนอันตรายที่ไม่มีหลักฐานรองรับเมื่อเทียบกับ score-level fusion ทั่วไป โดยรักษา missed-hazard rate ให้ต่ำกว่าขอบเขตที่กำหนดล่วงหน้า ภายใต้ dropout, delay, drift และข้อมูลขัดแย้ง

**วิธีการ**
1. สร้างสถานการณ์อันตรายในบ้านที่ควบคุมได้ เช่น proxy ควัน/ความร้อน น้ำรั่ว ความชื้น/อุณหภูมิผิดปกติ ความผิดปกติของโหลดไฟฟ้า สถานะประตู/หน้าต่าง และเหตุการณ์ระยะใกล้ โดยถือเป็นสัญญาณวิจัยจำลอง ไม่ใช่อุปกรณ์ตรวจจับที่ได้รับการรับรอง
2. ส่งออกสถานะแหล่งกำเนิดทางกายภาพ การตอบสนองเซนเซอร์ เรขาคณิตห้อง/ทรัพย์สิน และลำดับเหตุการณ์ตามเวลา
3. นิยามสถานะอันตรายและเหตุการณ์นำด้วยกฎ deterministic สร้าง sensor-fault labels แยกสำหรับช่องสัญญาณหาย ล่าช้า ค้าง drift มี noise และขัดแย้ง
4. ตั้ง baseline threshold รายเซนเซอร์และ rule/score fusion อย่างง่าย
5. สร้างชั้นประเมินความเพียงพอของหลักฐาน โดยมี 3 ผลลัพธ์: `HAZARD_SUPPORTED`, `NO_HAZARD_SUPPORTED`, `INSUFFICIENT_EVIDENCE`
6. เปรียบเทียบ early/late fusion และ temporal models หลังตรวจ timestamp หน่วย และ calibration แล้วเท่านั้น
7. ฉีด counterfactual lookalikes และ fault พร้อมกันผังห้อง ชุดเหตุการณ์ และ configuration ของเซนเซอร์บางส่วนไว้ทดสอบ
8. แยกคำแนะนำแจ้งเตือนออกจากการตอบสนองฉุกเฉินหรือการควบคุมระบบไฟฟ้า/ก๊าซ

**Ground Truth อัตโนมัติ:** สถานะแหล่งกำเนิด hazard/event, ความเข้มของแหล่งกำเนิด, sensor response models, เวลาเหตุการณ์, ตาราง fault ที่ฉีด และ evidence rules แบบ deterministic ที่ระบุเวอร์ชัน สถานะอันตรายที่ไม่ทราบหรือสังเกตไม่ได้ต้องคงเป็น UNKNOWN

**โมเดลที่ศึกษาได้:** deterministic sensor thresholds, Bayesian/rule fusion, Random Forest/XGBoost, TCN/LSTM, calibrated multimodal fusion และ fault-detection/abstention layer

**การประเมิน:** hazard precision/recall/macro-F1/PR-AUC แยกประเภท; missed-hazard rate และ unsupported-alert rate รายงานคู่กัน; warning lead time; sensor-fault recall และ macro-F1 ราย fault; ความแม่นยำของผลตัดสิน 3 ทางและ insufficient-evidence coverage; ECE/Brier และ risk-coverage ภายใต้ fault; ความทนทานต่อผังห้อง ความเข้มต้นกำเนิด ชุดเซนเซอร์ และ fault pattern ที่ไม่เคยเห็น

**Ablation:** เซนเซอร์เดี่ยวเทียบ fusion; score fusion ปกติเทียบ fault-aware fusion; มี/ไม่มี evidence-sufficiency gate; คะแนน calibrated เทียบ uncalibrated; เซนเซอร์ปกติเทียบ faulty

**ความเสี่ยง/การควบคุม:** sensor response สังเคราะห์เป็นสมมติฐาน ไม่ใช่พฤติกรรมของอุปกรณ์ตรวจจับที่ได้รับการรับรอง ระบบนี้ห้ามใช้แทนอุปกรณ์ตรวจจับควัน ไฟ ก๊าซ ไฟฟ้า หรือน้ำ ต้องรายงาน false negatives และ unsupported alerts แยกกัน ห้ามซ่อนตัวชี้วัดหนึ่งเพื่อทำให้อีกตัวดูดีขึ้น

---

## 5. AI NOMAD

### N01 — การสร้างลำดับเหตุการณ์การจัดการสัมภาระกลับคืนจากข้อมูลเซนเซอร์หลายรูปแบบ
**คำถามวิจัย:** ข้อมูล inertial และ telemetry การจัดการสัมภาระที่จัดแนวตามเวลา สามารถสร้างเหตุการณ์การจัดการสัมภาระกลับคืนและวัดการรับแรงกระแทกได้หรือไม่ ภายใต้ทิศทาง น้ำหนักบรรทุก และการขนส่งต่างกัน โดยไม่ถือว่าแรงกระแทกเป็นหลักฐานว่าสัมภาระเสียหาย?

**วิธีการ**
1. สร้างแบบจำลองสัมภาระ rigid-body แบบ procedural โดยระบุขนาด มวลและการกระจายมวล payload ชุดล้อ/จุดสัมผัส และตำแหน่งติดตั้งเซนเซอร์
2. จำลองลำดับการจัดการที่ควบคุมได้ เช่น กลิ้ง ยก วาง เอียง เหตุการณ์สัมผัสคล้ายตก การสั่น การวางซ้อน/สัมผัส และการเปลี่ยนช่วงการขนส่ง นิยามคลาสเหตุการณ์เชิงปฏิบัติการและมีขอบเขตทางฟิสิกส์
3. บันทึก pose, linear/angular velocity, acceleration, contact state/impulse, wheel state เมื่อเกี่ยวข้อง, payload และ synthetic IMU พร้อม timestamp, noise, bias, dropout และ mounting transforms
4. สร้าง event GT จาก simulator contact/state transitions และ deterministic rules คำนวณ descriptors ของแรงกระแทก (เวลา ทิศทาง impulse/acceleration bands) จากสถานะต้นทาง กรณีที่นิยามไม่ได้หรือกำกวมเป็น UNKNOWN
5. เปรียบเทียบ threshold/rule baselines และ classical models ก่อน TCN/LSTM/GRU แบ่งข้อมูลตาม episode, payload configuration และ handling sequence เพื่อป้องกัน leakage
6. ประเมิน event segmentation/reconstruction และ exposure estimation แยกกัน ห้ามอนุมานความเสียหายที่ยืนยันแล้วจาก telemetry แรงกระแทก
7. ทดสอบ counterfactual ของ payload ทิศทาง ขนาด/ทิศแรงกระแทก ตำแหน่งเซนเซอร์ และ sample ที่หาย/ล่าช้า
8. ความเสียหายทางกายภาพอยู่นอกขอบเขตจนกว่าจะมี Ground Truth ความเสียหายที่วัดจริงอย่างอิสระและ protocol ทดสอบที่อนุมัติ

**Ground Truth อัตโนมัติ:** rigid-body state, contact events/impulses, acceleration/angular velocity, payload/configuration metadata, sensor transforms และ handling-event rules แบบ deterministic ที่ระบุเวอร์ชัน เหตุการณ์กระแทกหรือคะแนน exposure ไม่ใช่ label ความเสียหาย

**โมเดลที่ศึกษาได้:** physics/rule event detector, threshold baselines, Random Forest/XGBoost, TCN/temporal CNN, LSTM/GRU และ time-series change-point methods

**การประเมิน:** event macro-F1, precision/recall และ boundary timing error; onset/duration error และ impulse/exposure MAE/RMSE เมื่อกำหนดได้; reconstruction error ตาม orientation/payload/sensor placement; calibration, UNKNOWN coverage และ selective risk; ความทนทานต่อ bias/dropout/delay และ sequence ที่ไม่เคยเห็น; reproducibility ระดับ episode และ deterministic replay

**Ablation:** IMU-only เทียบ IMU+wheel/contact; threshold เทียบ learned temporal; single-axis เทียบ inertial signals ทั้งชุด; sensor placement ปกติเทียบเปลี่ยน; payload/orientation ที่รู้จักเทียบชุดที่กันไว้; stream ปกติเทียบ faulty

**ความเสี่ยง/การควบคุม:** impact exposure จากการจำลองไม่ใช่หลักฐานความเสียหายจริง ความทนทาน หรือผลการจัดการของสายการบิน ต้องแยก event detection, exposure quantification และ physical damage assessment เป็นคนละเรื่อง ห้ามอ้างความเสียหายหากไม่มีการวัดทางกายภาพที่เป็นอิสระ

### retired topic — การรับรู้สภาพแวดล้อมการเดินทางตามบริบทโดยคุ้มครองความเป็นส่วนตัว
**คำถามวิจัย:** ผู้ช่วยสัมภาระเคลื่อนที่สามารถประเมินพื้นที่ว่างและการเคลื่อนที่ของสิ่งกีดขวางในสภาพแวดล้อมการเดินทาง พร้อมลดข้อมูลที่ระบุตัวบุคคลและแสดงความไม่แน่นอนเมื่อมีฝูงชน การบดบัง และบริบทเปลี่ยนแปลงได้หรือไม่?

**วิธีการ**
1. สร้างฉากสนามบิน สถานี ทางเดิน ลิฟต์ ทางเท้า และพื้นที่ขึ้นรถ/ต่อคิว โดยมีสิ่งกีดขวางคงที่ agent เคลื่อนที่ สัมภาระ ป้าย แสงและความหนาแน่นฝูงชนหลายระดับ
2. ส่งออกเรขาคณิตฉาก camera pose ตำแหน่ง/ความเร็วสิ่งกีดขวาง free-space maps visibility/occlusion และสถานะ depth/range sensor เสริมที่ซิงโครไนซ์
3. กำหนดผลลัพธ์เป็นพื้นที่ว่าง เรขาคณิตสิ่งกีดขวาง และการประมาณการเคลื่อนที่/ความขัดแย้งระยะสั้น ตัด face recognition, identity classification, demographic inference, persistent person IDs และ re-identification ออก
4. สร้าง label จากเรขาคณิต simulator และสถานะ agent ใช้ simulator identity เฉพาะภายใน episode เพื่อคำนวณ motion continuity GT ห้ามใช้ persistent identity เป็น target ของโมเดล
5. ตั้ง geometry/occupancy และ constant-velocity prediction baselines ก่อน detector/segmentation และ temporal models เปรียบเทียบ representation ที่ลดข้อมูลส่วนบุคคลกับ baseline ที่เหมาะกับงาน
6. ประเมิน privacy-utility trade-off ด้วย threat model ที่ระบุและ leakage probes ที่วัดได้ ห้ามถือว่าการไม่มี identity head เท่ากับไม่มี leakage
7. ฉีด occlusion การเปลี่ยนความหนาแน่นฝูงชน camera motion แสงเปลี่ยน sensor dropout และ timestamp ไม่ตรงกัน
8. ใช้ UNKNOWN/abstention เมื่อพื้นที่ว่างหรือการเคลื่อนที่สังเกตได้ไม่เพียงพอ แยกผล perception ออกจาก actuator control และ safety certification

**Ground Truth อัตโนมัติ:** free-space geometry, ตำแหน่ง/ความเร็วสิ่งกีดขวาง camera pose, visibility/occlusion และ sensor states จาก simulator เก็บ episode-local IDs เฉพาะในกระบวนการ GT ของ evaluator ไม่ใช่ training targets

**โมเดลที่ศึกษาได้:** geometry/occupancy baselines, OpenCV และ point-cloud processing, DETR/D-FINE, SAM 2.1, DINOv2, ByteTrack เป็น baseline anonymous tracking ภายใน episode เท่านั้น และ constant-velocity/TCN/LSTM motion prediction

**การประเมิน:** free-space IoU และ obstacle precision/recall/AP; error ของความเร็ว/trajectory และ prediction horizon coverage; collision/near-miss proxy ใน simulation แยกจาก physical safety; privacy leakage ตาม threat model และการตรวจ retention ของ representation; calibration, UNKNOWN/abstention coverage และ selective risk; ความทนทานตามความหนาแน่นฝูงชน occlusion แสง layout และ sensor faults

**Ablation:** raw เทียบ privacy-minimized inputs; geometry-only เทียบ visual เทียบ fused; static เทียบ temporal prediction; anonymous tracking ใน episode เทียบไม่ tracking; ฉากปกติเทียบแออัด/ถูกบัง; sensor sync เทียบ delayed

**ความเสี่ยง/การควบคุม:** งาน privacy-preserving robot navigation มี prior art แล้ว ความใหม่ต้องเฉพาะบริบทผู้ช่วยสัมภาระเดินทาง และวัดร่วมกันทั้ง utility ของ free-space/dynamic-obstacle, uncertainty และ identity leakage ห้ามอ้างว่าไม่มีความเสี่ยงด้าน privacy หรือมีความใหม่ทั่วไปใน privacy-preserving navigation

---

## 6. PUI89 AI Global SUV

### V01 — การรับรู้ถนนและอันตรายจากน้ำในมุมมองรถยนต์ภายใต้สภาพแวดล้อมเลวร้าย
**คำถามวิจัย:** ระบบ perception หลายเซนเซอร์สามารถประมาณเรขาคณิตถนน ขอบเขต/ความลึกของน้ำ และอันตรายบนถนนในสภาพอากาศเลวร้าย พร้อมระบุบริเวณใต้น้ำที่สังเกตไม่ได้หรือไม่แน่นอนได้หรือไม่?

**สมมติฐาน:** วิธีหลายเซนเซอร์ที่อ้างอิงเรขาคณิตจะลด error ของความลึกน้ำและอันตรายถนน/น้ำ เมื่อเทียบกับ RGB-only classification ภายใต้การเปลี่ยน visibility และสภาพอากาศ เมื่อมีจุดอ้างอิงถนนที่สังเกตได้อย่างถูกต้อง

**วิธีการ**
1. สร้างฉากขับ SUV มีผิวถนน ไหล่ทาง ขอบทาง ผิวน้ำ แอ่งน้ำ/น้ำท่วม เศษวัสดุ รถ และสภาพอากาศ/ทัศนวิสัยหลายแบบ
2. render RGB, depth, LiDAR-like geometry และ vehicle telemetry พร้อม calibration, timestamps และ noise ที่ทราบ
3. คำนวณผิวถนน ผิวน้ำ ระดับถนน ความลึกน้ำ ณ จุดตัวอย่างที่กำหนด และสถานะ hazard จากเรขาคณิต simulator
4. คงเรขาคณิตถนนใต้น้ำหรือถูกบังเป็น UNKNOWN หากสังเกตหรือคำนวณอย่างน่าเชื่อถือไม่ได้
5. เปรียบเทียบ geometry/physics baselines, RGB-only perception และ calibrated multimodal fusion
6. ประเมิน segmentation, depth และ hazard-state แยกเป็นงาน ห้ามรวมเป็น accuracy score เดียว
7. ใช้ counterfactual ของระดับน้ำ ฝน ทัศนวิสัย โปรไฟล์ถนน และ sensor-fault interventions
8. ห้ามอนุมานความสามารถลุยน้ำของ SUV ความลึกที่ข้ามได้อย่างปลอดภัย หรือความพร้อมใช้งานบนถนนจากผล perception

**Ground Truth อัตโนมัติ:** road elevation/profile, water-surface geometry, camera/vehicle pose, calibration, rendered depth, object geometry, weather state และ deterministic hazard rules คำนวณความลึกน้ำระหว่างผิวน้ำกับจุดอ้างอิงถนนในกรอบพิกัดเดียวกัน เรขาคณิตที่สังเกตไม่ได้เป็น UNKNOWN

**โมเดลที่ศึกษาได้:** geometry/physics rules, OpenCV calibration, DETR/D-FINE, SAM 2.1, DINOv2, depth/point-cloud processing และ calibrated sensor fusion

**การประเมิน:** road/water segmentation IoU และ precision/recall รายคลาส; water-depth MAE/RMSE ตามช่วงความลึกและ visibility; road-water geometric consistency error; hazard precision/recall/PR-AUC/false-safe rate; depth interval coverage, calibration และ UNKNOWN/abstention coverage; ความทนทานต่อฝน visibility reflection โปรไฟล์ถนน และ sensor faults

**Ablation:** RGB เทียบ RGB-D เทียบ multimodal; geometry-only เทียบ learned เทียบ hybrid; มี/ไม่มี road reference; calibration ปกติเทียบเสื่อม; น้ำใสเทียบน้ำสะท้อน/ขุ่น

**ความเสี่ยง/การควบคุม:** วิธีประเมินความลึกน้ำและวิธีใช้วัตถุอ้างอิงมีงานเดิมอยู่แล้ว ความใหม่ต้องอยู่ในงานเฉพาะมุมมอง SUV เรขาคณิตถนน/น้ำ และการประเมินสภาพเลวร้าย ห้ามอ้างความปลอดภัยในการลุยน้ำหรือสมรรถนะรถ

### V02 — การประเมินความเสี่ยงของรถจากข้อมูลหลายเซนเซอร์ที่ไม่ซิงโครไนซ์ พร้อม abstention เมื่อมี fault
**คำถามวิจัย:** เซนเซอร์รถที่ทำงานไม่พร้อมกันสามารถสร้างสถานะสภาพแวดล้อม/ความเสี่ยงที่ปรับเทียบได้ และเปิดเผย timestamp uncertainty, modality contradiction และ sensor faults แทนการรวมหลักฐานที่ไม่น่าเชื่อถือแบบเงียบ ๆ ได้หรือไม่?

**สมมติฐาน:** การ fusion ที่คำนึงถึงเวลา พร้อม freshness, contradiction และ fault gates จะลด error ของการประเมินความเสี่ยงและการตัดสินอันตรายแบบมั่นใจสูงที่ไม่มีหลักฐาน เมื่อเทียบกับ naive synchronized-score fusion ภายใต้ latency, dropout, drift และ calibration faults ที่ควบคุมได้

**วิธีการ**
1. จำลองสถานะรถ/สภาพแวดล้อมด้วย camera, depth/LiDAR-like, IMU, wheel และ vehicle telemetry
2. กำหนด timestamp, sampling rate, clock offset, latency, jitter, calibration และ dropout แยกตาม modality
3. สร้าง world/vehicle state, hazard state และ deterministic risk target จากสถานะ simulator และกฎที่กำหนดล่วงหน้า
4. ตั้ง baseline แบบ single-modality และ naive late-fusion
5. ใช้ timestamp freshness/alignment checks และเก็บ residual alignment error
6. เพิ่มผลลัพธ์ contradiction และ sensor-health ก่อน fusion ความเสี่ยง ข้อมูลที่หายหรือล้าสมัยห้ามถูกเติมให้ดูเหมือนหลักฐานที่ถูกต้อง
7. ส่งผ่าน uncertainty จาก perception/state estimates ไปยัง risk และเพิ่มสถานะ abstention `INSUFFICIENT_EVIDENCE`
8. ประเมิน fault combinations และสภาพอากาศ/เส้นทาง/configuration เซนเซอร์ที่ไม่เคยเห็น ผลลัพธ์เป็น decision support ไม่ใช่อำนาจควบคุมรถ

**Ground Truth อัตโนมัติ:** world/vehicle states, sensor acquisition timestamps, clock offsets, latency/jitter/dropout/drift ที่ฉีด, calibration state, modality source states และ deterministic risk rules

**โมเดลที่ศึกษาได้:** timestamp-aware deterministic fusion, Kalman/robust filtering, Bayesian fusion, Random Forest/XGBoost, TCN/temporal fusion, calibrated uncertainty และ fault detection

**การประเมิน:** risk-state macro-F1/MAE และ hazard PR-AUC; temporal alignment residual และ stale-data detection recall; modality contradiction precision/recall; sensor-fault recall แยกชนิด; ECE/Brier/NLL และ risk-coverage/abstention; อัตราการประเมินความเสี่ยงมั่นใจสูงโดยไม่มีหลักฐานและ missed-hazard rate; ความทนทานต่อ asynchronous sampling, latency, jitter, dropout, drift และ calibration error

**Ablation:** naive เทียบ timestamp-aware fusion; มี/ไม่มี freshness gate; มี/ไม่มี contradiction output; มี/ไม่มี sensor-health gate; calibrated เทียบ uncalibrated risk; modality เดี่ยวเทียบหลาย modality

**ความเสี่ยง/การควบคุม:** V02 เป็นหัวข้อ evidence fusion/risk-state ไม่ใช่หัวข้อ perception ถนน/น้ำซ้ำกับ V01 ให้ V01 เน้นถนน/น้ำและเรขาคณิต ห้ามให้อำนาจควบคุมพวงมาลัย/เบรกอัตโนมัติหรืออ้างการรับรองความปลอดภัยรถ

---

## 7. PUI89 AI Step-Through Scooter

### M01 — การประมาณความลึกน้ำท่วมจากมุมมองผู้ขับขี่และการประเมินอันตรายต่อการเคลื่อนที่ของรถสองล้อ
**คำถามวิจัย:** perception จากมุมมองผู้ขับขี่สามารถประมาณความลึกน้ำเทียบกับเรขาคณิตถนนเฉพาะจุด และประเมินขอบเขตอันตรายต่อการเคลื่อนที่ของรถสองล้อ พร้อม abstain เมื่อจุดอ้างอิงถนน/น้ำสังเกตไม่ได้หรือไม่?

**สมมติฐาน:** เรขาคณิตถนนที่อ้างอิงร่วมตำแหน่งและการจัดการ UNKNOWN อย่างชัดเจน จะลด error ความลึกน้ำที่มั่นใจเกินจริงและ false-safe decisions ภายใต้แสงสะท้อน ความขุ่น และการเปลี่ยนมุมกล้อง เมื่อเทียบกับ RGB-only water classification/depth estimates

**วิธีการ**
1. สร้างฉากมุมมอง scooter/rider ที่มีหน้าตัดถนน camber ขอบทาง ระดับผิวน้ำ ความขุ่น แสงสะท้อน ฝน แสง และ camera pose
2. render RGB, depth และ geometric scene state ที่ทราบผิวถนน/น้ำ
3. คำนวณความลึกน้ำ ณ จุดที่กำหนดจากระดับผิวน้ำลบระดับถนนเฉพาะจุดในกรอบพิกัดเดียวกัน
4. นิยาม hazard-envelope สำหรับรถสองล้อจากเรขาคณิต/clearance ที่ระบุ โดยถือเป็นพารามิเตอร์จำลอง ไม่ใช่เกณฑ์ขับขี่ปลอดภัยที่รับรองแล้ว
5. กรณี reflection/refraction/occlusion ให้เป็น UNKNOWN เมื่อเรขาคณิตไม่น่าเชื่อถือ
6. เปรียบเทียบ geometry/physics baselines, RGB-only estimates และ calibrated RGB-D/multimodal methods
7. ประเมิน counterfactual ระดับน้ำ camber ความขุ่น reflection โปรไฟล์ถนน และมุมมอง
8. ห้ามทดสอบขับรถจริงในน้ำท่วมที่เป็นอันตราย และห้ามรับประกันการขับขี่ปลอดภัย

**Ground Truth อัตโนมัติ:** road profile/elevation, water-surface geometry, rider-view camera pose/calibration, ความลึกเฉพาะจุดที่คำนวณจากเรขาคณิต, scooter geometry/clearance ที่ระบุ และ deterministic hazard-envelope rules

**โมเดลที่ศึกษาได้:** geometry/physics rules, OpenCV calibration, DETR/D-FINE, SAM 2.1, DINOv2, depth/point-cloud processing, uncertainty และ OOD methods

**การประเมิน:** water-region IoU และ hazard precision/recall; local water-depth MAE/RMSE และ road-water elevation consistency; two-wheel hazard-envelope macro-F1/false-safe rate; error ตาม camber/curb/turbidity/reflection/depth/camera pose; depth interval coverage, calibration และ UNKNOWN/abstention coverage; ความทนทานต่อกลางคืน/ฝน/reflection และการขาด road reference

**Ablation:** RGB เทียบ RGB-D; monocular estimate เทียบ calibrated geometry; มี/ไม่มี road reference; geometry-only เทียบ learned; น้ำใสเทียบน้ำขุ่น/สะท้อน; camera pose ปกติเทียบ perturbation

**ความเสี่ยง/การควบคุม:** การประเมินความลึกน้ำท่วมทั่วไปมีงานเดิมแล้ว ความแตกต่างคืองานจากมุมมองผู้ขับขี่ที่อ้างอิงความลึกกับโปรไฟล์ถนนเฉพาะจุดและ hazard envelope สำหรับรถสองล้อ ห้ามแนะนำให้ขับผ่านน้ำท่วมหรือระบุความลึกที่ข้ามได้อย่างปลอดภัย

### M02 — การตรวจจับความผิดปกติของเสถียรภาพรถสองล้อด้วยฟิสิกส์ภายใต้ความผิดพลาดของเซนเซอร์
**คำถามวิจัย:** physics-guided temporal residuals สามารถตรวจจับการเริ่มเสียเสถียรภาพของรถสองล้อ และแยกการรบกวนทางกายภาพออกจาก sensor faults ภายในขอบเขตจำลองรถ/ผู้ขับขี่ที่กำหนดได้หรือไม่?

**สมมติฐาน:** hybrid physics-plus-temporal residual model จะเพิ่มการตรวจจับเหตุการณ์เสียเสถียรภาพและลด false alarms เมื่อเทียบกับ physics-only และ learned-only baselines ภายใต้ parameter shifts, road disturbances และ sensor faults ที่ฉีดเข้าไป

**วิธีการ**
1. สร้าง simulator พลวัตสองล้อที่มีเอกสารระบุสมมติฐานมวล เรขาคณิต ยาง/จุดสัมผัส ระบบกันสะเทือน และ input ผู้ขับขี่
2. สร้างเงื่อนไขความเร็ว การเลี้ยว การเบรก การเอียง โปรไฟล์ถนน แรงเสียดทาน และ payload ภายในขอบเขตที่ระบุ
3. บันทึก pose, velocity, acceleration, yaw rate, angular velocity, contact state, rider inputs และ stability indicators จาก simulator
4. ฉีด sensor bias, drift, delay, dropout และ scale faults แยกจาก physical disturbances เช่น road excitation, friction change และ braking/steering transients
5. นิยาม instability events แบบ deterministic จากสถานะ simulator และ physical thresholds ที่ลงทะเบียนล่วงหน้า การเปลี่ยนผ่านที่ไม่แน่นอนเป็น UNKNOWN
6. เปรียบเทียบ physics residuals, threshold baselines, learned temporal models และ hybrid physics-plus-temporal residuals
7. ประเมิน multi-horizon warning, disturbance-vs-sensor-fault attribution และ OOD rejection บนพารามิเตอร์/การกระทำ/ถนนที่กันไว้
8. ให้ผลลัพธ์เป็นการประมาณ/คำเตือนเท่านั้น ห้ามเชื่อมต่อ actuator พวงมาลัย คันเร่ง หรือเบรก

**Ground Truth อัตโนมัติ:** simulator pose/velocity/acceleration/yaw/roll, contact state, rider inputs, vehicle parameters, ตาราง physical disturbance, ตาราง sensor fault และ deterministic instability rules

**โมเดลที่ศึกษาได้:** two-wheel dynamics equations, Kalman/robust state estimators, physics residual thresholds, TCN/LSTM/GRU, hybrid neural-physics residual models, OOD และ uncertainty estimation

**การประเมิน:** state MAE/RMSE ตาม prediction horizon; instability precision/recall/F1/PR-AUC และ warning lead-time; physical dynamics residual และ constraint-violation rate; disturbance-vs-sensor-fault attribution macro-F1; false alarms ต่อชั่วโมงจำลองและ missed-instability rate; calibration, OOD detection และ false acceptance นอกขอบเขต; ความทนทานตามความเร็ว input เลี้ยว/เบรก friction payload ถนน และ sensor fault

**Ablation:** physics-only เทียบ learned-only เทียบ hybrid; IMU-only เทียบ IMU+wheel เทียบ telemetry ทั้งหมด; มี/ไม่มี sensor-health gate; vehicle parameters ปกติเทียบ shifted; physical disturbance เทียบ sensor fault

**ความเสี่ยง/การควบคุม:** state estimation และ roll-angle estimation ของรถจักรยานยนต์มี prior art มาก ความใหม่ห้ามอาศัย generic state estimation ต้องแสดงผลจากการผสม physics residuals, instability events, disturbance/fault separation และ OOD envelope ที่กำหนดอย่างเฉพาะเจาะจง ห้ามอ้างการรับรองความปลอดภัยในการขับขี่

---

## 8. ลำดับดำเนินงานแบบเร่งรัด (Fast-track order)
ลำดับนี้เพิ่มการใช้ซ้ำของส่วนประกอบร่วม โดยยังรักษาความถูกต้องเฉพาะหัวข้อ
1. **ข้อตกลงข้อมูลสังเคราะห์ร่วม:** metadata ของ generator, deterministic seeds, scene/episode IDs, coordinate frames, timestamps, units และ hash manifest
2. **ตัวสร้างเฉพาะหัวข้อ:** C01 รูปลักษณ์/เวลา; C02 สวน 3D; S01 ภูมิประเทศ; S02 พลวัต/จุดสัมผัส; H01/H02 occupancy/navigation ภายในบ้าน; N01 เหตุการณ์จัดการสัมภาระ; retired topic perception การเดินทางแบบคุ้มครอง privacy; V01/V02 การขับขี่และ counterfactual อันตราย; M01 เรขาคณิตน้ำท่วม; M02 พลวัตสองล้อ
3. **GT validators เฉพาะหัวข้อ:** ตรวจ geometry projections, สมการฟิสิกส์, event rules, UNKNOWN, temporal consistency และ split leakage
4. **Classical/physics baselines:** ต้องรันก่อนโมเดล pretrained candidates
5. **การคัดกรองโมเดล:** ตรวจ license, origin/control, commercial use, adaptation rights, ทรัพยากรในเครื่อง และ model hash
6. **Training runner:** config ที่ทำซ้ำได้, deterministic seed, dataset hash, split manifest, baseline, checkpoint hash, logs และการหยุด/ทำต่อได้ การฝึกยังถูกบล็อกจนกว่าทุก gate จะผ่าน
7. **Temporal/fusion/uncertainty:** ใช้เฉพาะหัวข้อที่มีเหตุผลรองรับข้อมูลเชิงเวลา/หลายเซนเซอร์
8. **Evaluation:** locked split, รายงานแยกตามเงื่อนไข, ablations, confidence intervals และ failure analysis
9. **Edge profiling:** ทำหลังมี model artifact ที่ถูกต้องแล้ว ระบุอุปกรณ์/runtime, latency, memory, power และ thermal conditions อย่างแน่นอน
10. **Safety/hardware validation:** แยก hazard analysis, independent interlocks และการทดสอบภายใต้การควบคุม ตัวชี้วัดซอฟต์แวร์อย่างเดียวไม่สามารถผ่านขั้นตอนนี้ได้

## 9. ข้อตกลงผลลัพธ์แบบ machine-readable ร่วมกัน
ตัวสร้างของแต่ละหัวข้อควรส่งออก:
- `manifest.json`: generator/version, seed, topic, product, units, coordinate frames, modality inventory, provenance, rights state, file hashes และ split assignment
- `scenes/` หรือ `episodes/`: สถานะ simulator ต้นทางและพารามิเตอร์ฉาก
- `observations/`: RGB/depth/point cloud/telemetry ตามความเหมาะสม
- `labels/`: deterministic labels, formula/rule version, source state reference และ known/unknown flag
- `validation.json`: checks, counts, failures และ validator version
- `experiment_config.json`: model, seed, split hashes, hyperparameters และ environment
- `metrics.json` และ `failure_cases/` สำหรับการประเมิน

## 10. สถานะพอร์ตโฟลิโอ ณ วันที่จัดทำเอกสาร
ทั้ง 12 หัวข้อมีสถานะ **DOCUMENTED / PROPOSED** ในเอกสารนี้เท่านั้น ไม่ได้หมายความว่าตัวสร้างข้อมูล validators โมเดล training jobs หรือการทดลองทั้ง 12 หัวข้อได้รับการพัฒนาหรือรันแล้ว แต่ละหัวข้อต้องเลื่อนสถานะตามหลักฐานของตนเอง ส่วนประกอบ runtime ร่วมและ synthetic vertical slice ก่อนหน้าเป็นพื้นฐานที่นำกลับมาใช้ได้ ไม่ใช่ pipeline ของทุกหัวข้อที่เสร็จสมบูรณ์

## 11. Checklist ความพร้อมสำหรับตีพิมพ์ (ต่อหัวข้อ)
- [ ] กำหนดคำถามวิจัยและเป้าหมายเชิงปฏิบัติการแล้ว
- [ ] กำหนด label ontology และเงื่อนไข `UNKNOWN` แล้ว
- [ ] ระบุเวอร์ชัน generator และสูตร GT แล้ว
- [ ] แบ่งชุดข้อมูลตาม scene/episode/entity ที่เป็นอิสระแล้ว
- [ ] ตรวจสิทธิ์/provenance/privacy/origin ของ real assets และ models ทุกรายการแล้ว
- [ ] รันและบันทึก classical/physics baseline แล้ว
- [ ] เลือก candidate model พร้อมหลักฐาน license และ compute แล้ว
- [ ] training run ทำซ้ำได้และมี checkpoint hash แล้ว
- [ ] ทำ locked evaluation และ ablations แล้ว
- [ ] บันทึก failure analysis และข้อจำกัดแล้ว
- [ ] ผ่าน independent validation และ acceptance criteria แล้ว

## 12. PIRB — การประเมินความน่าเชื่อถือที่จำเป็นสำหรับทั้ง 12 หัวข้อ
PUI89 ใช้ **Physical Intelligence Reliability Benchmark (PIRB)** เป็น protocol ประเมินร่วมสำหรับผลิตภัณฑ์ทั้ง 6 รายการและหัวข้อวิจัยทั้ง 12 หัวข้อ PIRB ไม่ใช่ผลิตภัณฑ์ใหม่หรือหัวข้อวิจัยที่ 13 ทุกหัวข้อต้องพิจารณา:
- **P1** ความแม่นยำของ perception
- **P2** ความสอดคล้องทางฟิสิกส์
- **P3** ความสอดคล้องของ counterfactual
- **P4** การปรับเทียบความไม่แน่นอน
- **P5** ความทนทานต่อความผิดพลาด
- **P6** ความสามารถในการ generalize
- **P7** การกู้คืน/การ abstain

การยกเว้นมิติที่ไม่เกี่ยวข้องต้องมีเหตุผลเป็นลายลักษณ์อักษร เอกสาร PIRB ประกอบกำหนดสูตร metrics และการจับคู่การทดสอบเฉพาะหัวข้อ ต้องลงทะเบียน threshold ล่วงหน้าต่อภารกิจ ไม่มีคะแนนสากลที่ใช้เปรียบเทียบข้ามทุกหัวข้อได้ Synthetic GT ต้องแยกจากหลักฐานทางกายภาพ ห้ามใช้ human annotation หรือ pseudo-labels ต้องเก็บ UNKNOWN เมื่อหลักฐานไม่เพียงพอ และห้ามประกาศ PASS หากไม่มีการทดสอบที่รันจริงและการทบทวนอย่างเป็นอิสระ

**สถานะ PIRB:** DOCUMENTED / PROPOSED การพัฒนา benchmark การรันทดสอบ และ independent validation ยัง **NOT YET VERIFIED**

ดูเอกสาร PIRB ทั้ง 8 ฉบับที่เชื่อมไว้ใน README ของ repository ภายใต้หัวข้อ “Physical Intelligence Reliability Benchmark (PIRB)”.
