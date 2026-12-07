# PUI89 Execution Dashboard — ระบบติดตาม Maximum Speed
**เวอร์ชัน:** 1.0 | **ปรับปรุง:** 2026-12-08 | **พอร์ต:** 6 ผลิตภัณฑ์ + 12 workstreams

แผนปฏิบัติการ: [PUI89 Maximum-Speed Execution System](PUI89_MAXIMUM_SPEED_EXECUTION_SYSTEM_V1.0.th.md)  
ทะเบียนงาน CSV: [PUI89 Master Task Register](PUI89_MASTER_TASK_REGISTER_V1.0.csv)  
แฟ้มตรวจสอบสิทธิ์มะพร้าว DOA: [โครงการ 2359 และ 2361](../data-acquisition/PUI89_DOA_COCONUT_RECORDS_2359_2361_RIGHTS_DOSSIER_V1.0.th.md)  
แผนวิจัย 12 หัวข้อ: [ภาษาไทย](../research/PUI89_TWELVE_WORKSTREAM_RESEARCH_EXECUTION_BLUEPRINT_V1.0.th.md) | [English](../research/PUI89_TWELVE_WORKSTREAM_RESEARCH_EXECUTION_BLUEPRINT_V1.0.md)

> กติกาความถูกต้อง: Dashboard นี้เป็นเครื่องมือติดตาม ไม่ใช่การอ้างว่าผลิตภัณฑ์สร้างเสร็จหรือบทความเสร็จแล้ว ไม่มีรายการใดเป็น Tested หรือ Validated หากไม่มีหลักฐานทดสอบที่เชื่อมโยงได้

## ภาพรวม

| ตัวชี้วัด | จำนวน/สถานะ |
|---|---:|
| ผลิตภัณฑ์ที่ใช้งาน | 6 |
| หัวข้อวิจัยที่ใช้งาน | 12 |
| งานที่ติดตามทั้งหมด | 18 |
| ต้นแบบทางกายภาพที่ Dashboard นี้ยืนยัน | 0 |
| Workstream ที่มีหลักฐาน Validation เชื่อมโยง | 0 |
| ค่าใช้จ่ายที่ Dashboard นี้อนุมัติ | 0 |
| การเปลี่ยนแปลง main ที่ Dashboard นี้อนุมัติ | 0 |

คำอธิบายสถานะ: PROPOSED = แนวคิด/เป้าหมาย; SPECIFIED = บันทึกข้อกำหนด/ทิศทาง; IMPLEMENTED = มี artifact หรือซอฟต์แวร์และลิงก์; TESTED = มีหลักฐานทดสอบที่ทำซ้ำได้; VALIDATED = พิสูจน์ข้อกำหนดในบริบทใช้งานที่ระบุ; NOT ASSESSED = ยังต้องตรวจหลักฐาน; HOLD = ติดด่านที่ยังไม่ผ่าน

## ผลิตภัณฑ์ที่ใช้งาน 6 รายการ

| ID | ผลิตภัณฑ์ | สถานะการวางแผน | สิ่งส่งมอบถัดไปที่ตรวจสอบได้ | ด่าน/อุปสรรค |
|---|---|---|---|---|
| PRD-01 | Coconut Harvest AI | SPECIFIED — มีทิศทางสถาปัตยกรรม | ตารางข้อกำหนด/หลักฐานเรื่องระยะเอื้อมแขนกล มะพร้าว 4 ระยะ การเลือกทะลาย/ผล mixed-bunch การยืนยันโดยผู้ควบคุม และสภาพสวน | G1 ยังไม่ยืนยันสิทธิ์สื่อ; G3 ความปลอดภัยเครื่องจักร/คนงาน |
| PRD-02 | PUI89 Sentinel | SPECIFIED — มีแนวคิดหุ่นยนต์สี่ขาและสถาปัตยกรรมร่วม | สถานการณ์ตรวจพื้นที่และ schema หลักฐานสำหรับพื้นผิว สิ่งกีดขวาง การลื่น และการฟื้นตัว | G1 สิทธิ์ข้อมูล; G3 เสถียรภาพและ safe-stop |
| PRD-03 | PUI89 AI HOME | SPECIFIED — กำหนดขอบเขตพื้นที่ส่วนกลาง | taxonomy อันตรายแบบไม่ระบุตัวบุคคล ขอบเขต privacy สถานการณ์โถง/ประตู และเกณฑ์ safe-hold | G1 ความยินยอม/privacy/สิทธิ์ข้อมูล; G3 ความปลอดภัยมนุษย์ |
| PRD-04 | PUI89 AI NOMAD | SPECIFIED — กำหนดทิศทางสี่ล้อ Series 01 | เกณฑ์วัดพื้นที่ว่าง ธรณีประตู/ทางลาด การลื่นของล้อ และน้ำหนักบรรทุก; คงชื่อ Paper 2 เป็น unresolved จนกู้คืนต้นฉบับ | G1 สิทธิ์ข้อมูล; G3 การเคลื่อนที่/ปฏิสัมพันธ์มนุษย์ |
| PRD-05 | PUI89 AI Global SUV | SPECIFIED — กำหนดเสาหลักและ AI ให้คำแนะนำเท่านั้น | ตารางข้อกำหนด/หลักฐานด้านถนน/น้ำท่วม ความไม่แน่นอน การให้คำแนะนำ ความทนทาน และการซ่อมบำรุง | G1 สิทธิ์วิดีโอถนน; G3 ความปลอดภัยรถ; G6 ต้นทุน/ห่วงโซ่อุปทาน |
| PRD-06 | PUI89 AI Step-Through Scooter | SPECIFIED — กำหนด Mild Hybrid ใช้น้ำมันเป็นหลัก | สถานการณ์ถนนเปียก/น้ำท่วม ความไม่แน่นอนของระดับน้ำ คำเตือนผู้ขับขี่ และขอบเขต interface mild hybrid | G1 สิทธิ์ข้อมูลรถจักรยานยนต์/ถนน; G3 ความปลอดภัยผู้ขับขี่/น้ำเข้า |

## งานวิจัย 12 workstreams

| ID | ผลิตภัณฑ์ | สถานะ | สิ่งส่งมอบถัดไปที่ตรวจสอบได้ | ด่าน/อุปสรรค |
|---|---|---|---|---|
| P01 | Coconut | SPECIFIED | ตาราง research gap และแฟ้มแหล่งข้อมูล/สิทธิ์ [DOA 2359/2361](../data-acquisition/PUI89_DOA_COCONUT_RECORDS_2359_2361_RIGHTS_DOSSIER_V1.0.th.md) | G1 ยังไม่ยืนยันไฟล์ต้นฉบับ/ผู้ให้สิทธิ์ |
| P02 | Coconut | PROPOSED | label ตรวจจับ/นับ/ระบุตำแหน่ง 3D, protocol ground truth และ metrics | G1 สิทธิ์ dataset; ความพร้อม ground truth |
| P03 | AI HOME | SPECIFIED | taxonomy ที่คำนึงถึง privacy, scenario matrix และ benchmark protocol | G1 ข้อมูลภายในอาคารที่ชอบด้วยกฎหมาย/ความยินยอม |
| P04 | AI HOME | PROPOSED | สมมติฐานและ metrics สำหรับ human-aware navigation และ safe-hold เมื่อไม่มั่นใจ | G1 สิทธิ์ข้อมูล; G3 ความปลอดภัยมนุษย์ |
| P05 | Sentinel | SPECIFIED | ประเภทพื้นผิว label สิ่งกีดขวาง/การลื่น และ protocol ซิงโครไนซ์ sensor | G1 สิทธิ์ข้อมูล quadruped/terrain เชิงพาณิชย์ |
| P06 | Sentinel | PROPOSED | เหตุการณ์เสถียรภาพ prediction horizon label การฟื้นตัว และ safety metrics | G1 ข้อมูล proprioception/IMU ที่ซิงโครไนซ์; G3 การทดสอบปลอดภัย |
| P07 | NOMAD | SPECIFIED | ontology พื้นที่ว่าง/traversability และ benchmark หุ่นยนต์สี่ล้อขนาดเล็ก | G1 สิทธิ์ข้อมูลใน/นอกอาคาร |
| P08 | NOMAD | NOT ASSESSED | กู้คืนชื่อ Paper 2 จากต้นฉบับ แล้วกำหนดตัวแปร wheel-terrain และ label ความล้มเหลว | ยังไม่พบชื่อ Paper 2 ต้นฉบับ ห้ามแต่งขึ้นเอง |
| P09 | Global SUV | SPECIFIED | taxonomy อันตรายเชิงเวลา protocol evidence-grounding และแผน baseline/ablation | G1 สิทธิ์วิดีโอถนน/น้ำท่วมเชิงพาณิชย์ |
| P10 | Global SUV | PROPOSED | สมมติฐาน ECHO-Safe, challenge generation, evidence conditioning และ metrics | ต้องนิยามวิธีให้ทำซ้ำได้และมีข้อมูลประเมินที่สิทธิ์ผ่าน |
| P11 | Scooter | SPECIFIED | ground truth ความลึกน้ำ สถานการณ์ถนนเปียก/น้ำท่วม และ uncertainty metrics | G1 สิทธิ์ข้อมูล POV รถจักรยานยนต์/ถนน |
| P12 | Scooter | SPECIFIED | ตัวแปร state แบบ action-conditioned, prediction horizons, baselines และ safety metrics | ต้องมีข้อมูลรถหลายโมดัลที่สิทธิ์ผ่านและ protocol ที่ทำซ้ำได้ |

## คิวงานข้ามทุกผลิตภัณฑ์

| ลำดับ | Task ID | งาน | เงื่อนไขปิดงาน | ครอบคลุม |
|---|---|---|---|---|
| P0 | SYS-001 | ดูแลทะเบียนสิทธิ์/ที่มา และสืบค้น DOA 2359/2361 กับ KU ต่อ | บันทึกไฟล์ต้นฉบับ ผู้มีอำนาจให้สิทธิ์ สิทธิ์ Commercial ML ที่แน่นอน ที่มา และผลตัดสินรายแหล่ง; ห้ามใช้ก่อน PASS | ทุกผลิตภัณฑ์ เริ่ม Coconut |
| P0 | SYS-002 | กู้คืนต้นฉบับชื่อบทความ 12 หัวข้อ | ทะเบียนชื่อที่ตรวจจากต้นฉบับได้; NOMAD Paper 2 คง NOT RECOVERED จนพบ | งานวิจัยทั้งหมด |
| P0 | SYS-003 | ตั้ง schema หลักฐานและคำศัพท์สถานะร่วม | ทุกรายการมี owner, status, next deliverable, blocker, gate, evidence URL และ review date | ทั้ง 18 |
| P1 | SYS-004 | สร้าง template literature-gap/evaluation รายหัวข้อ | แผน 12 หัวข้อพร้อม hypotheses, baselines, ablations, metrics, statistics และ limitations | P01–P12 |
| P1 | SYS-005 | ตรวจผู้ให้บริการข้อมูล/โมเดล/เครื่องมือทั่วโลกตาม Commercial Use และ no-China | ทะเบียนผู้สมัคร PASS/HOLD/REJECT พร้อมหลักฐาน | ทั้ง 18 |
| P1 | SYS-006 | กำหนด Shared AI Core contracts และ safety-interface mapping | ตารางเชื่อมผลิตภัณฑ์กับ Core; ไม่มีเส้นทาง model-to-actuator โดยตรง | ทั้ง 6 |
| P2 | SYS-007 | เตรียมการทดลอง simulation/ซอฟต์แวร์เท่านั้น | แผนทดลองต้นทุนต่ำที่ทำซ้ำได้พร้อมเกณฑ์ยอมรับ ไม่ใช้บริการชำระเงิน | ทั้ง 6/งานวิจัยที่เกี่ยวข้อง |

## รอบการทำงาน
- ทุกวัน: ปรับเฉพาะ blockers, evidence, rights, safety และ decisions ที่เปลี่ยนแปลง หลีกเลี่ยง automation/GitHub Actions ที่ไม่จำเป็น
- ทุกสัปดาห์: ทบทวนครบ 18 รายการ กำหนดสิ่งส่งมอบถัดไป และบันทึก PASS/HOLD/REWORK/DROP พร้อมหลักฐาน
- ทุกครั้งที่ทบทวน: หา task ที่ปลดล็อกหลายผลิตภัณฑ์/บทความ โดยไม่ข้ามด่าน
- ต้องให้ Founder อนุมัติ: จัดซื้อ บริการชำระเงิน ติดต่อภายนอก ใช้ทรัพยากรราชการ/ข้อมูลจำกัดสิทธิ์ สร้างฮาร์ดแวร์ ทดสอบภาคสนามที่มีความเสี่ยง merge, deploy หรือกล่าวอ้าง validation ต่อสาธารณะ

## สถานะด่านอนุมัติ

| Gate | สถานะระดับพอร์ต | สิ่งที่ต้องมีก่อนดำเนินการ |
|---|---|---|
| G0 Scope | บันทึกขอบเขต 6 ผลิตภัณฑ์และ 12 workstreams | อนุมัติการเปลี่ยนขอบเขตอย่างชัดเจน |
| G1 Rights/legal | OPEN — ไม่ได้หมายความว่าชุดข้อมูลใดผ่านโดยรวม | ใบอนุญาต/หนังสืออนุญาตและตรวจ privacy/provenance ราย asset |
| G2 Origin/control | OPEN — ต้องตรวจทีละราย | ตรวจเจ้าของ/ผู้ควบคุม แหล่งต้นทาง โฮสต์และสถานที่ประมวลผล |
| G3 Safety | OPEN — ต้องวิเคราะห์อันตรายแยกผลิตภัณฑ์ | hazard analysis, human oversight, fail-safe และ safe-hold |
| G4 Technical | OPEN — อยู่ระหว่างกำหนด protocol/baseline | การทดสอบทำซ้ำได้ logs, baselines, metrics และ acceptance criteria |
| G5 Product evidence | ยังไม่มีการยืนยันจาก Dashboard นี้ | หลักฐานต้นแบบ/ภาคสนามในบริบทที่ระบุ |
| G6 Commercial readiness | ยังไม่มีการยืนยันจาก Dashboard นี้ | ต้นทุน การซ่อมบำรุง compliance supply chain และหลักฐานลูกค้า |

## บันทึกการตัดสินใจ
| วันที่ | การตัดสินใจ | เหตุผล/หลักฐาน |
|---|---|---|
| 2026-12-08 | ใช้ Dashboard และ CSV นี้เป็นทะเบียนควบคุมงานบน feature branch | เป็นเอกสารเท่านั้น ไม่มีการยกระดับเป็น Tested/Validated |

## การควบคุมการเปลี่ยนแปลง
Dashboard นี้อนุญาตเฉพาะการวางแผนและจัดทำเอกสาร ไม่อนุญาตให้ใช้จ่าย สมัครบริการชำระเงิน ติดต่อภายนอก ใช้ทรัพยากรราชการ เข้าถึงข้อมูลจำกัดสิทธิ์ สร้างฮาร์ดแวร์ ทดสอบภาคสนาม merge หรือ release การเปลี่ยนแปลง repository ต้องอยู่บน feature branch และ Draft PR จนกว่าจะได้รับอนุมัติแยกต่างหาก
