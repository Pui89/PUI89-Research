# ข้อกำหนดผลิตภัณฑ์ (PRS) — PUI89 Sentinel — หุ่นยนต์สี่ขาตรวจสอบพื้นที่

**รหัสเอกสาร:** PUI89-P02-PRS-001-TH  
**เวอร์ชัน:** 0.1  
**วันที่:** 3 ธันวาคม 2026  
**สถานะ:** ข้อเสนอ — รอเจ้าของโครงการและวิศวกรทบทวน  
**ขอบเขต:** หนึ่งในผลิตภัณฑ์ที่ใช้งานอยู่ 6 รายการของ PUI89  
**อำนาจของเอกสาร:** เป็นกรอบข้อกำหนดเท่านั้น ไม่ใช่การอนุมัติจัดซื้อ สร้างต้นแบบ ทดสอบทางกายภาพ deploy รับรอง หรือ release

> **หลักฐานและความถูกต้อง:** ค่าเป้าหมาย AI เชิงตัวเลขเป็นเป้าหมายวิจัยเบื้องต้น ยังไม่ใช่ผลการวัดหรือการรับประกันความปลอดภัย ขีดจำกัดทางกายภาพที่ระบุ TBD ต้องกำหนดจาก configuration จริง การวิเคราะห์อันตราย และ protocol ที่อนุมัติแล้ว เอกสารนี้ไม่ได้ยืนยันว่ามีต้นแบบหรือผ่านการทดสอบ

## 1. วัตถุประสงค์และเจตนาผลิตภัณฑ์

**ภารกิจ:** Provide supervised quadruped inspection, situational awareness and traceable evidence capture in authorised industrial, infrastructure, logistics and selected outdoor environments.

**ผู้ใช้เป้าหมาย:** Industrial inspection operators, infrastructure/site managers, safety supervisors and robot maintainers.

**สภาพแวดล้อมการใช้งาน:** Controlled indoor/outdoor inspection routes with explicitly bounded terrain, slope, step, weather, lighting, communications and human proximity. No hazardous-area autonomy is assumed.

**ขอบเขตที่รวม:** Terrain/ground perception; obstacle/person/vehicle detection; localisation/mapping; inspection-event capture; sensor-health monitoring; operator-directed route proposals. Narcotics, X-ray and forensic screening are excluded.

**ขอบเขตที่ไม่รวม:** ความสามารถที่ไม่ได้ระบุไว้อย่างชัดเจน การทำงานอัตโนมัติที่ไม่มีหลักฐาน การให้ AI ควบคุมฟังก์ชันความปลอดภัย การเก็บข้อมูล/จัดซื้อ/deploy/ส่งข้อมูลภายนอกโดยไม่ได้รับอนุมัติ

## 2. ผลลัพธ์และขอบเขตระบบ

**ผลลัพธ์ที่คาดหวัง:** Operator-visible map/pose with uncertainty; detected obstacle and terrain labels; event/evidence records; robot health and degraded-state alerts; route/task proposal requiring operator authority.

ระบบ AI มีขอบเขตชัดเจน ทำหน้าที่ประมาณค่า จำแนก หรือเสนอแนวทางเท่านั้น ระบบความปลอดภัยอิสระและมนุษย์ยังคงมีอำนาจควบคุม Shared AI Core ใช้ร่วมกันได้ในระดับสัญญาซอฟต์แวร์ แต่ข้อกำหนด อันตราย และการทดสอบของแต่ละผลิตภัณฑ์ต้องแยกจากกัน

## 3. ข้อกำหนดด้านการทำงาน (Functional Requirements)

ค่าเป้าหมายที่ระบุว่าเป็น provisional ต้องได้รับอนุมัติจากเจ้าของก่อนกำหนดเป็นเกณฑ์ทดสอบอย่างเป็นทางการ

| รหัส | ข้อกำหนด | วิธีตรวจสอบและเกณฑ์เสนอ |
|---|---|---|
| **SE-REQ-001** — Terrain classification | Classify agreed ground/terrain categories and expose unknown/uncertain regions. | Held-out site/route benchmark; report per-class macro-F1 and confusion matrix. Provisional macro-F1 ≥0.85; class taxonomy and dataset size TBD. |
| **SE-REQ-002** — Obstacle perception | Detect agreed obstacle/person/vehicle classes within sensor coverage. | Report per-class AP50, recall by object size/range/lighting and missed-critical-case review. Provisional recall ≥0.90 on defined test set; not a safety guarantee. |
| **SE-REQ-003** — Localisation and mapping | Publish timestamped pose/map with coordinate frame, confidence and stale-data status. | Measure trajectory error and map consistency against surveyed reference; numeric limits TBD after sensor/compute selection. |
| **SE-REQ-004** — Inspection evidence | Attach timestamp, location/pose, sensor source and operator review to each inspection event. | 100% of exported events include mandatory provenance fields; missing fields are flagged. |
| **SE-REQ-005** — Degraded sensing | Detect sensor dropout, occlusion, stale timestamps and localisation-confidence loss. | Fault injection verifies alert and transition to product-defined safe/degraded state; exact response defined by hazard analysis. |
| **SE-REQ-006** — Human authority | Require operator authorisation for mission start and any action beyond bounded low-risk motion. | Interface and integration review confirms AI route proposal cannot bypass independent safety supervisor, emergency stop or manual control. |
| **SE-REQ-007** — Operating envelope | Prevent claims or task execution outside approved terrain/weather/slope/step limits. | Every test report states the tested envelope; all uncharacterised conditions are marked unsupported. |

## 4. ข้อกำหนดที่ไม่ใช่การทำงาน (Non-functional)

Latency, runtime, payload, slope, step height, speed, ingress rating and communication range are TBD until exact platform and sensor configuration are selected and tested.

ค่า latency, throughput, RAM/VRAM, พลังงาน ความร้อน อายุแบตเตอรี่ เสียง ขนาด และการป้องกันน้ำ/ฝุ่น ต้องวัดจาก configuration ที่ระบุแน่นอน หากยังไม่มีผลวัดให้คงสถานะ TBD

## 5. ฮาร์ดแวร์ วัสดุ และการเชื่อมต่อ

Quadruped frame/joints/actuators/drives; foot/contact sensing; RGB/depth/360° LiDAR/thermal/IMU/GNSS as justified; compute, battery/BMS, communications, emergency stop, watchdog and enclosure. All components require exact part and country-of-origin evidence.

ทุกชิ้นส่วนต้องบันทึกผู้ผลิต หมายเลขชิ้นส่วนและ revision ประเทศที่ผลิตพร้อมหลักฐาน datasheet, interface, น้ำหนัก, พลังงาน, ขีดจำกัดความร้อน/สภาพแวดล้อม supplier และราคา/ระยะส่งที่มีวันที่ ใบอนุญาตและความปลอดภัยของ dependencies รวมถึงทางเลือก ข้อมูลที่ไม่ทราบให้ระบุ TBD เอกสารนี้ไม่อนุมัติการซื้อ

## 6. ความปลอดภัย ความเป็นส่วนตัว และความมั่นคงปลอดภัย

**ประเด็นอันตรายเบื้องต้น:** Fall/rollover; pinch/crush at joints; traction loss; edges/stairs; moving vehicles; water/dust/heat; battery/thermal events; sensor occlusion; localisation/communication loss. Safety supervisor must be independent of AI.

ข้อบังคับ:
- AI ห้ามข้าม interlock, protective stop, emergency stop หรือ manual override ที่เป็นอิสระ
- กำหนด safe/degraded state เมื่อข้อมูลเก่า เซนเซอร์ขัดข้อง compute overload ไฟดับ หรือสื่อสารขาด
- วิเคราะห์การใช้งานผิดวัตถุประสงค์ ปฏิสัมพันธ์กับมนุษย์ สภาพแวดล้อม แบตเตอรี่/ไฟฟ้า และการกู้คืน
- ลดข้อมูลที่เก็บ กำหนด retention, access, local processing และ deletion ก่อนเก็บข้อมูลภาคสนาม
- ใช้ least privilege ตรวจ dependencies และวางแผน vulnerability tracking/secure update
- ต้องมี product-specific risk analysis และผู้เชี่ยวชาญทบทวนก่อนทดสอบทางกายภาพ

## 7. แผนการทวนสอบและยืนยันผล

**โปรแกรมทดสอบที่ต้องดำเนินการ:** Terrain and obstacle benchmark; surveyed localisation/map tests; controlled slope/step/stability tests; stop-distance and recovery evaluation; sensor/network/battery fault injection; emergency-stop validation under an approved safety plan.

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
