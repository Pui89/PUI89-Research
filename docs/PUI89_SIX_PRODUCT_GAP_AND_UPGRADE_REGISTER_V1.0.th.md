# PUI89 Six-Product Gap & Upgrade Register v1.0 — ทะเบียนช่องว่างและการยกระดับ

**โครงการ:** ผลิตภัณฑ์ 6 รายการ × ช่องงานวิจัย 12 หัวข้อ × Shared AI Core หนึ่งชุด  
**สถานะ:** ทะเบียนแผนงาน Proposed / Specified เท่านั้น ไม่ใช่หลักฐานการ Implement, Validate, ได้รับเงินทุน ผลิต หรือได้รับการยอมรับจากลูกค้า  
**ธรรมาภิบาล:** ผู้ก่อตั้งเป็นผู้กำกับ ใช้ Feature Branch และ Draft PR ห้ามแก้ Default Branch, Merge, Deploy, ใช้บริการเสียเงิน จัดซื้อ หรือรัน Actions ที่ไม่จำเป็นหากไม่มีการอนุมัติอย่างชัดเจน

## 1. ข้อสรุปเชิงยุทธศาสตร์

คงผลิตภัณฑ์ 6 รายการและช่องงานวิจัย 12 หัวข้อไว้ ไม่สร้างผลิตภัณฑ์ลำดับที่ 7 หรือเพิ่มช่องงานวิจัยเพื่อรองรับแนวคิดแพลตฟอร์ม ให้สร้างรากฐานที่ใช้ร่วมกันเพียงครั้งเดียว แล้วปรับใช้เฉพาะทางในแต่ละผลิตภัณฑ์ คอขวดสำคัญคือคุณภาพหลักฐาน ข้อมูลที่ตรวจสิทธิ์แล้ว ความสามารถทำซ้ำงานวิจัย เกณฑ์รับรองผลิตภัณฑ์ ความพร้อมทดสอบทางกายภาพ และการเชื่อมโยงผลวิจัยกับข้อกำหนดผลิตภัณฑ์

## 2. งานที่มีอยู่แล้ว — หลีกเลี่ยงการทำซ้ำ

ณ เวลาจัดทำทะเบียนนี้ มีงานต่อไปนี้เป็นข้อเสนอใน Draft PR ที่เปิดอยู่:
- [แผนที่ความสามารถ AI ทั้ง 6 ผลิตภัณฑ์ — PR #225](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/225): ขอบเขตความสามารถที่เสนอ
- [สถาปัตยกรรมระบบร่วม 12 ระบบ — PR #233](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/233): ชั้นระบบร่วมและสัญญาอินเทอร์เฟซ
- [กรอบ Annotation 6 ผลิตภัณฑ์/12 หัวข้อ — PR #261](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/261): ontology, QA และการแบ่งชุดข้อมูลป้องกัน leakage
- [สถาปัตยกรรม Multi-Embodiment — PR #266](https://github.com/Pui89/PUI89-Shared-AI-Core/pull/266): สถาปัตยกรรมร่วมสำหรับ Sentinel, AI HOME และ NOMAD
- [แผนแม่บท 6 ผลิตภัณฑ์ × 12 หัวข้อ — PR #25](https://github.com/Pui89/PUI89-Research/pull/25): การเชื่อมโยงผลิตภัณฑ์และงานวิจัย

ทั้งหมดเป็นข้อเสนอที่รอการทบทวน ไม่ใช่หลักฐานว่าความสามารถได้รับการ Implement แล้ว ทะเบียนนี้รวบรวมช่องว่างและลำดับการดำเนินงาน ไม่สร้างระบบซ้ำและไม่ Merge PR เหล่านั้นโดยอัตโนมัติ

## 3. ตารางช่องว่างของผลิตภัณฑ์ทั้ง 6

| ผลิตภัณฑ์ | ผลลัพธ์หลักที่ต้องพิสูจน์ | หลักฐาน/ข้อกำหนดที่ควรเร่งเติม | ขอบเขตเฉพาะผลิตภัณฑ์ |
|---|---|---|---|
| Coconut Harvest AI | ประเมินผล/ทะลายได้เชื่อถือได้และวางแผนเก็บเกี่ยวโดยมนุษย์ตรวจสอบ | คู่มือระยะความแก่จากผู้เชี่ยวชาญ; Dataset สวนที่ตรวจสิทธิ์แล้ว; ป้ายกำกับผล-ทะลาย; ground truth 3D ที่ปรับเทียบ; benchmark การนับ/การบัง; พื้นที่ทำงานแขนกลและ protocol ทดสอบแบบมีการ์ด | แขนกลลักษณะเครนจากพื้นดิน ไม่ปีนต้น ไม่ใช้สีอย่างเดียว มนุษย์อนุมัติการเก็บเกี่ยว |
| Sentinel | ตรวจสอบพื้นที่ทุกสภาพพื้นผิวภายใต้การกำกับได้อย่างมั่นคง | taxonomy พื้นผิว/จุดวางเท้า; ground truth การรบกวนและการลื่น; metric การเดิน/เสถียรภาพที่ทำซ้ำได้; protocol การล้ม/ฟื้นตัว; หลักฐานสุขภาพ actuator | หุ่นยนต์สี่ขาเพื่อการตรวจสอบ มีมนุษย์กำกับ ไม่ทำงานยาเสพติด/X-ray/บังคับใช้กฎหมาย |
| AI HOME | รับรู้พื้นที่ภายในและช่วยเหลือโดยคุ้มครองความเป็นส่วนตัว | ตารางทดสอบสภาพแวดล้อมภายใน; protocol การรับรู้คนแบบไม่ระบุตัวตน; privacy threat model; นิยามเหตุการณ์อันตราย; เกณฑ์นำทางปลอดภัย | ระยะแรกพื้นที่ส่วนกลางคอนโด ไม่ใช้ face ID ให้คะแนนผู้อยู่อาศัย บังคับใช้กฎ หรือเปิดกล้องจากระยะไกล |
| AI NOMAD | เคลื่อนที่และช่วยเหลือด้วยล้อ 4 ล้ออย่างเชื่อถือได้ | taxonomy ล้อ/พื้นผิว; การวัด slip/traction; ชุดทดสอบทางลาด/พื้นต่างระดับ; ขอบเขตน้ำหนักบรรทุก/เสถียรภาพ; เกณฑ์ระยะเดินตามและหยุดอย่างปลอดภัย | รูปทรงแนวตั้ง ล้อเล็กในตัว 4 ล้อ ไม่ใช่หุ่นยนต์สี่ขาหรือกระเป๋าเดินทางเทอะทะ |
| AI Global SUV | ให้คำแนะนำความเสี่ยงถนนจากหลักฐานและการคาดการณ์ | taxonomy สถานการณ์ถนน/น้ำท่วม; ข้อมูลเซนเซอร์/สถานะรถที่ปรับเทียบ; metric ระยะเวลาเตือนและ false warning; แผนทดสอบภูมิอากาศ/น้ำเข้า; ข้อกำหนด service diagnostics | แนวคิด SUV หรู 5 ที่นั่ง Full HEV; AI ให้คำแนะนำ ไม่สั่งพวงมาลัย/คันเร่ง/เบรก |
| AI Step-Through Scooter | แจ้งเตือนผู้ขับขี่ในถนนเปียก/น้ำท่วมอย่างมีประโยชน์ | Dataset มุมมองผู้ขับขี่; protocol ปรับเทียบความลึกน้ำ; ground truth ความเสี่ยงพื้นเปียก; metric false warning/ระยะเวลาเตือน; แผนทดสอบน้ำเข้า/การกัดกร่อน | Mild Hybrid ใช้น้ำมันเป็นหลัก; AI ให้คำแนะนำ; เป้าหมายน้ำ 20 ซม. ไม่ใช่คำแนะนำให้ขับลุยหรือสมรรถนะที่ยืนยันแล้ว |

รายการเหล่านี้เป็นช่องว่างที่ควรตรวจสอบ ไม่ใช่ข้อสรุปว่าไม่มีชิ้นงานใดอยู่ใน repository ผลิตภัณฑ์ ต้องตรวจหลักฐานจริงก่อนเปลี่ยนสถานะความพร้อม

## 4. สัญญาคุณภาพของงานวิจัย 12 หัวข้อ

คงการจัดสรร 2 หัวข้อต่อผลิตภัณฑ์ ใช้ชื่อทางการ/ชื่อที่กู้คืนได้ตามทะเบียนชื่อหลัก ห้ามแต่งหรือเปลี่ยนชื่อเพื่อให้ตารางดูครบ โดยเฉพาะ AI NOMAD Paper 2 ยังคงสถานะ **NOT RECOVERED** จนกว่าจะพบแหล่งต้นฉบับ

| Topic ID | ผลิตภัณฑ์ | เงื่อนไขคุณภาพงานวิจัย |
|---|---|---|
| C01 | Coconut | ฉลากความแก่ 4 ระยะต้องผ่านผู้เชี่ยวชาญ ใช้หลักฐานหลายลักษณะ และทดสอบกับสวนที่ไม่เคยเห็น |
| C02 | Coconut | ตรวจจับ/นับผลและทะลาย ประเมินองค์ประกอบและตำแหน่ง 3D ต้องมีป้ายกำกับการมองเห็นและ ground truth ที่ปรับเทียบ |
| S01 | Sentinel | งาน open-set anomaly/inspection ต้องนิยาม taxonomy และ protocol พร้อมวิเคราะห์ false alarm ที่เกี่ยวข้องกับภาคสนาม |
| S02 | Sentinel | Multimodal perception กลางแจ้งต้องทดสอบข้ามพื้นที่/สภาพอากาศ สุขภาพเซนเซอร์ และ uncertainty |
| H01 | AI HOME | Perception ที่คุ้มครองความเป็นส่วนตัวต้องใช้ฉลากไม่ระบุตัวตน วิเคราะห์ privacy threat และคุ้มครองผู้ผ่านทาง |
| H02 | AI HOME | Edge intelligence ต้องวัด latency, memory, power และ graceful degradation บนฮาร์ดแวร์ภายในที่อนุมัติ |
| N01 | AI NOMAD | Human-aware navigation ต้องมีสถานการณ์ระยะปลอดภัย สิ่งกีดขวาง ทางลาด และพื้นต่างระดับ พร้อม metric ที่ทำซ้ำได้ |
| N02 | AI NOMAD | เป็นแนวทางหัวข้อจนกว่าจะกู้คืนชื่อ: wheel–terrain interaction และ predictive mobility ภายใต้ความไม่แน่นอนของน้ำหนักบรรทุก/พื้นผิว ห้ามแต่งชื่อทางการ |
| V01 | Global SUV | Temporal road-hazard modelling ต้องป้องกัน leakage ระดับ sequence ประเมิน calibrated risk และ warning lead time |
| V02 | Global SUV | ECHO-Safe ต้องนิยาม self-challenge อย่างเป็นทางการ ทดสอบหลักฐานขัดแย้ง ทำ ablation และจำกัดผลลัพธ์ให้เป็นคำแนะนำ |
| M01 | Scooter | Flood/water-depth perception ต้องมี ground truth ความลึกที่ปรับเทียบ ขอบเขต uncertainty และสถานการณ์ถนนเปียก/น้ำท่วม |
| M02 | Scooter | Action-conditioned world models ต้องมี vehicle dynamics ที่ตรวจสอบได้ prediction horizons และ offline replay ก่อนเชื่อมต่อทางกายภาพ |

ทุกบทความต้องกำหนดช่องว่างวรรณกรรม คำถามวิจัยที่พิสูจน์หักล้างได้ ผลงานวิธีการ ข้อมูลที่ตรวจสิทธิ์แล้ว baseline ที่แข็งแรง ablation การวิเคราะห์สถิติ ข้อจำกัด และชุดทำซ้ำได้ การตีพิมพ์ Q1 เป็นเป้าหมาย ไม่ใช่การรับประกัน

## 5. ความได้เปรียบทางวิศวกรรมร่วม 5 ด้าน

1. **Perception Intelligence:** ความสมบูรณ์ของเซนเซอร์ การตรวจจับ แบ่งส่วน จำแนก และความเข้าใจเชิงพื้นที่
2. **World Modeling:** สถานะโลกที่อ้างอิงหลักฐาน มีเวลา ที่มา และการจัดการสถานะที่ไม่ทราบ
3. **Predictive Intelligence:** คาดการณ์สถานะ/ภัยในอนาคตพร้อมความไม่แน่นอนที่ปรับเทียบ
4. **Physical Intelligence:** อินเทอร์เฟซวางแผนเฉพาะผลิตภัณฑ์และการเชื่อมต่อเครื่องจักรภายใต้ระบบความปลอดภัยอิสระ
5. **Verification Intelligence:** สิทธิ์ การประเมิน รายงานความล้มเหลว การตรวจสอบย้อนกลับ และระดับหลักฐาน

นี่คือกลุ่มความสามารถเชิงยุทธศาสตร์ ไม่ใช่ผลิตภัณฑ์ใหม่ 5 รายการ และไม่ใช้แทนระบบวิศวกรรมร่วม 12 ระบบ

## 6. รากฐานข้ามผลิตภัณฑ์ที่ยังต้องทำให้เป็นมาตรฐาน

| รากฐาน | สิ่งส่งมอบขั้นต่ำ | หลักฐานรับรอง |
|---|---|---|
| Dataset & Rights Registry | แหล่งที่มา ใบอนุญาต/เวอร์ชันจริง คำตัดสิน commercial use แหล่งกำเนิด/การควบคุม privacy consent SHA-256 และเหตุผล HOLD/PASS ราย asset | ตรวจสอบย้อนกลับได้ ไม่มี asset ที่ยังไม่ผ่านเข้าสู่ training |
| Annotation Governance | ontology มีเวอร์ชัน คู่มือผู้ติดป้าย ตรวจสองคน/ตัดสินชี้ขาด QA sampling และ disagreement log | รายงาน inter-annotator agreement และ adjudication |
| Evaluation Benchmark | group splits ที่ล็อก baseline metrics uncertainty taxonomy ความล้มเหลวและคำสั่งทำซ้ำ | รันซ้ำพร้อม environment/configuration และผลดิบ |
| Shared AI Contracts | schema มีเวอร์ชันสำหรับ Observation, WorldState, ActionProposal, FailureReport พร้อม compatibility tests | schema/contract tests และหลักฐาน adapter conformance |
| Safety & Cybersecurity | hazard analysis, threat model, permissions, safe-hold, privacy และ update controls | การทบทวนอิสระและผลทดสอบที่บันทึกไว้ |
| Edge/Hardware Profile | แผนที่เซนเซอร์ การจัดสรร CPU/GPU/NPU/MCU งบ latency/memory/power/thermal ต่อผลิตภัณฑ์ | การวัดบนฮาร์ดแวร์เป้าหมายที่อนุมัติ |
| Product Acceptance | งานผู้ใช้ operating design domain ข้อกำหนดวัดผลได้ serviceability และ maintenance tests | ตารางเชื่อม requirement กับ test |
| Physical Validation | protocol bench, simulation, controlled field trial และ incident | หลักฐานแยกและลงนามสำหรับแต่ละระดับทดสอบ |

## 7. การตัดสินใจ ADD / IMPROVE / DELETE / REDUCE

### ADD — เพิ่ม
- Requirement-to-evidence traceability สำหรับทุกความสามารถผลิตภัณฑ์
- ทะเบียนสิทธิ์ Dataset, Model และ Resource แบบรวมศูนย์
- รูปแบบรายงาน Benchmark และ taxonomy ความล้มเหลวร่วม
- งบ Hardware/Compute และเกณฑ์ Serviceability ต่อผลิตภัณฑ์
- Research-to-product transfer gate: ผลบทความไม่ใช่ฟีเจอร์ผลิตภัณฑ์จนกว่าจะ Integrate และ Verify แยกต่างหาก

### IMPROVE — ปรับปรุง
- ทุก metric ต้องเฉพาะกับงานและกำหนด ground truth ก่อน training
- เพิ่มการทดสอบ generalization ข้ามสวน/พื้นที่ รอบถ่าย และสภาพแวดล้อม
- รายงาน calibration, coverage, abstention และความรุนแรงของความล้มเหลว ไม่ใช่ accuracy อย่างเดียว
- แยก Simulation, Bench, Controlled Field Test และ Product Validation
- บันทึกการทำซ้ำ: source revision, dataset version/hash, code/configuration, hardware, environment และ run artifacts

### DELETE — ตัดออกจากขอบเขตปัจจุบัน
- การอ้าง autonomy, safety, reliability, accuracy, certification หรือ customer validation โดยไม่มีหลักฐาน
- การตัดสินความแก่มะพร้าวจากสีอย่างเดียว และการอ้างนับครบเมื่อผลถูกบัง
- การให้อำนาจ AI สั่ง actuator โดยตรงในผลิตภัณฑ์ที่เป็น advisory
- โมเดล Dashboard หรือ Agent ซ้ำซ้อนที่ไม่มีคุณค่าที่วัดได้
- ทรัพยากรที่สิทธิ์ไม่ชัด non-commercial, research-only หรือ personal-use รวมถึงทรัพยากรที่ไม่ผ่านนโยบายแหล่งกำเนิด/การควบคุม

### REDUCE / DEFER — ลดหรือเลื่อน
- เลื่อน multi-camera fusion จนกว่า baseline กล้องเดียวและความจำเป็นที่วัดผลได้จะชัด
- เลื่อน digital twin ทั้งสวน/รถ จนกว่าจะมีข้อมูลที่ปรับเทียบและ use case สำหรับตรวจสอบ
- เลื่อน online learning และโมเดลที่แก้ตัวเอง ใช้ offline update ที่ควบคุมและมี regression gate
- เลื่อน ensemble ขนาดใหญ่จนกว่า baseline ที่ง่ายกว่าจะถูก benchmark
- ใช้ Evidence Dashboard กลางหนึ่งชุดและทะเบียนหลักหนึ่งชุด ไม่สร้าง tracker ซ้ำ
- ไม่ขยายผลิตภัณฑ์ 6 รายการหรือช่องงานวิจัย 12 หัวข้อเพื่อรองรับแนวคิดแพลตฟอร์ม

## 8. โอกาสระยะยาว — เป็นแนวคิดแบบมีเงื่อนไข ไม่ใช่ความสามารถปัจจุบัน

- **PUI89 PPU (Proprietary Processing Unit):** คงเป็นความทะเยอทะยานด้านสถาปัตยกรรมระยะยาว ครอบคลุมสถาปัตยกรรมประมวลผล การจัดตาราง AI compute ซอฟต์แวร์/อัลกอริทึม และการผสานฮาร์ดแวร์ เริ่มจาก reference architecture แบบ software-defined และ workload profiles ที่วัดผลได้ ไม่ได้อ้างว่ามี custom silicon ออกแบบชิป ผลิตชิป หรือเป็นเจ้าของชิปแล้ว
- **Evidence-driven Digital Twins:** พิจารณาหลังมี sensor calibration, asset identity และ physical ground truth
- **Multi-sensor Physical Intelligence:** เพิ่มเซนเซอร์เมื่อ ablation แสดงคุณค่าที่วัดได้เหนือระบบที่ง่ายกว่า
- **Verification Intelligence:** พัฒนาเครื่องมือ offline ที่ใช้ซ้ำได้สำหรับตรวจ schema, dataset provenance, benchmark reports และ regression evidence
- **Lifetime Serviceability:** กำหนด diagnostics แบบโมดูลาร์ การตรวจสอบชิ้นส่วน ขั้นตอนซ่อม และรอบบำรุงรักษาเป็นข้อกำหนดผลิตภัณฑ์

โอกาสเหล่านี้ไม่ใช่ผลิตภัณฑ์ใหม่ และต้องผ่านการทบทวนต้นทุน แหล่งกำเนิด ใบอนุญาต ความปลอดภัย และคุณค่าก่อนเริ่มพัฒนา

## 9. Roadmap การดำเนินงานตามลำดับความสำคัญ

| Priority | Work Package | เงื่อนไขออกจากระยะ |
|---|---|---|
| P0 | ตรวจสอบทะเบียนผลิตภัณฑ์ 6 รายการ ทะเบียนหัวข้อ 12 เรื่อง และ PR ที่เปิดอยู่ | แหล่งข้อมูลหลักหนึ่งชุดที่ผ่านการทบทวน และคงช่องว่างชื่อหัวข้อไว้อย่างชัดเจน |
| P1 | ข้อกำหนดผลิตภัณฑ์และ Operating Design Domain | ทุกผลิตภัณฑ์มี requirements, exclusions และ acceptance criteria ที่วัดผลได้ |
| P2 | สิทธิ์/ที่มา Dataset และคุณภาพ Annotation | PASS ราย asset ฉลากผู้เชี่ยวชาญและ split ป้องกัน leakage |
| P3 | Research Baselines และ Benchmark Protocols | baseline ทำซ้ำได้และแผนประเมินที่ล็อกไว้ทุกหัวข้อ |
| P4 | Shared Contracts และ Product Adapters | schema มีเวอร์ชันและ contract tests โดยไม่มีการข้าม safety gate |
| P5 | งบ Edge/Hardware และแผน Simulation | วัด feasibility แล้ว หรือระบุชัดว่ายังไม่ได้วัด |
| P6 | Bench และการทดสอบทางกายภาพแบบควบคุม | ชุดทดสอบได้รับอนุมัติ มี risk review และบันทึกผล/ความล้มเหลว |
| P7 | Product Validation และหลักฐานผู้ใช้ | มีหลักฐานเฉพาะผลิตภัณฑ์รองรับวัตถุประสงค์ที่ระบุ |

ห้ามเริ่ม work package ปลายทางหาก prerequisite ยังเป็น HOLD งานคู่ขนานทำได้เมื่อ dependencies, costs และ approvals เป็นอิสระจากกันเท่านั้น

## 10. ธรรมาภิบาลและสถานะโครงการ

- คงผลิตภัณฑ์ 6 รายการและช่องงานวิจัย 12 หัวข้อเท่านั้น
- Shared AI Core เป็นโครงสร้างพื้นฐาน ไม่ใช่ผลิตภัณฑ์ลำดับที่ 7
- คงชื่อ AI NOMAD Paper 2 เป็นงานค้นหาแหล่งต้นฉบับ
- ข้อกำหนด commercial-use-only, ไม่ใช้ทรัพยากรที่มีต้นกำเนิด/ควบคุมจากจีน, zero-cost-first และไม่ใช้ Kaggle ยังคงบังคับใช้
- ไม่มี paid APIs, subscriptions, cloud GPUs, purchases, deployment หรือ Actions ที่ไม่จำเป็นหากไม่มีการอนุมัติ
- ใช้ Feature Branch และ Draft PR เท่านั้น ห้ามแก้ main หรือ Merge โดยไม่มีอนุมัติ
- ใช้ Proposed / Specified / Implemented / Tested / Validated และ DOCUMENTED / IMPLEMENTED / TESTED / NOT YET VERIFIED ให้ตรงกับหลักฐาน
- เอกสารหรือ PR ที่เปิดอยู่ไม่ใช่หลักฐานการ Implement และ Simulation ไม่ใช่การ Validate ทางกายภาพ

**การตัดสินใจถัดไป:** ทบทวนทะเบียนนี้และอนุมัติขอบเขต P0/P1 ก่อนขยายงาน implementation
