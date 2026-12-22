# ข้อกำหนดผลิตภัณฑ์ (PRS) — PUI89 AI Global SUV — รถ SUV อัจฉริยะสำหรับตลาดโลก

**รหัสเอกสาร:** PUI89-P05-PRS-001-TH  
**เวอร์ชัน:** 0.1  
**วันที่:** 3 ธันวาคม 2026  
**สถานะ:** ข้อเสนอ — รอเจ้าของโครงการและวิศวกรทบทวน  
**ขอบเขต:** หนึ่งในผลิตภัณฑ์ที่ใช้งานอยู่ 6 รายการของ PUI89  
**อำนาจของเอกสาร:** เป็นกรอบข้อกำหนดเท่านั้น ไม่ใช่การอนุมัติจัดซื้อ สร้างต้นแบบ ทดสอบทางกายภาพ deploy รับรอง หรือ release

> **หลักฐานและความถูกต้อง:** ค่าเป้าหมาย AI เชิงตัวเลขเป็นเป้าหมายวิจัยเบื้องต้น ยังไม่ใช่ผลการวัดหรือการรับประกันความปลอดภัย ขีดจำกัดทางกายภาพที่ระบุ TBD ต้องกำหนดจาก configuration จริง การวิเคราะห์อันตราย และ protocol ที่อนุมัติแล้ว เอกสารนี้ไม่ได้ยืนยันว่ามีต้นแบบหรือผ่านการทดสอบ

## 1. วัตถุประสงค์และเจตนาผลิตภัณฑ์

**ภารกิจ:** Provide driver-facing, advisory-only road and environmental intelligence in a five-door, five-seat global SUV concept. The driver retains steering, throttle and braking authority.

**ผู้ใช้เป้าหมาย:** Drivers, vehicle occupants, fleet/service operators and automotive engineering teams.

**สภาพแวดล้อมการใช้งาน:** Road environments defined by vehicle programme, market and sensor fitment. Public-road deployment and vehicle-control integration are out of scope for this PRS.

**ขอบเขตที่รวม:** Road-user/obstacle detection; road/lane/free-space context; temporal hazard prediction; flood/water-on-road awareness where measurable; driver alerts and diagnostics. No autonomous steering, throttle or braking.

**ขอบเขตที่ไม่รวม:** ความสามารถที่ไม่ได้ระบุไว้อย่างชัดเจน การทำงานอัตโนมัติที่ไม่มีหลักฐาน การให้ AI ควบคุมฟังก์ชันความปลอดภัย การเก็บข้อมูล/จัดซื้อ/deploy/ส่งข้อมูลภายนอกโดยไม่ได้รับอนุมัติ

## 2. ผลลัพธ์และขอบเขตระบบ

**ผลลัพธ์ที่คาดหวัง:** Timestamped advisory warnings with hazard type, location/context, confidence/uncertainty, sensor health and clear driver responsibility.

ระบบ AI มีขอบเขตชัดเจน ทำหน้าที่ประมาณค่า จำแนก หรือเสนอแนวทางเท่านั้น ระบบความปลอดภัยอิสระและมนุษย์ยังคงมีอำนาจควบคุม Shared AI Core ใช้ร่วมกันได้ในระดับสัญญาซอฟต์แวร์ แต่ข้อกำหนด อันตราย และการทดสอบของแต่ละผลิตภัณฑ์ต้องแยกจากกัน

## 3. ข้อกำหนดด้านการทำงาน (Functional Requirements)

ค่าเป้าหมายที่ระบุว่าเป็น provisional ต้องได้รับอนุมัติจากเจ้าของก่อนกำหนดเป็นเกณฑ์ทดสอบอย่างเป็นทางการ

| รหัส | ข้อกำหนด | วิธีตรวจสอบและเกณฑ์เสนอ |
|---|---|---|
| **SUV-REQ-001** — Road-user and obstacle perception | Detect agreed classes: vehicles, pedestrians, cyclists, motorcycles, animals, roadworks and obstacles. | Report per-class AP/precision/recall and range/lighting/weather strata. Provisional recall ≥0.90 on defined offline test set; not a safety claim. |
| **SUV-REQ-002** — Road/lane context | Estimate lane/road-edge/free-space only within validated sensor and road-marking conditions. | Report lane/road-edge metrics and condition-specific failures; metric thresholds TBD after sensor and dataset selection. |
| **SUV-REQ-003** — Temporal hazard prediction | Track road users and estimate short-horizon hazard state with uncertainty. | Report tracking metrics, event precision/recall, lead time and false alerts per distance/time; numeric targets TBD after baseline. |
| **SUV-REQ-004** — Flood/water evidence | Estimate water depth only when sensor configuration and measured ground truth support metric estimation. | Report MAE/RMSE, bias and uncertainty by water/road conditions; no numeric target until a validated reference protocol exists. |
| **SUV-REQ-005** — Advisory-only authority | AI must not command steering, throttle or braking; warnings must not imply guaranteed safety. | Architecture/interface audit and negative integration tests verify absence of vehicle-control command path. |
| **SUV-REQ-006** — Driver HMI | Present prioritised, comprehensible alerts without unacceptable distraction. | Human-factors study measures comprehension, reaction and distraction using approved protocol; acceptance thresholds TBD. |
| **SUV-REQ-007** — Sensor health and degradation | Detect occlusion, calibration drift, sensor dropout, timestamp faults and disagreement. | Fault-injection tests verify warning/degraded status and no unsupported confidence output. |

## 4. ข้อกำหนดที่ไม่ใช่การทำงาน (Non-functional)

Vehicle architecture, RWD/AWD, Full HEV and 700 mm wading depth are research preferences only, not validated specifications. Automotive latency, environmental, EMC, cybersecurity and functional-safety targets require qualified vehicle engineering.

ค่า latency, throughput, RAM/VRAM, พลังงาน ความร้อน อายุแบตเตอรี่ เสียง ขนาด และการป้องกันน้ำ/ฝุ่น ต้องวัดจาก configuration ที่ระบุแน่นอน หากยังไม่มีผลวัดให้คงสถานะ TBD

## 5. ฮาร์ดแวร์ วัสดุ และการเชื่อมต่อ

Camera/radar/LiDAR/ultrasonic/IMU/GNSS candidates; automotive compute, power conditioning, thermal protection, secure vehicle-network gateway and driver HMI. No part or vehicle platform selected; high-voltage and crashworthiness work require qualified specialists.

ทุกชิ้นส่วนต้องบันทึกผู้ผลิต หมายเลขชิ้นส่วนและ revision ประเทศที่ผลิตพร้อมหลักฐาน datasheet, interface, น้ำหนัก, พลังงาน, ขีดจำกัดความร้อน/สภาพแวดล้อม supplier และราคา/ระยะส่งที่มีวันที่ ใบอนุญาตและความปลอดภัยของ dependencies รวมถึงทางเลือก ข้อมูลที่ไม่ทราบให้ระบุ TBD เอกสารนี้ไม่อนุมัติการซื้อ

## 6. ความปลอดภัย ความเป็นส่วนตัว และความมั่นคงปลอดภัย

**ประเด็นอันตรายเบื้องต้น:** Driver over-reliance/distraction; incorrect road/flood warnings; sensor degradation; cyber compromise; high-voltage/thermal hazards; unintended vehicle control. AI is advisory-only and isolated from actuation.

ข้อบังคับ:
- AI ห้ามข้าม interlock, protective stop, emergency stop หรือ manual override ที่เป็นอิสระ
- กำหนด safe/degraded state เมื่อข้อมูลเก่า เซนเซอร์ขัดข้อง compute overload ไฟดับ หรือสื่อสารขาด
- วิเคราะห์การใช้งานผิดวัตถุประสงค์ ปฏิสัมพันธ์กับมนุษย์ สภาพแวดล้อม แบตเตอรี่/ไฟฟ้า และการกู้คืน
- ลดข้อมูลที่เก็บ กำหนด retention, access, local processing และ deletion ก่อนเก็บข้อมูลภาคสนาม
- ใช้ least privilege ตรวจ dependencies และวางแผน vulnerability tracking/secure update
- ต้องมี product-specific risk analysis และผู้เชี่ยวชาญทบทวนก่อนทดสอบทางกายภาพ

## 7. แผนการทวนสอบและยืนยันผล

**โปรแกรมทดสอบที่ต้องดำเนินการ:** Rights-cleared offline replay; per-class detection/tracking; hazard lead time and false-alert rate; flood depth only against measured references; night/glare/rain/domain-shift and sensor-fault tests; HMI human-factors evaluation. No public-road testing without separate approval and qualified review.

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
