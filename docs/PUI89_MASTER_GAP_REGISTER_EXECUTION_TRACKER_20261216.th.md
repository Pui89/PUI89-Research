# PUI89 — ทะเบียนช่องว่างหลักและตัวติดตามการดำเนินงาน

**วันที่จัดทำ:** 16 ธันวาคม 2026  
**ขอบเขต:** ผลิตภัณฑ์ 6 รายการ หัวข้อวิจัย 12 หัวข้อ และ Shared AI Core ในฐานะโครงสร้างพื้นฐาน  
**วัตถุประสงค์:** ใช้ควบคู่กับ [ทะเบียนช่องว่างและการยกระดับผลิตภัณฑ์ทั้ง 6 ฉบับ v1.0](PUI89_SIX_PRODUCT_GAP_AND_UPGRADE_REGISTER_V1.0.md) เพื่อควบคุมงานที่ต้องลงมือทำ หลักฐานที่ต้องส่งมอบ และสถานะที่ตรวจสอบได้ โดยไม่สร้างทะเบียนผลิตภัณฑ์หรือหัวข้อวิจัยซ้ำ

> **กติกาหลักฐาน:** การมีเอกสาร PR ที่ merge แล้ว โค้ด หรือชุดทดสอบ ไม่ได้พิสูจน์ว่ารันทดสอบครบแล้ว ฝึกโมเดลแล้ว อนุมัติชุดข้อมูลแล้ว หรือผลิตภัณฑ์ผ่านการทดสอบจริง ต้องเลื่อนสถานะเมื่อมีหลักฐานตามเกณฑ์เท่านั้น

## 1. คำจำกัดความสถานะ

| สถานะ | ความหมาย |
|---|---|
| PROPOSED | ระบุงานแล้ว แต่ยังไม่อนุมัติขอบเขตหรือแนวทาง |
| DOCUMENTED | มีเอกสารนโยบาย ข้อกำหนด หรือวิธีการ แต่ไม่ได้หมายถึงมีระบบทำงานแล้ว |
| IMPLEMENTED | มีโค้ดหรือชิ้นงานที่ตรวจสอบย้อนกลับได้ แต่ไม่ได้หมายถึงผ่านการทดสอบ |
| TESTED | รันทดสอบจริง พร้อมคำสั่ง สภาพแวดล้อม ผลลัพธ์ และข้อผิดพลาด |
| VALIDATED | มีหลักฐานอิสระหรือหลักฐานที่เกี่ยวข้องกับผลิตภัณฑ์รองรับการใช้งานตามขอบเขต |
| HOLD | ติดเงื่อนไขสิทธิ์ ความปลอดภัย แหล่งกำเนิด ต้นทุน หรือการอนุมัติ |
| NOT YET VERIFIED | ยังไม่มีหลักฐานเพียงพอในข้อมูลที่ตรวจสอบ |
| REJECTED | ไม่อนุญาตหรือยุติ พร้อมบันทึกเหตุผล |

ทุกสถานะต้องมีลิงก์หลักฐาน ห้ามเปลี่ยนสถานะจากความตั้งใจหรือชื่อ PR เพียงอย่างเดียว

## 2. สถานะหลักฐานที่ตรวจสอบได้ ณ 16 ธันวาคม 2026

| ด้าน | หลักฐานที่มี | สถานะและขอบเขต |
|---|---|---|
| ผลิตภัณฑ์ 6 รายการ / หัวข้อวิจัย 12 หัวข้อ | มีทะเบียนผลิตภัณฑ์ ระเบียบวิธีวิจัย 12 หัวข้อ และทะเบียนช่องว่าง | DOCUMENTED |
| แผนยกระดับข้ามผลิตภัณฑ์ | มีแผนระบบวิศวกรรม 12 ระบบและลำดับ P0–P7 | DOCUMENTED |
| นโยบาย Automatic Ground Truth | มีเอกสารกำหนด synthetic geometry, simulator state, physics, sensor measurements, deterministic rules และ metadata; ไม่ใช้ human annotation หรือ pseudo-labels | DOCUMENTED; ต้องตรวจสอบ generator/exporter รายหัวข้อ |
| C01 synthetic baseline | PR #134 รายงาน unit tests จาก synthetic fixtures ในเครื่องผ่าน 9 รายการ; ยังไม่มีข้อมูล C01 จริงที่อนุมัติหรือการทดลอง real-data | มีหลักฐานทดสอบเฉพาะส่วน ไม่ใช่โมเดลที่ผ่านการยืนยัน |
| C01 counterfactual tests | โค้ด merge ใน PR #142 แต่บันทึก PR ระบุว่ายังไม่ได้รันทดสอบ | IMPLEMENTED; NOT YET VERIFIED |
| Defensive runtime security | โค้ดและ tests merge ใน PR #147 แต่บันทึก PR ระบุว่ายังไม่ได้รัน synthetic tests | IMPLEMENTED; NOT YET VERIFIED |
| Evidence ledger / passport | PR #148 ยังเป็น open draft; ออกแบบแบบ in-memory เท่านั้น | ยังไม่ใช่ระบบหลักฐานที่ใช้งานจริง |
| Automatic labeling / LoRA | PR #145 merge เฉพาะเอกสาร protocol; ยังไม่มีหลักฐาน labels หรือ LoRA runs ครบทุกหัวข้อ | DOCUMENTED |
| LoRaWAN | PR #146 merge เอกสาร communication layer; ยังไม่มีหลักฐานติดตั้งหรือทดสอบ hardware/network | DOCUMENTED |
| การค้นหาชุดข้อมูล | มีทะเบียน candidate และบันทึกการค้นหาแหล่งข้อมูล | DISCOVERY ONLY |
| การอนุมัติสิทธิ์ / ดาวน์โหลดชุดข้อมูล | ยังไม่พบหลักฐานการอนุมัติรายไฟล์และ corpus ที่ดาวน์โหลดเพื่อฝึกอย่างครบถ้วน | HOLD / NOT YET VERIFIED |
| Model training และ checkpoints | ยังไม่มีหลักฐาน end-to-end training และ checkpoint ที่อนุมัติ | NOT YET VERIFIED |
| Benchmark อิสระ 12 หัวข้อ | ยังไม่มีหลักฐาน benchmark ครบทั้ง 12 หัวข้อที่ผ่านการทบทวนอิสระ | NOT YET VERIFIED |
| Prototype และ field validation | ยังไม่มีหลักฐาน prototype จริงหรือการทดสอบภาคสนามรายผลิตภัณฑ์ | NOT YET VERIFIED |
| ลูกค้าและธุรกิจ | ยังไม่มีหลักฐาน customer acceptance, sales, manufacturing readiness หรือ unit economics | NOT YET VERIFIED |

เอกสารอ้างอิง: [PR #134](https://github.com/Pui89/PUI89-Research/pull/134), [PR #142](https://github.com/Pui89/PUI89-Research/pull/142), [PR #145](https://github.com/Pui89/PUI89-Research/pull/145), [PR #146](https://github.com/Pui89/PUI89-Research/pull/146), [PR #147](https://github.com/Pui89/PUI89-Research/pull/147), [PR #148](https://github.com/Pui89/PUI89-Research/pull/148)

## 3. ทะเบียนงานหลักที่ต้องดำเนินการ

สถานะเริ่มต้นอ้างอิงหลักฐานใน repository ที่ตรวจสอบได้ ไม่ได้คาดเดางานที่อาจเกิดขึ้นนอก repository

| ID | ลำดับ | งาน / การดำเนินการถัดไป | หลักฐานเมื่อเสร็จ | สถานะเริ่มต้น |
|---|---:|---|---|---|
| GOV-01 | P0 | รักษาทะเบียนผลิตภัณฑ์ 6 รายการและหัวข้อ 12 หัวข้อให้เป็นมาตรฐาน รวมถึงชื่อ AI NOMAD Paper 2 ที่ยังค้นคืนไม่ได้ | ลิงก์เอกสารมาตรฐาน ไม่มีผลิตภัณฑ์/หัวข้อซ้ำ และระบุชื่อที่ขาดอย่างชัดเจน | DOCUMENTED |
| GOV-02 | P0 | สร้างดัชนีหลักฐานเดียว เชื่อม requirement, PR, dataset, model, tests และ decisions | ดัชนีตรวจสอบย้อนกลับได้และมีประวัติสถานะ | PARTIAL — PR #148 ยังเป็น draft และ in-memory |
| GOV-03 | P0 | ใช้คำจำกัดความสถานะเดียวกันทุก repository | สถานะตรงกับหลักฐานและไม่มีการกล่าวอ้างเกินจริง | DOCUMENTED; รอตรวจการใช้งานจริง |
| DATA-01 | P0 | ค้นหาแหล่งข้อมูลทั่วโลกสำหรับ 12 หัวข้อ โดยไม่ถือว่าการเข้าถึงหน้าเว็บเท่ากับมีสิทธิ์ใช้ | Candidate register มี URL, ไฟล์, ความเหมาะสมและวันที่ค้นพบ | DISCOVERY ONLY |
| DATA-02 | P0 | ตรวจสิทธิ์ commercial AI training/adaptation, privacy, provenance, origin/control และข้อจำกัดการเผยแพร่รายไฟล์ | ใบอนุญาต รุ่น เงื่อนไข ที่มา privacy review, SHA-256 และผู้อนุมัติรายไฟล์ | HOLD จนกว่าจะผ่าน |
| DATA-03 | P0 | ดาวน์โหลดเฉพาะไฟล์ที่อนุมัติผ่านช่องทางฟรีและถูกต้อง แล้ว quarantine และ hash | Download manifest, file hashes, archive scan และ quarantine record | NOT YET VERIFIED |
| GT-01 | P0 | บังคับใช้นโยบาย no human annotation, no pseudo-labels, AI prediction ไม่ใช่ GT และข้อมูลไม่พอให้เป็น UNKNOWN | Policy version และแหล่ง ground truth รายหัวข้อ | DOCUMENTED |
| GT-02 | P1 | ตรวจสอบ deterministic label generators และ independent reference exporters รายหัวข้อ | โค้ด generator/exporter, deterministic fixtures, disagreement checks และผลทดสอบจริง | PARTIAL / ยังไม่ยืนยันครบ 12 หัวข้อ |
| MOD-01 | P1 | จัดทำ model registry ระบุรุ่น ใบอนุญาต แหล่งกำเนิด/การควบคุม ฮาร์ดแวร์และงานที่ใช้ | Model manifest และหลักฐานอนุมัติรายโมเดล | มี candidate mapping; การอนุมัติยังไม่ยืนยัน |
| MOD-02 | P1 | ตรวจสอบ local inference บนอุปกรณ์ที่อนุญาตและไม่มีค่าใช้จ่าย | Log inference, input/output, latency, RAM/CPU/GPU และ failure records | NOT YET VERIFIED |
| TRN-01 | P1 | ฝึกโมเดลเมื่อผ่านสิทธิ์ข้อมูล/โมเดลและ compute gates แล้วเท่านั้น | Dataset hashes, code/config, seed, environment, resource log, checkpoint hash และ report | HOLD |
| EVAL-01 | P1 | ทำ C01 synthetic baseline และ counterfactual evaluation ให้ครบ | Test report, baselines, metrics, ablations, robustness และ limitations | มีหลักฐาน fixture บางส่วน; full evaluation ยังไม่ยืนยัน |
| EVAL-02 | P1 | กำหนดและรัน benchmark ที่ทำซ้ำได้สำหรับ 12 หัวข้อ | Locked splits, GT, baselines, metrics, calibration, abstention, failure taxonomy และ raw results | DOCUMENTED / ยังไม่ยืนยันการรัน |
| CORE-01 | P1 | ตรวจสอบ contracts Observation, WorldState, ActionProposal และ FailureReport | Schema versions, compatibility tests และ adapter conformance | มีเอกสาร architecture; end-to-end verification รอดำเนินการ |
| CORE-02 | P1 | วัดประสิทธิภาพ orchestration และทรัพยากร | Tokens, latency, memory, compute, storage, retries และ success rate ต่อ task | NOT YET VERIFIED |
| SEC-01 | P1 | รัน defensive runtime tests และตรวจสอบ authorization boundaries | Test logs จริง, negative tests, secret-redaction checks และ independent review | Code merge แล้ว; tests ยังไม่ยืนยัน |
| SEC-02 | P1 | ทำ threat model และ privacy review รายผลิตภัณฑ์ | Threat model, attack surface, mitigations, data minimization และ residual risks | เอกสารบางส่วน; รอทบทวนรายผลิตภัณฑ์ |
| SYS-01 | P1 | จัดทำ requirements และ operating design domain ของผลิตภัณฑ์ทั้ง 6 | Requirements ที่วัดได้ exclusions, interfaces และ requirement-to-test traceability | สถานะคละกัน ต้องตรวจเอกสารรายผลิตภัณฑ์ |
| SIM-01 | P2 | กำหนด use case ของ simulation/digital twin ก่อนสร้างระบบจำลองละเอียด | Calibrated parameters, simulator validation plan และข้อจำกัด sim-to-real | PROPOSED / NOT YET VERIFIED |
| SAFE-01 | P1 | วิเคราะห์อันตรายของผลิตภัณฑ์กายภาพแต่ละรายการและคงขอบเขต AI advisory | Hazard log, safety requirements, independent interlocks, safe-state และ test protocol | NOT YET VERIFIED |
| HW-01 | P2 | ตรวจสอบ sensor, compute, power, thermal, mechanical และ BOM | Hardware architecture, origin/control checks และงบทรัพยากรที่วัดได้ | NOT YET VERIFIED |
| PHYS-01 | P2 | กำหนด bench test และ controlled field test แบบเป็นขั้นตอน | Test setup ที่อนุมัติ, risk review, เครื่องมือ calibration, logs และ acceptance report | NOT YET VERIFIED |
| MFG-01 | P3 | ประเมินการผลิต การประกอบ การซ่อมและ supply chain | BOM, supplier due diligence, tolerances, service plan และ cost assumptions | NOT YET VERIFIED |
| REG-01 | P3 | ตรวจมาตรฐาน กฎหมายและเส้นทาง certification ตามผลิตภัณฑ์และตลาด | Compliance matrix พร้อมแหล่งข้อมูลที่เชื่อถือได้และหลักฐานที่ต้องใช้ | NOT YET VERIFIED |
| BIZ-01 | P3 | ตรวจสอบปัญหาผู้ใช้และ intended use โดยไม่กล่าวอ้างว่ามีลูกค้าแล้ว | Research protocol, consent และสรุปผลแบบไม่ระบุตัวบุคคล | NOT YET VERIFIED |
| BIZ-02 | P3 | จัดทำ unit economics และต้นทุนเบื้องต้น | BOM assumptions, operating costs, maintenance, price scenarios และ sensitivity | NOT YET VERIFIED |
| PUB-01 | P1 | ทำ C01 ให้ครบวงจรการวิจัยก่อนขยาย manuscript หลายหัวข้อ | Literature gap, hypotheses, methods, executed results, statistics, limitations, reproducibility และ independent review | IN PROGRESS; ยังไม่ยืนยันความพร้อมส่ง |

## 4. เกณฑ์วิศวกรรมขั้นต่ำของผลิตภัณฑ์ทั้ง 6

| ผลิตภัณฑ์ | หลักฐานขั้นต่ำก่อนกล่าวอ้างความพร้อม |
|---|---|
| Coconut Harvest AI | วิเคราะห์ reach/workspace และ stability; benchmark fruit/bunch perception; ออกแบบ cutting/handling แบบมี guard; human authorization; controlled orchard test |
| PUI89 Sentinel | Terrain/foothold GT; locomotion/stability/recovery tests; actuator-health monitoring; emergency stop และ supervised safety |
| AI HOME | Privacy threat model; identity-free presence/event protocol; local/offline behavior; false alarm/missed event tests; safe navigation และ user override |
| AI NOMAD | Wheel/terrain และ traction tests; ramp/threshold/payload stability; safe stop/follow; battery และ serviceability evidence |
| PUI89 AI Global SUV | Vehicle/system requirements; road/flood benchmark; warning calibration; automotive safety/cybersecurity; ห้าม AI สั่ง steering/throttle/brake |
| AI Step-Through Scooter | Wet-road/flood measurement; warning lead-time และ false-warning tests; powertrain/electrical/water-ingress safety; ห้าม AI สั่ง steering/throttle/brake |

ห้ามเปลี่ยน gate เป็น TESTED หรือ VALIDATED จนกว่าจะรันทดสอบจริงและเชื่อมโยงหลักฐานแล้ว

## 5. ลำดับ dependency และเงื่อนไขหยุด

1. **สิทธิ์ก่อนดาวน์โหลด/ฝึก:** หากสิทธิ์ commercial use, AI training/adaptation, privacy, provenance หรือ origin/control ไม่ชัดเจน ให้ HOLD
2. **Ground truth ก่อนประเมินโมเดล:** ต้องกำหนด GT อิสระและ UNKNOWN ก่อนให้คะแนน prediction
3. **Baseline ก่อนความซับซ้อน:** เริ่มจาก baseline ที่ทำซ้ำได้ก่อน ensemble, large model, LoRA หรือ sensor fusion
4. **Simulation ก่อน physical trial ที่มีความเสี่ยง:** simulation ไม่ใช่หลักฐานความปลอดภัยทางกายภาพ
5. **Safety อิสระก่อน actuation:** AI proposal ห้ามข้าม safety interlock และ human supervision
6. **หลักฐานก่อนกล่าวอ้างตีพิมพ์:** ห้ามกล่าวอ้าง novelty, performance, Q1 suitability หรือ field readiness โดยไม่มีผลและการทบทวน
7. **Free-first:** ไม่มี paid API, subscription, cloud GPU, purchase, Kaggle, unapproved Actions, merge หรือ deployment
8. **ข้อจำกัดแหล่งกำเนิด/การควบคุมเทคโนโลยี:** ไม่ใช้ฮาร์ดแวร์ เซนเซอร์ หุ่นยนต์ compute โมเดล/weights ซอฟต์แวร์/platform dependencies และ infrastructure ที่มีแหล่งกำเนิดหรืออยู่ภายใต้การควบคุมของจีนตามนโยบาย PUI89 ส่วนสื่อภาพ/วิดีโอจากทุกประเทศรวมถึงจีนพิจารณาได้เมื่อผ่านการตรวจสิทธิ์ privacy และ provenance รายไฟล์

## 6. ลำดับดำเนินการทันที

| ลำดับ | งาน | เหตุผล | หลักฐานเมื่อเสร็จ |
|---|---|---|---|
| 1 | ตรวจ open PR และเอกสารมาตรฐาน แล้วเชื่อมทุก proposal กับ backlog ID | ป้องกันงานซ้ำและสถานะขัดแย้ง | PR-to-ID map |
| 2 | ตรวจสอบและรันคำสั่งทดสอบ synthetic/security ในเครื่องโดยไม่ใช้ Actions | ได้หลักฐาน execution จริงโดยไม่มีค่าใช้จ่าย | Command, environment, exit code และ test report |
| 3 | ทำ C01 deterministic synthetic benchmark และ report ให้ครบ | vertical slice ที่จบจริงมีค่ากว่าแผน 12 หัวข้อที่ยังไม่รัน | Reproducible benchmark package |
| 4 | ตรวจ data rights และ ground-truth gates รายหัวข้อ | ป้องกันข้อมูลใช้ไม่ได้หรือการประเมินไม่ถูกต้อง | Asset-level PASS/HOLD register และ GT matrix |
| 5 | ทำ local inference/training หนึ่งการทดลองเมื่อผ่านเงื่อนไข | วัดความเป็นไปได้ด้าน compute จริง | Resource และ model evidence |
| 6 | เพิ่ม product requirements และ safety traceability | เชื่อมงานวิจัยกับวิศวกรรมผลิตภัณฑ์ | Requirement-to-test matrix ทั้ง 6 ผลิตภัณฑ์ |

## 7. แบบฟอร์มควบคุมการเปลี่ยนแปลง

ทุกงานใหม่ต้องบันทึก ID / product / topic, ปัญหาและผลลัพธ์, priority/dependency, owner role, สถานะ, path/PR/commit, คำสั่งทดสอบและผลจริง, evidence artifact/hash, rights/privacy/origin/cost checks, ข้อผิดพลาด/ข้อจำกัด, next action/exit condition และ reviewer/date

## 8. Governance

- คงผลิตภัณฑ์ 6 รายการและหัวข้อวิจัย 12 หัวข้อเท่านั้น Shared AI Core เป็น infrastructure ไม่ใช่ผลิตภัณฑ์ลำดับที่ 7
- ใช้นโยบาย no human annotation / no pseudo-labels
- หากไม่มี ground truth อิสระ ให้ใช้ UNKNOWN/ABSTAIN
- แยก synthetic GT และ physical GT
- ห้ามแก้ default branch, merge, deploy, purchase, ใช้บริการเสียเงิน หรือเรียก GitHub Actions โดยไม่มีการอนุมัติที่ชัดเจน
- ใช้ feature branch และ PR เพื่อทบทวน; tracker นี้เป็นงานเอกสารเท่านั้น
- การเปิด PR หรือ commit ไฟล์หมายถึง DOCUMENTED/IMPLEMENTED ตามความเหมาะสม ไม่ได้พิสูจน์ tests, training, validation หรือ certification

**ข้อสรุปปัจจุบัน:** เริ่มจากการตรวจสอบชุดทดสอบแบบ zero-cost และทำ C01 vertical slice ให้ครบ ส่วนการฝึกด้วยข้อมูลจริงและการทดสอบทางกายภาพให้ HOLD จนกว่าจะผ่านเงื่อนไขหลักฐาน
