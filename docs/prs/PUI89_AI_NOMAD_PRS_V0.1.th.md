# ข้อกำหนดผลิตภัณฑ์ (PRS) — PUI89 AI NOMAD — ผู้ช่วยเคลื่อนที่ขนาดกะทัดรัดแบบสี่ล้อ

**รหัสเอกสาร:** PUI89-P04-PRS-001-TH  
**เวอร์ชัน:** 0.1  
**วันที่:** 3 ธันวาคม 2026  
**สถานะ:** ข้อเสนอ — รอเจ้าของโครงการและวิศวกรทบทวน  
**ขอบเขต:** หนึ่งในผลิตภัณฑ์ที่ใช้งานอยู่ 6 รายการของ PUI89  
**อำนาจของเอกสาร:** เป็นกรอบข้อกำหนดเท่านั้น ไม่ใช่การอนุมัติจัดซื้อ สร้างต้นแบบ ทดสอบทางกายภาพ deploy รับรอง หรือ release

> **หลักฐานและความถูกต้อง:** ค่าเป้าหมาย AI เชิงตัวเลขเป็นเป้าหมายวิจัยเบื้องต้น ยังไม่ใช่ผลการวัดหรือการรับประกันความปลอดภัย ขีดจำกัดทางกายภาพที่ระบุ TBD ต้องกำหนดจาก configuration จริง การวิเคราะห์อันตราย และ protocol ที่อนุมัติแล้ว เอกสารนี้ไม่ได้ยืนยันว่ามีต้นแบบหรือผ่านการทดสอบ

## 1. วัตถุประสงค์และเจตนาผลิตภัณฑ์

**ภารกิจ:** Provide discreet, user-directed outdoor/mobile assistance in a premium upright suitcase-style form with four integrated wheels and a retractable telescopic handle.

**ผู้ใช้เป้าหมาย:** Adults requiring a mobile assistant for personal items or guided movement, operators and service technicians.

**สภาพแวดล้อมการใช้งาน:** User-supervised indoor/outdoor paths with defined surface, slope, curb, weather, crowd and speed limits. No autonomous following or unsupervised public operation.

**ขอบเขตที่รวม:** Four-wheel mobile platform; terrain/surface and obstacle perception; wheel/motion anomaly cues; user-directed route context; local warning and safe-stop proposal. Not a quadruped, bodyguard or ordinary travel luggage.

**ขอบเขตที่ไม่รวม:** ความสามารถที่ไม่ได้ระบุไว้อย่างชัดเจน การทำงานอัตโนมัติที่ไม่มีหลักฐาน การให้ AI ควบคุมฟังก์ชันความปลอดภัย การเก็บข้อมูล/จัดซื้อ/deploy/ส่งข้อมูลภายนอกโดยไม่ได้รับอนุมัติ

## 2. ผลลัพธ์และขอบเขตระบบ

**ผลลัพธ์ที่คาดหวัง:** Obstacle/terrain warnings; motion/tilt/slip status where sensors exist; user-directed route cue; battery/system status; manual stop and recovery information.

ระบบ AI มีขอบเขตชัดเจน ทำหน้าที่ประมาณค่า จำแนก หรือเสนอแนวทางเท่านั้น ระบบความปลอดภัยอิสระและมนุษย์ยังคงมีอำนาจควบคุม Shared AI Core ใช้ร่วมกันได้ในระดับสัญญาซอฟต์แวร์ แต่ข้อกำหนด อันตราย และการทดสอบของแต่ละผลิตภัณฑ์ต้องแยกจากกัน

## 3. ข้อกำหนดด้านการทำงาน (Functional Requirements)

ค่าเป้าหมายที่ระบุว่าเป็น provisional ต้องได้รับอนุมัติจากเจ้าของก่อนกำหนดเป็นเกณฑ์ทดสอบอย่างเป็นทางการ

| รหัส | ข้อกำหนด | วิธีตรวจสอบและเกณฑ์เสนอ |
|---|---|---|
| **NM-REQ-001** — Form factor | Use an upright suitcase-style body, four integrated wheels and retractable telescopic handle. | Design review and dimensional CAD inspection confirm four-wheel architecture and retractable handle; final dimensions TBD. |
| **NM-REQ-002** — Terrain and surface perception | Classify agreed surfaces including smooth floor, pavement, rough ground, ramps, transitions and wet surfaces represented in test data. | Held-out surface benchmark; report per-class precision/recall/F1. Provisional macro-F1 ≥0.85. |
| **NM-REQ-003** — Obstacle awareness | Detect agreed obstacles/persons within the calibrated sensor field of view. | Report recall by object size, distance and lighting; target threshold and minimum detection range TBD from measured speed/braking. |
| **NM-REQ-004** — Motion anomaly awareness | Detect wheel jam, slip or tilt only when suitable sensors and validated signals are installed. | Fault-injection tests measure detection delay and missed events; thresholds TBD after drivetrain/sensor selection. |
| **NM-REQ-005** — Handle and payload integrity | Define payload, handle load, extension and fatigue limits before hardware release. | CAD/structural analysis and physical load/fatigue test against owner-approved values; values TBD. |
| **NM-REQ-006** — Manual authority and safe stop | User can stop/override; AI cannot autonomously initiate public-space travel or follow a person. | Interface/integration test verifies manual stop priority and no autonomous-follow feature in baseline scope. |
| **NM-REQ-007** — Mass and stability | Treat approximately 7 kg target and 10 kg maximum as proposed design constraints only. | Weigh final configured prototype and test stability across approved payload/handle positions; pass values TBD. |

## 4. ข้อกำหนดที่ไม่ใช่การทำงาน (Non-functional)

Target mass approximately 7 kg, maximum 10 kg are proposed, not measured. Dimensions, payload, runtime, speed, noise, curb/step capacity, slope and ingress rating TBD.

ค่า latency, throughput, RAM/VRAM, พลังงาน ความร้อน อายุแบตเตอรี่ เสียง ขนาด และการป้องกันน้ำ/ฝุ่น ต้องวัดจาก configuration ที่ระบุแน่นอน หากยังไม่มีผลวัดให้คงสถานะ TBD

## 5. ฮาร์ดแวร์ วัสดุ และการเชื่อมต่อ

Four-wheel chassis, wheels/tyres, drive motors/gearbox/controllers, brake/holding mechanism, telescopic handle/grip, RGB/depth/IMU/odometry as justified, compute, battery/BMS, guards and enclosure. Deep Navy with restrained Electric Cyan; safety indicators must remain legible.

ทุกชิ้นส่วนต้องบันทึกผู้ผลิต หมายเลขชิ้นส่วนและ revision ประเทศที่ผลิตพร้อมหลักฐาน datasheet, interface, น้ำหนัก, พลังงาน, ขีดจำกัดความร้อน/สภาพแวดล้อม supplier และราคา/ระยะส่งที่มีวันที่ ใบอนุญาตและความปลอดภัยของ dependencies รวมถึงทางเลือก ข้อมูลที่ไม่ทราบให้ระบุ TBD เอกสารนี้ไม่อนุมัติการซื้อ

## 6. ความปลอดภัย ความเป็นส่วนตัว และความมั่นคงปลอดภัย

**ประเด็นอันตรายเบื้องต้น:** Tip-over under changing payload; wheel slip/jam; pedestrian collision; handle failure/pinch; slope rollaway; battery/charging faults; sensor blind spots; public-space accessibility constraints.

ข้อบังคับ:
- AI ห้ามข้าม interlock, protective stop, emergency stop หรือ manual override ที่เป็นอิสระ
- กำหนด safe/degraded state เมื่อข้อมูลเก่า เซนเซอร์ขัดข้อง compute overload ไฟดับ หรือสื่อสารขาด
- วิเคราะห์การใช้งานผิดวัตถุประสงค์ ปฏิสัมพันธ์กับมนุษย์ สภาพแวดล้อม แบตเตอรี่/ไฟฟ้า และการกู้คืน
- ลดข้อมูลที่เก็บ กำหนด retention, access, local processing และ deletion ก่อนเก็บข้อมูลภาคสนาม
- ใช้ least privilege ตรวจ dependencies และวางแผน vulnerability tracking/secure update
- ต้องมี product-specific risk analysis และผู้เชี่ยวชาญทบทวนก่อนทดสอบทางกายภาพ

## 7. แผนการทวนสอบและยืนยันผล

**โปรแกรมทดสอบที่ต้องดำเนินการ:** CAD/form-factor inspection; mass/dimension/payload and handle load/fatigue tests; static/dynamic stability; surface-specific traction/slip/braking/stopping; obstacle perception; fault injection; supervised operating-envelope review.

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


## ข้อกำหนดเพิ่มเติมที่เสนอ — ระบบประเมินความเสี่ยงรอบตัว 360° และสัญญาณ SOS ฉุกเฉิน

**สถานะ: PROPOSED; การเห็นชอบแนวคิดไม่ได้หมายความว่ามีการติดตั้งหรือทดสอบแล้ว**

- **NOMAD-SAFE-360-01:** ประเมินสภาพแวดล้อมเทียบกับตำแหน่งผู้สวมใส่ โดยแยกตามทิศทาง และใช้เฉพาะเซนเซอร์ที่มีหลักฐานยืนยันสุขภาพและขอบเขตการตรวจจับ เป้าหมาย 360° ไม่ใช่หลักฐานว่าครอบคลุมจริงครบ 360°
- **NOMAD-SAFE-360-02:** รองรับรัศมีสแกนที่ปรับได้ แต่ระยะและเกณฑ์ตัวเลขยังเป็น TBD จนกว่าจะเลือกเซนเซอร์ วิเคราะห์อันตราย และทดสอบ
- **NOMAD-SAFE-360-03:** แสดงระดับความเสี่ยงตามหลักฐาน 5 ระดับผ่านแถบไฟบนกระเป๋า ต้องเก็บผลแยกตามทิศทาง ห้ามเฉลี่ยจนความเสี่ยงสูงในทิศทางหนึ่งถูกกลบ
- **NOMAD-SAFE-360-04:** แสดงสถานะ **UNKNOWN** แยกต่างหากเมื่อหลักฐานไม่เพียงพอ เซนเซอร์เสีย/ไม่พร้อมใช้งาน ข้อมูลขัดแย้ง หรือไม่มีข้อมูลในบางทิศทาง ห้ามแสดงไฟเขียวเพียงเพราะข้อมูลขาดหาย และควรแสดงความเชื่อมั่นกับเวลาที่อัปเดตล่าสุด
- **NOMAD-SAFE-360-05:** เมื่อปิดกล้องทางกายภาพ ให้ใช้เฉพาะเซนเซอร์อื่นที่ได้รับอนุญาต และแสดง UNKNOWN ในทิศทางที่หลักฐานไม่เพียงพอ
- **NOMAD-SOS-01:** รองรับการส่งข้อความ SOS ที่เจ้าของควบคุม ผ่านช่องทางที่ได้รับอนุญาตและเข้ากันได้ เช่น LoRaWAN ที่มี Gateway รองรับ เครือข่ายมือถือ หรือบริการ Satellite SOS
- **NOMAD-SOS-02:** ห้ามสมมติว่าตำรวจ ทหาร หรือกู้ภัยรับสัญญาณ LoRa ทั่วไปได้ การเชื่อมต่อหน่วยรับต้องมีระบบรับที่เข้ากันได้หรือการเชื่อมต่อกับหน่วยงานที่ได้รับอนุญาตอย่างเป็นทางการ ห้ามส่งคลื่นในความถี่เฉพาะของหน่วยงานโดยไม่ได้รับอนุญาต
- **NOMAD-SOS-03:** แชร์ตำแหน่งเมื่อเจ้าของยินยอมอย่างชัดเจน หรือผ่านนโยบายฉุกเฉินที่ผ่านการทบทวนด้านกฎหมายแยกต่างหาก ต้องส่งข้อมูลเท่าที่จำเป็นและตรวจสอบความถูกต้องของข้อความ
- **NOMAD-SOS-04:** แสดงสถานะแยกกันระหว่าง กำลังส่ง ส่งถึงเครือข่ายแล้ว ผู้รับตอบรับแล้ว และส่งไม่สำเร็จ/ไม่มีการตอบรับ ห้ามสื่อว่ามีหน่วยช่วยเหลือออกเดินทางแล้วหากไม่มีการยืนยัน
- **NOMAD-SOS-05:** ต้องทดสอบกรณีเครือข่ายหรือ Gateway ขัดข้อง แพ็กเก็ตสูญหาย ตำแหน่งล้าสมัย แบตเตอรี่ต่ำ สัญญาณรบกวน การปลอม/เล่นซ้ำข้อความ การแจ้งซ้ำ การหมดเวลารอการตอบรับ และการกลับมาทำงาน ทั้งนี้ยังไม่มีการทดสอบ

**หลักฐาน:** ข้อกำหนดทั้งหมดเป็น **PROPOSED / DOCUMENTED** เท่านั้น ฮาร์ดแวร์วิทยุ การอนุมัติความถี่ การเชื่อมต่อหน่วยงาน เฟิร์มแวร์ ต้นแบบ และการทดสอบภาคสนาม **ยังไม่ได้ดำเนินการ/ยืนยัน/ทดสอบ** ไม่มีการรับประกันว่าจะได้รับความช่วยเหลือฉุกเฉิน
