# ข้อกำหนดผลิตภัณฑ์ (PRS) — PUI89 AI Step-Through Scooter — สกู๊ตเตอร์แบบ Step-Through

**รหัสเอกสาร:** PUI89-P06-PRS-001-TH  
**เวอร์ชัน:** 0.1  
**วันที่:** 3 ธันวาคม 2026  
**สถานะ:** ข้อเสนอ — รอเจ้าของโครงการและวิศวกรทบทวน  
**ขอบเขต:** หนึ่งในผลิตภัณฑ์ที่ใช้งานอยู่ 6 รายการของ PUI89  
**อำนาจของเอกสาร:** เป็นกรอบข้อกำหนดเท่านั้น ไม่ใช่การอนุมัติจัดซื้อ สร้างต้นแบบ ทดสอบทางกายภาพ deploy รับรอง หรือ release

> **หลักฐานและความถูกต้อง:** ค่าเป้าหมาย AI เชิงตัวเลขเป็นเป้าหมายวิจัยเบื้องต้น ยังไม่ใช่ผลการวัดหรือการรับประกันความปลอดภัย ขีดจำกัดทางกายภาพที่ระบุ TBD ต้องกำหนดจาก configuration จริง การวิเคราะห์อันตราย และ protocol ที่อนุมัติแล้ว เอกสารนี้ไม่ได้ยืนยันว่ามีต้นแบบหรือผ่านการทดสอบ

## 1. วัตถุประสงค์และเจตนาผลิตภัณฑ์

**ภารกิจ:** Provide rider-first, advisory-only road and environmental hazard awareness for a step-through scooter concept. Powertrain direction is mild hybrid: petrol primary propulsion with electric assist, subject to feasibility and regulation; not electric-only.

**ผู้ใช้เป้าหมาย:** Scooter riders, service technicians, vehicle engineering and fleet operators where applicable.

**สภาพแวดล้อมการใช้งาน:** Road conditions and operating envelope defined by vehicle programme and market. No autonomous vehicle control or public-road deployment is implied.

**ขอบเขตที่รวม:** Road-user/obstacle perception; road-surface and hazard detection; flood/water-on-road awareness where measurable; rider-facing alerts; vehicle-condition information only from defined validated signals. No autonomous steering, throttle or braking.

**ขอบเขตที่ไม่รวม:** ความสามารถที่ไม่ได้ระบุไว้อย่างชัดเจน การทำงานอัตโนมัติที่ไม่มีหลักฐาน การให้ AI ควบคุมฟังก์ชันความปลอดภัย การเก็บข้อมูล/จัดซื้อ/deploy/ส่งข้อมูลภายนอกโดยไม่ได้รับอนุมัติ

## 2. ผลลัพธ์และขอบเขตระบบ

**ผลลัพธ์ที่คาดหวัง:** Rider-facing warnings with hazard type, direction/context, confidence, sensor status and concise action guidance; never a guarantee of safe passage.

ระบบ AI มีขอบเขตชัดเจน ทำหน้าที่ประมาณค่า จำแนก หรือเสนอแนวทางเท่านั้น ระบบความปลอดภัยอิสระและมนุษย์ยังคงมีอำนาจควบคุม Shared AI Core ใช้ร่วมกันได้ในระดับสัญญาซอฟต์แวร์ แต่ข้อกำหนด อันตราย และการทดสอบของแต่ละผลิตภัณฑ์ต้องแยกจากกัน

## 3. ข้อกำหนดด้านการทำงาน (Functional Requirements)

ค่าเป้าหมายที่ระบุว่าเป็น provisional ต้องได้รับอนุมัติจากเจ้าของก่อนกำหนดเป็นเกณฑ์ทดสอบอย่างเป็นทางการ

| รหัส | ข้อกำหนด | วิธีตรวจสอบและเกณฑ์เสนอ |
|---|---|---|
| **SC-REQ-001** — Road-user and obstacle perception | Detect agreed road users and obstacles within actual sensor coverage. | Report per-class precision/recall/F1 by range, lighting and weather. Provisional recall ≥0.90 on defined offline test set; not a safety claim. |
| **SC-REQ-002** — Road-surface hazard perception | Classify potholes, debris, gravel, standing water and work-zone hazards where represented. | Held-out route benchmark; report per-class precision/recall, confusion matrix and false alerts per distance. Numeric false-alert threshold TBD. |
| **SC-REQ-003** — Flood/water estimation | Estimate water depth only with calibrated sensing and measured ground truth. | Report MAE/RMSE and uncertainty by water/road condition; no safe-wading recommendation and no metric claim without ground truth. |
| **SC-REQ-004** — Rider alert usability | Deliver alerts with timing and modality that do not create unacceptable distraction. | Rider human-factors study measures comprehension, glance time and missed alerts under approved protocol; thresholds TBD. |
| **SC-REQ-005** — Advisory-only authority | AI must not command steering, throttle or braking. | Architecture audit and negative integration tests verify no actuator command interface from AI. |
| **SC-REQ-006** — Mild-hybrid boundary | Powertrain concept remains petrol primary with electric assist; electrical architecture and regulatory class require engineering review. | Requirements/design review confirms the concept is not electric-only; all voltage, energy and performance values TBD. |
| **SC-REQ-007** — Sensor/vehicle diagnostics | Report only vehicle-condition values from defined, validated signals and detect sensor faults. | Signal dictionary, calibration and fault-injection records required before diagnostic claims. |

## 4. ข้อกำหนดที่ไม่ใช่การทำงาน (Non-functional)

Vehicle class, engine, motor, battery, voltage, mass, range, fuel economy, braking and homologation requirements are TBD. Step-through ergonomics and skirt-compatible ingress/egress are design requirements to validate with users.

ค่า latency, throughput, RAM/VRAM, พลังงาน ความร้อน อายุแบตเตอรี่ เสียง ขนาด และการป้องกันน้ำ/ฝุ่น ต้องวัดจาก configuration ที่ระบุแน่นอน หากยังไม่มีผลวัดให้คงสถานะ TBD

## 5. ฮาร์ดแวร์ วัสดุ และการเชื่อมต่อ

Step-through frame/ergonomics; petrol powertrain with electric-assist candidate architecture; battery/BMS, motor/inverter and thermal/fire protection; brakes, tyres, suspension, lighting; sensors/compute/HMI subject to packaging and distraction review. Exact components/origin TBD.

ทุกชิ้นส่วนต้องบันทึกผู้ผลิต หมายเลขชิ้นส่วนและ revision ประเทศที่ผลิตพร้อมหลักฐาน datasheet, interface, น้ำหนัก, พลังงาน, ขีดจำกัดความร้อน/สภาพแวดล้อม supplier และราคา/ระยะส่งที่มีวันที่ ใบอนุญาตและความปลอดภัยของ dependencies รวมถึงทางเลือก ข้อมูลที่ไม่ทราบให้ระบุ TBD เอกสารนี้ไม่อนุมัติการซื้อ

## 6. ความปลอดภัย ความเป็นส่วนตัว และความมั่นคงปลอดภัย

**ประเด็นอันตรายเบื้องต้น:** Loss of balance; braking/traction failure; rider distraction; warning delay; battery/thermal faults; vibration/water ingress; unintended vehicle control. Independent vehicle braking and safety systems remain authoritative.

ข้อบังคับ:
- AI ห้ามข้าม interlock, protective stop, emergency stop หรือ manual override ที่เป็นอิสระ
- กำหนด safe/degraded state เมื่อข้อมูลเก่า เซนเซอร์ขัดข้อง compute overload ไฟดับ หรือสื่อสารขาด
- วิเคราะห์การใช้งานผิดวัตถุประสงค์ ปฏิสัมพันธ์กับมนุษย์ สภาพแวดล้อม แบตเตอรี่/ไฟฟ้า และการกู้คืน
- ลดข้อมูลที่เก็บ กำหนด retention, access, local processing และ deletion ก่อนเก็บข้อมูลภาคสนาม
- ใช้ least privilege ตรวจ dependencies และวางแผน vulnerability tracking/secure update
- ต้องมี product-specific risk analysis และผู้เชี่ยวชาญทบทวนก่อนทดสอบทางกายภาพ

## 7. แผนการทวนสอบและยืนยันผล

**โปรแกรมทดสอบที่ต้องดำเนินการ:** Offline hazard dataset and held-out routes; per-class perception and false-alert metrics; water-depth error only against measured reference; rider distraction/comprehension; vibration/rain/water ingress; braking/stability/powertrain safety reviewed by qualified specialists. No public-road testing without approval.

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
