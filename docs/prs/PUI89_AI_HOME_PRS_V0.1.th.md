# ข้อกำหนดผลิตภัณฑ์ (PRS) — PUI89 AI HOME — หุ่นยนต์ช่วยเหลือภายในอาคาร

**รหัสเอกสาร:** PUI89-P03-PRS-001-TH  
**เวอร์ชัน:** 0.1  
**วันที่:** 3 ธันวาคม 2026  
**สถานะ:** ข้อเสนอ — รอเจ้าของโครงการและวิศวกรทบทวน  
**ขอบเขต:** หนึ่งในผลิตภัณฑ์ที่ใช้งานอยู่ 6 รายการของ PUI89  
**อำนาจของเอกสาร:** เป็นกรอบข้อกำหนดเท่านั้น ไม่ใช่การอนุมัติจัดซื้อ สร้างต้นแบบ ทดสอบทางกายภาพ deploy รับรอง หรือ release

> **หลักฐานและความถูกต้อง:** ค่าเป้าหมาย AI เชิงตัวเลขเป็นเป้าหมายวิจัยเบื้องต้น ยังไม่ใช่ผลการวัดหรือการรับประกันความปลอดภัย ขีดจำกัดทางกายภาพที่ระบุ TBD ต้องกำหนดจาก configuration จริง การวิเคราะห์อันตราย และ protocol ที่อนุมัติแล้ว เอกสารนี้ไม่ได้ยืนยันว่ามีต้นแบบหรือผ่านการทดสอบ

## 1. วัตถุประสงค์และเจตนาผลิตภัณฑ์

**ภารกิจ:** Provide privacy-preserving indoor environment awareness and bounded assistance, initially for condominium common areas such as lobbies and corridors.

**ผู้ใช้เป้าหมาย:** Building/facility operators, residents, visitors and maintenance staff.

**สภาพแวดล้อมการใช้งาน:** Defined indoor corridors, lobbies and common spaces. Stairs, lifts, wet floors, crowded events and private residential rooms are excluded until separately assessed.

**ขอบเขตที่รวม:** Indoor scene understanding; person/pet/door/furniture/cart/obstacle perception; free-space and doorway awareness; local alerts; privacy controls; bounded four-wheel navigation research. No face identification, enforcement, medical diagnosis or certified alarm function.

**ขอบเขตที่ไม่รวม:** ความสามารถที่ไม่ได้ระบุไว้อย่างชัดเจน การทำงานอัตโนมัติที่ไม่มีหลักฐาน การให้ AI ควบคุมฟังก์ชันความปลอดภัย การเก็บข้อมูล/จัดซื้อ/deploy/ส่งข้อมูลภายนอกโดยไม่ได้รับอนุมัติ

## 2. ผลลัพธ์และขอบเขตระบบ

**ผลลัพธ์ที่คาดหวัง:** Local scene/obstacle status; blocked-route and sensor-health alerts; non-identifying event cues; operator-facing status and manual override.

ระบบ AI มีขอบเขตชัดเจน ทำหน้าที่ประมาณค่า จำแนก หรือเสนอแนวทางเท่านั้น ระบบความปลอดภัยอิสระและมนุษย์ยังคงมีอำนาจควบคุม Shared AI Core ใช้ร่วมกันได้ในระดับสัญญาซอฟต์แวร์ แต่ข้อกำหนด อันตราย และการทดสอบของแต่ละผลิตภัณฑ์ต้องแยกจากกัน

## 3. ข้อกำหนดด้านการทำงาน (Functional Requirements)

ค่าเป้าหมายที่ระบุว่าเป็น provisional ต้องได้รับอนุมัติจากเจ้าของก่อนกำหนดเป็นเกณฑ์ทดสอบอย่างเป็นทางการ

| รหัส | ข้อกำหนด | วิธีตรวจสอบและเกณฑ์เสนอ |
|---|---|---|
| **HM-REQ-001** — Indoor object perception | Detect agreed indoor classes (person, pet, door, furniture, cart and obstacle) in defined camera coverage. | Report per-class precision/recall/F1 and performance by lighting/occlusion. Provisional macro-F1 ≥0.85 on held-out locations. |
| **HM-REQ-002** — Near-field obstacle awareness | Estimate obstacle/free-space status only within a calibrated sensor envelope. | Report recall by object size and distance against measured references; minimum safe detection distance TBD from speed, braking and hazard analysis. |
| **HM-REQ-003** — Doorway and corridor context | Estimate passable corridor/doorway geometry only when calibration supports metric claims. | Compare with measured widths; numeric error tolerance TBD after sensor selection and calibration study. |
| **HM-REQ-004** — Privacy by design | Do not perform face recognition, identity profiling or remote camera activation; minimise and locally process data. | Design/code/config review plus negative tests; no face-ID pipeline or remote camera activation endpoint in approved build. |
| **HM-REQ-005** — Uncertain event cues | Treat fall-like or unusual events as uncertain cues requiring human verification. | Evaluate event-level recall, false alerts/hour and delay on consented, controlled data; threshold TBD; no diagnosis or emergency-service claim. |
| **HM-REQ-006** — Safe mobility and manual override | Support manual stop/override and product-defined safe hold; navigation remains bounded and supervised. | Simulation and controlled tests verify stop/override precedence and response to sensor loss; stopping distance threshold TBD from measured dynamics. |
| **HM-REQ-007** — Local operation | Core awareness and local alerts must not require cloud connectivity. | Network-disconnected test verifies core functions remain available or enter documented degraded mode. |

## 4. ข้อกำหนดที่ไม่ใช่การทำงาน (Non-functional)

Proposed complete-system mass target 4–6 kg, maximum 10 kg (unverified design target). Latency, battery runtime, noise, speed, dimensions and obstacle detection envelope TBD.

ค่า latency, throughput, RAM/VRAM, พลังงาน ความร้อน อายุแบตเตอรี่ เสียง ขนาด และการป้องกันน้ำ/ฝุ่น ต้องวัดจาก configuration ที่ระบุแน่นอน หากยังไม่มีผลวัดให้คงสถานะ TBD

## 5. ฮาร์ดแวร์ วัสดุ และการเชื่อมต่อ

Compact four-wheel chassis, RGB/depth as justified, compute/MCU, battery/BMS, bump/contact sensors, local display/alerts, manual override, emergency stop, braking/holding and protective enclosure. Exact components and ingress rating TBD.

ทุกชิ้นส่วนต้องบันทึกผู้ผลิต หมายเลขชิ้นส่วนและ revision ประเทศที่ผลิตพร้อมหลักฐาน datasheet, interface, น้ำหนัก, พลังงาน, ขีดจำกัดความร้อน/สภาพแวดล้อม supplier และราคา/ระยะส่งที่มีวันที่ ใบอนุญาตและความปลอดภัยของ dependencies รวมถึงทางเลือก ข้อมูลที่ไม่ทราบให้ระบุ TBD เอกสารนี้ไม่อนุมัติการซื้อ

## 6. ความปลอดภัย ความเป็นส่วนตัว และความมั่นคงปลอดภัย

**ประเด็นอันตรายเบื้องต้น:** Collision/trapping/entanglement; child/pet interaction; stairs/edges; electrical/fire/battery; false reassurance from alerts; privacy breach; network/power loss. No replacement for certified alarms or protective devices.

ข้อบังคับ:
- AI ห้ามข้าม interlock, protective stop, emergency stop หรือ manual override ที่เป็นอิสระ
- กำหนด safe/degraded state เมื่อข้อมูลเก่า เซนเซอร์ขัดข้อง compute overload ไฟดับ หรือสื่อสารขาด
- วิเคราะห์การใช้งานผิดวัตถุประสงค์ ปฏิสัมพันธ์กับมนุษย์ สภาพแวดล้อม แบตเตอรี่/ไฟฟ้า และการกู้คืน
- ลดข้อมูลที่เก็บ กำหนด retention, access, local processing และ deletion ก่อนเก็บข้อมูลภาคสนาม
- ใช้ least privilege ตรวจ dependencies และวางแผน vulnerability tracking/secure update
- ต้องมี product-specific risk analysis และผู้เชี่ยวชาญทบทวนก่อนทดสอบทางกายภาพ

## 7. แผนการทวนสอบและยืนยันผล

**โปรแกรมทดสอบที่ต้องดำเนินการ:** Privacy-reviewed non-identifying dataset; held-out building/lighting tests; obstacle range tests using measured targets; corridor/doorway tests; network-loss, manual override and safe-hold fault injection; supervised physical test only after safety review.

บันทึกทดสอบทุกครั้งต้องมี requirement ID, revision ของผลิตภัณฑ์/configuration, revision ของโมเดลและข้อมูล, protocol, สภาพแวดล้อม, จำนวนตัวอย่าง, วิธีสร้าง ground truth, เครื่องมือวัด, ผลที่คาดหวัง/ผลจริง, นิยาม metric, ความล้มเหลว, uncertainty, ข้อจำกัด, ที่เก็บหลักฐาน และผู้ทบทวน

### 7.1 ความถูกต้องของข้อมูลและโมเดล
- ใช้เฉพาะแหล่งข้อมูลที่มี provenance และหลักฐานอนุญาตใช้เชิงพาณิชย์ตามวัตถุประสงค์
- ปฏิเสธ non-commercial, research-only, personal-use หรือใบอนุญาตไม่ชัดเจน รวมถึงโมเดล/เครื่องมือ/ข้อมูล/ฮาร์ดแวร์/supplier ที่มีต้นกำเนิดจากจีนหรือยืนยันแหล่งกำเนิดไม่ได้ตามนโยบาย PUI89
- ห้ามดาวน์โหลด นำเข้า อัปโหลด หรือเผยแพร่ข้อมูลก่อนผ่านสิทธิ์และการอนุมัติ
- แบ่ง train/validation/test ตามสวน/ต้นไม้/เส้นทาง/อาคาร/สถานที่/รอบการบันทึกตามประเภทงาน เพื่อป้องกัน data leakage
- ล็อก test set และรายงาน precision, recall, F1 รายคลาส, macro-F1, confusion matrix และ confidence interval ตามความเหมาะสม
- ประเมิน calibration, uncertainty, abstention, robustness, domain shift, failure cases และ sensor ablation ตามความเหมาะสม
- แยกหลักฐาน synthetic, simulation, bench และ field ออกจากกัน

### 7.2 การตัดสินผลยอมรับ
ข้อกำหนดจะผ่านเมื่อดำเนินวิธีทดสอบกับ configuration ที่ระบุแล้ว ผลผ่านเกณฑ์ที่อนุมัติ มีหลักฐานเก็บไว้ และผู้ทบทวนลงนาม การทดสอบที่ยังไม่ทำให้ระบุ **Not Tested** ส่วนเกณฑ์ TBD ห้ามถือว่าผ่านโดยปริยาย

## 8. สิ่งที่ต้องพิจารณาและคำถามที่ยังเปิดอยู่

- เซนเซอร์ compute actuator แบตเตอรี่ วัสดุ และ supplier ที่แน่นอน: **TBD**
- ขอบเขตใช้งานและขีดจำกัดความปลอดภัยทางกายภาพ: **TBD หลังวิเคราะห์อันตราย**
- การเลือกและอนุมัติโมเดล: **TBD หลังตรวจ provenance ใบอนุญาตเชิงพาณิชย์ แหล่งกำเนิด และ benchmark**
- แหล่งข้อมูลและสิทธิ์: **TBD จนกว่าจะมีหลักฐานรายชุด/รายภาพ**
- มาตรฐานและข้อกำกับตามตลาด: **TBD โดยผู้เชี่ยวชาญ**
- ค่า AI เป้าหมายเบื้องต้น: ต้องได้รับอนุมัติจากเจ้าของและผู้เชี่ยวชาญก่อน freeze test plan

## 9. การควบคุมการเปลี่ยนแปลง

การเปลี่ยน intended use, operating domain, ข้อกำหนด, ค่าเป้าหมาย, revision โมเดล/ข้อมูล, เซนเซอร์, compute, actuator, battery, วัสดุ, supplier หรือขอบเขตความปลอดภัย ต้องประเมินผลกระทบและเชื่อมโยงกับ requirement, hazard, test, BOM และ public claim โดยดูแลฉบับอังกฤษและไทยให้ตรงกัน

## 10. การทบทวนและอนุมัติ

| บทบาท | ผู้รับผิดชอบ | การตัดสินใจ | วันที่ | หมายเหตุ |
|---|---|---|---|---|
| เจ้าของผลิตภัณฑ์ | TBD | Pending | TBD | |
| ผู้ทบทวนวิศวกรรม | TBD | Pending | TBD | |
| ผู้ทบทวนความปลอดภัย/ความเป็นส่วนตัว | TBD | Pending | TBD | |
| ผู้ทบทวนวิจัย/ข้อมูล | TBD | Pending | TBD | |

---

**PUI89 — Independent AI & Robotics Initiative**  
**Build the Core. Prove the Products. Scale Globally.**
