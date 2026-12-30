# PUI89-Research

**โครงการวิจัยอิสระ | English · ภาษาไทย**

PUI89-Research มุ่งศึกษาปัญญาประดิษฐ์ที่อาศัยหลักฐาน ใช้ทรัพยากรอย่างเหมาะสม และมีความน่าเชื่อถือ ครอบคลุมงานวิจัยที่เชื่อมโยงกับผลิตภัณฑ์ทั้ง 6 โครงการ เป้าหมายคือพัฒนาคำถามวิจัยให้เป็นระเบียบวิธีที่ทำซ้ำได้ การทดลองที่วัดผลได้ และการรายงานหลักฐานอย่างโปร่งใส

**English:** [Read the English overview](README.md)

> **หมายเหตุสถานะ:** เนื้อหานี้เป็นทิศทางการวิจัย ไม่ใช่การยืนยันว่าการทดลองเสร็จสิ้น ผ่านการทดสอบภาคสนาม มีความพร้อมเชิงพาณิชย์ หรือพิสูจน์ความใหม่ทางวิชาการแล้ว

## ชื่อมาตรฐานของหัวข้องานวิจัยทั้ง 12 หัวข้อ

รหัส ผลิตภัณฑ์ และชื่อภาษาอังกฤษด้านล่างยึดตาม [ทะเบียนหัวข้องานวิจัยมาตรฐาน 12 หัวข้อ](docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) ตารางนี้เป็นเพียงดัชนี ไม่ใช่แหล่งกำหนดขอบเขตแทนทะเบียนหลัก โปรดอ้างอิงทะเบียนหลักสำหรับขอบเขตงานวิจัย Automatic Ground Truth และข้อจำกัดของแต่ละหัวข้อ

| รหัส | ผลิตภัณฑ์ | ชื่อหัวข้อวิจัยมาตรฐาน (ภาษาอังกฤษ) |
|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | AI-Mobile-Assistant-Robot | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | AI-Mobile-Assistant-Robot | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | PUI89 AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | PUI89 AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

N02 มีสถานะ PROPOSED / DOCUMENTED และ Novelty HOLD ส่วนหัวข้อทั้ง 12 ยังเป็นหัวข้อวิจัยที่อยู่ระหว่างดำเนินการ ไม่มีการยืนยันความใหม่ การฝึก การทดสอบ หรือการตรวจสอบกับฮาร์ดแวร์จริง


## แพลตฟอร์ม Industrial AI & Digital Twin

- [ต้นแบบ Synthetic Industrial Digital Twin](industrial_digital_twin/README.md) — สคริปต์สร้างฉาก Blender, telemetry จำลอง, anomaly baseline, MQTT → Telegraf → InfluxDB → Grafana และชุดทดสอบ Python โดยสถานะ runtime ยัง NOT YET VERIFIED


- [มาตรฐานสถาปัตยกรรม PUI89 Industrial AI & Digital Twin Platform v1.0](docs/PUI89_INDUSTRIAL_AI_DIGITAL_TWIN_PLATFORM_V1.0.th.md) — สถาปัตยกรรมร่วม 3D Digital Twin, SCADA/HMI, Industrial Connectivity, AI Analytics, สัญญาข้อมูล ระดับความเที่ยงตรงของ Twin ขอบเขต Safety/Cybersecurity และเกณฑ์ตรวจสอบ G0–G5 สำหรับผลิตภัณฑ์ทั้ง 6 และหัวข้องานวิจัยมาตรฐาน 12 หัวข้อ
- [English version](docs/PUI89_INDUSTRIAL_AI_DIGITAL_TWIN_PLATFORM_V1.0.md).

สถานะ: DOCUMENTED / PROPOSED เป็นการเปลี่ยนแปลงเอกสารเท่านั้น ยังไม่มีการเชื่อมโรงงานจริง การควบคุมเครื่องจักร การตรวจสอบทางกายภาพ หรือการรับรอง

## ความสามารถ Shared AI Core — Single-Image 3D Engineering Intelligence

- [ข้อกำหนดภาษาไทย](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_ENGINEERING_INTELLIGENCE_V0.1.th.md) · [English specification](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_ENGINEERING_INTELLIGENCE_V0.1.md) — การสร้าง 3 มิติจากภาพพร้อมประเมินความน่าเชื่อถือ Automatic Ground Truth จาก CAD การตรวจวัดมิติ ความไม่แน่นอน การเชื่อมโยงผลิตภัณฑ์ทั้ง 6 และด่านตรวจสอบ **จัดทำเอกสารและ Implement Synthetic Prototype แล้ว** [โค้ด](research_tools/single_image_3d.py), [Unit Tests 11 รายการ](research_tools/test_single_image_3d.py), [ตัวอย่าง Demo](research_tools/single_image_3d_demo.py) ผลทดสอบในสภาพแวดล้อมแยก 16/16 ผ่าน และสร้างชุดทดสอบ CAD กล่องสังเคราะห์ 90 ภาพพร้อมผ่าน Grouped Leakage Audit แล้ว [บันทึกผลทดสอบ](docs/q1-publication/PUI89_SINGLE_IMAGE_3D_SYNTHETIC_BENCHMARK_RUN_2026-12-17.md) ยังไม่มีโมเดลเรียนรู้สร้าง 3 มิติจากภาพ การฝึกโมเดล การตรวจชิ้นงานจริง หรือผล CI

## งานวิจัยทั้ง 6 โครงการ

### 01 — Coconut Harvest AI
**คอมพิวเตอร์วิทัศน์ทางการเกษตรและการจำแนกกลุ่มลักษณะภายนอกของมะพร้าว** ศึกษาการจำแนกกลุ่มลักษณะภายนอกจากภาพ คุณภาพชุดข้อมูล Automatic Ground Truth และการประเมินผล และการประมวลผลด้วยโมเดลขนาดเล็กบน CPU

### 02 — PUI89 Sentinel — All-Terrain Inspection Robot Dog
**การรับรู้ข้อมูลหลายรูปแบบ AI ที่คำนึงถึงหลักฐาน และระบบสนับสนุนการตัดสินใจ** ศึกษาการใช้ข้อมูลหลายรูปแบบที่ได้รับอนุญาต การสื่อสารความไม่แน่นอน การรักษาที่มาของหลักฐาน และการตรวจสอบโดยมนุษย์ โดยต้องกำหนดขอบเขตของแต่ละการศึกษาและตรวจสอบสิทธิ์ข้อมูลก่อนใช้งาน

**ขอบเขตที่ไม่รวม:** งานตรวจจับและคัดกรองยาเสพติด ชุดข้อมูลที่เกี่ยวข้อง การคัดกรองด้วย X-ray และงานวิจัยสเปกตรัมทางนิติวิทยาศาสตร์ที่เกี่ยวข้อง ไม่อยู่ในขอบเขตงานวิจัยที่ดำเนินการอยู่

### 03 — PUI89 AI HOME — Indoor Assistance Robot
**หุ่นยนต์ช่วยเหลือภายในอาคารและ AI ที่ทำงานร่วมกับระบบกายภาพอย่างน่าเชื่อถือ** ศึกษาการรับรู้ภายในอาคาร การทำความเข้าใจสภาพแวดล้อม การช่วยเหลือที่คำนึงถึงมนุษย์ การเสนอการกระทำอย่างปลอดภัย และการทำงานที่เชื่อถือได้ของหุ่นยนต์เคลื่อนที่ขนาดกะทัดรัด

### 04 — PUI89 AI-Mobile-Assistant-Robot — Compact Four-Wheel Mobile Assistant
AI-Mobile-Assistant-Robot มีหัวข้อวิจัยที่อยู่ในทะเบียนปัจจุบัน 2 หัวข้อ ได้แก่ **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data** และ **N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage** โดย N02 ยังเป็น PROPOSED / DOCUMENTED และ Novelty HOLD ตาม Canonical Registry

### 05 — PUI89 AI Global SUV
**AI สำหรับการเดินทาง การรับรู้สภาพแวดล้อมของยานยนต์ และความปลอดภัย** ศึกษาการทำความเข้าใจฉากถนน การรับรู้สิ่งกีดขวางและอันตราย บริบทแวดล้อม ระบบแจ้งเตือน และ Edge AI ที่เชื่อถือได้ งานวิจัยนี้ไม่ได้หมายถึงการควบคุมพวงมาลัย คันเร่ง หรือเบรกโดยอัตโนมัติ

### 06 — PUI89 AI Step-Through Scooter
**AI สนับสนุนการเดินทางด้วยยานยนต์สองล้อและความปลอดภัยทางถนน** ศึกษาข้อมูลสนับสนุนผู้ขับขี่ การรับรู้ถนนและสิ่งกีดขวาง การแจ้งเตือนสภาพแวดล้อม การติดตามสภาพยานยนต์ และ Edge AI งานวิจัยนี้ไม่ได้หมายถึงการควบคุมคันเร่ง พวงมาลัย หรือเบรกโดยอัตโนมัติ

## ทะเบียนผลิตภัณฑ์มาตรฐาน

- [Canonical Product Register — English](docs/CANONICAL_PRODUCT_REGISTER.md)
- [ทะเบียนผลิตภัณฑ์ฉบับภาษาไทย](docs/CANONICAL_PRODUCT_REGISTER.th.md)

ทะเบียนนี้กำหนดตัวตนผลิตภัณฑ์ปัจจุบันทั้ง 6 รายการ ขอบเขตแพลตฟอร์มร่วม งานในอดีตที่ยุติแล้ว และหลักเกณฑ์การรายงานสถานะหลักฐาน โดยไม่ได้กล่าวอ้างว่าผลิตภัณฑ์ถูกสร้างหรือผ่านการตรวจสอบแล้ว

## เอกสารอ้างอิงหลักของงานวิจัย 12 หัวข้อ

- [ทะเบียนหัวข้องานวิจัยมาตรฐาน 12 หัวข้อ](docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) — แหล่งอ้างอิงหลักของรหัส ผลิตภัณฑ์ ชื่อ และขอบเขตหัวข้อ
- [ระเบียบวิธีวิจัยมาตรฐาน 12 หัวข้อ v1.1](docs/q1-publication/PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md) — กลยุทธ์ข้อมูลสังเคราะห์ Automatic Ground Truth, baseline, metrics, ablation และขอบเขตของแต่ละหัวข้อ
- [รายงานตรวจสอบความสอดคล้อง 12 หัวข้อ](docs/q1-publication/PUI89_FULL_12_TOPIC_CONSISTENCY_AUDIT_20261220.md) — งานเอกสารที่ดำเนินการแล้วและรายการตรวจสอบที่ยังเหลือ

## ระเบียบวิธีวิจัยร่วมกัน

แต่ละโครงการควรจัดทำและบันทึกข้อมูลต่อไปนี้:
1. การทบทวนวรรณกรรมและสถานะองค์ความรู้ปัจจุบัน
2. ช่องว่างงานวิจัยที่เฉพาะเจาะจงและทดสอบได้ โดยไม่ตั้งสมมติฐานว่ามีความใหม่แล้ว
3. ที่มาของข้อมูล เจ้าของ ใบอนุญาต สิทธิ์การใช้งาน และข้อจำกัด
4. คำถามวิจัย ระเบียบวิธี วิธีเปรียบเทียบ ตัวชี้วัด การแบ่งชุดข้อมูล และฮาร์ดแวร์
5. ผลการประเมิน ความไม่แน่นอน กรณีล้มเหลว และข้อจำกัด
6. เอกสารสำหรับทำซ้ำการทดลองตามขอบเขตสิทธิ์ที่อนุญาต
7. การแยกแนวคิด สมมติฐาน แผนการทดลอง ผลที่วัดได้ และหลักฐานที่ผ่านการตรวจสอบอย่างชัดเจน

## นโยบายการตีพิมพ์และการใช้ข้อมูลอย่างรับผิดชอบ

- ไม่กล่าวอ้างประสิทธิภาพ ความปลอดภัย การใช้งานภาคสนาม หรือความพร้อมเชิงพาณิชย์โดยไม่มีหลักฐาน
- ไม่รับประกันความใหม่ทางวิชาการหรือระดับวารสาร Q1 การตีพิมพ์ขึ้นอยู่กับงานที่เสร็จสมบูรณ์และการพิจารณาโดยผู้ทรงคุณวุฒิ
- ต้องตรวจสอบใบอนุญาตและสิทธิ์ของชุดข้อมูล รูปภาพ โมเดล โค้ด และสิ่งพิมพ์จากบุคคลที่สาม
- ห้ามเผยแพร่ข้อมูลส่วนบุคคล ข้อมูลลับ ข้อมูลจำกัดสิทธิ์ หรือข้อมูลที่ไม่ได้รับอนุญาต
- การเข้าถึงชุดข้อมูลหรือโมเดลไม่ได้หมายความว่าได้รับอนุญาตให้เผยแพร่ต่อโดยอัตโนมัติ
- บันทึกข้อจำกัดและที่มาของข้อมูลในทุกการศึกษา

## สถานะโครงการ

การปรากฏชื่อโครงการในหน้านี้หมายถึงเป็นส่วนหนึ่งของพอร์ตงานวิจัยเท่านั้น ไม่ได้หมายความว่าการทดลองเสร็จสมบูรณ์หรือพร้อมส่งตีพิมพ์ จะเพิ่มรายละเอียดรายโครงการเมื่อผ่านการทบทวนขอบเขต วิธีวิจัย สิทธิ์ และหลักฐานแล้ว

## ระบบสนับสนุนการตีพิมพ์งานวิจัย

- [แผนวิจัยแบบครบวงจรทั้ง 6 โครงการ (End-to-End)](docs/q1-publication/end-to-end/README.md) — แผนรายโครงการตั้งแต่ทบทวนวรรณกรรม ค้นหาภาพจริงทั่วโลก ตรวจสอบสิทธิ์ แบ่ง Train/Validation/Test ทดลอง วิเคราะห์สถิติ เชื่อมต่อ Shared AI Core จนถึงเตรียมต้นฉบับ
- [เทคโนโลยีล่าสุดและแผนผังโมเดลทั้ง 6 โครงการ](docs/q1-publication/TECHNOLOGY_BASELINE_AND_MODEL_MAP.md) — สรุปเทคโนโลยีที่ระบุใน Repository โมเดลที่อยู่ระหว่างพิจารณา เซนเซอร์ ระบบหุ่นยนต์/จำลองสถานการณ์ สถานะ และแนวทางทดลองวิจัยของทั้ง 6 โครงการ
- [แนวทางตรวจสอบและ Benchmark ระบบรับรู้ 360 องศา](docs/q1-publication/360_DEGREE_PERCEPTION_VALIDATION_PROTOCOL.md) — การวัดพื้นที่ครอบคลุม Calibration, Sensor Fusion, Fault Injection, ตัวชี้วัดทั้ง 6 โครงการ และการทดสอบ Edge AI
- [แผนการพัฒนาด้วยเทคโนโลยี Free/Open Source](docs/q1-publication/FREE_OPEN_SOURCE_IMPLEMENTATION_PLAN.md) — แผนวิจัย Q1 แยก 6 เรื่อง เครื่องมือที่แนะนำ วิธีเปรียบเทียบ Ablation ตัวชี้วัด และขั้นตอนการพัฒนา
- [เครื่องมือวิจัยขนาดเล็ก](research_tools/README.md) — เครื่องมือตรวจสอบ Data Leakage และบันทึกการทดลองที่ไม่ต้องติดตั้งไลบรารีภายนอก
- [แนวทางผลิตวิดีโอภายในเครื่องด้วย FreeCut](docs/FREECUT_LOCAL_VIDEO_PRODUCTION_WORKFLOW.md) — Workflow ตัดต่อวิดีโอผ่าน Browser แบบ Local-first สำหรับสื่อวิจัยและผลิตภัณฑ์ทั้ง 6 รายการ โดยแยกจากหลักฐานวิจัย เครื่องมือทดลอง และการตรวจสอบผล
- [โครงการเตรียมผลงานวิจัยเพื่อส่งวารสาร Q1](docs/q1-publication/README.md) — ขั้นตอนและเกณฑ์หลักฐานร่วมสำหรับทั้ง 6 โครงการ
- [กรอบการศึกษาวิจัยทั้ง 6 โครงการ](docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md) — คำถามวิจัย วิธีทดลอง Baseline ตัวชี้วัด และขอบเขตการตรวจสอบ
- [มาตรฐานต้นฉบับและสถิติ](docs/q1-publication/MANUSCRIPT_AND_STATISTICAL_STANDARD.md) — การทบทวนวรรณกรรม การออกแบบสถิติ การทำซ้ำผล จริยธรรม และการตรวจสอบวารสาร
- [เหตุผลในการทำวิจัย เป้าหมาย Q1 และคลังเอกสารอ้างอิง](docs/q1-publication/WHY_Q1_AND_REFERENCE_LIBRARY.md) — เหตุผลของแต่ละหัวข้อ ช่วงเวลาเตรียม Q1 และลิงก์ DOI/แหล่งข้อมูล
- [บทเรียนวิจัยและกรอบผู้ร่วมวิจัย](docs/q1-publication/LECTURES_AND_RESEARCH_TEAM.md) — บทเรียนภาษาง่าย บทบาทผู้เชี่ยวชาญ และมาตรฐานผู้ร่วมวิจัย
- [แนวทางภาพจริงและชุดข้อมูลทั่วโลก](docs/q1-publication/GLOBAL_IMAGE_DATA_AND_TRAIN_TEST_PROTOCOL.md) — การค้นหาแหล่งภาพทั่วโลก การตรวจสิทธิ์รายไฟล์ Automatic Ground Truth และการแบ่ง Train/Test เพื่อป้องกัน Data Leakage
- [สถานะวิจัยรายเดือนและรายปี](docs/q1-publication/RESEARCH_STATUS_AND_MONTHLY_LOG.md) — ภาพรวมที่ระบุวันที่ สถานะหลักฐาน และแบบบันทึกความก้าวหน้า
- [การเชื่อมต่อ Shared AI Core](docs/q1-publication/SHARED_AI_CORE_INTEGRATION.md) — สัญญาข้อมูลที่ตรึงเวอร์ชัน หลักเกณฑ์โมเดล PUI89 และการประเมินภาษาไทย
- [แม่แบบบันทึกการทดลอง](docs/q1-publication/EXPERIMENT_RECORD_TEMPLATE.md) — บันทึกเวอร์ชันและหลักฐานของทุกการทดลอง
- [JSON Schema สำหรับบันทึกการทดลอง](schemas/research-experiment.schema.json) — โครงสร้างข้อมูลมาตรฐานที่เครื่องอ่านได้
- [Q1 Experiment Record Schema](research_tools/experiment_record.schema.json) — โครงสร้างข้อมูลที่บันทึกโมเดล ใบอนุญาต การแบ่งชุดข้อมูล ฮาร์ดแวร์ ประสิทธิภาพ Ablation และกรณีล้มเหลว

- [กรอบ BOM และต้นทุนต้นแบบทั้ง 6 ผลิตภัณฑ์](docs/PROTOTYPE_BOM_AND_COST_FRAMEWORK.th.md) — หมวดส่วนประกอบ หลักฐานประเทศต้นกำเนิด/ใบเสนอราคา แบบฟอร์มต้นทุน และหลักเกณฑ์ป้องกันการนับซ้ำ โดยราคาที่ยังไม่ตรวจสอบให้ระบุ TBD

## เกี่ยวกับโครงการ

PUI89-Research เป็นโครงการวิจัยอิสระ ชื่อโครงการใช้ระบุทิศทางการวิจัยเท่านั้น ไม่ได้หมายถึงบริษัทที่จดทะเบียน ความเกี่ยวข้องกับสถาบัน การรับรองจากหน่วยงาน หรือความสามารถของผลิตภัณฑ์ที่ผ่านการตรวจสอบแล้ว หากมีคำถามหรือพบข้อผิดพลาดเกี่ยวกับงานวิจัย สามารถใช้แท็บ Issues ของ GitHub ได้


## การตรวจสอบคุณสมบัติด้านสภาพแวดล้อม วัสดุ และความปลอดภัยของผลิตภัณฑ์

งานวิจัยของผลิตภัณฑ์ทั้ง 6 รายการอ้างอิง [กรอบ PUI89 Six-Product Environmental, Material & Safety Qualification](https://github.com/Pui89/PUI89-Shared-AI-Core/blob/main/docs/standards/PUI89_SIX_PRODUCT_ENVIRONMENTAL_MATERIAL_SAFETY_QUALIFICATION_V1.0.th.md) ระดับการป้องกันน้ำ/ฝุ่น วัสดุที่เสนอ ข้อกำหนดด้านไฟ/แบตเตอรี่ และประตูการทดสอบเฉพาะผลิตภัณฑ์เป็นข้อกำหนดวิจัยที่เสนอ จนกว่าจะระบุฮาร์ดแวร์จริงและทดสอบโดยมีหลักฐาน การอ้างอิงนี้ไม่ได้ยืนยันสมรรถนะทางกายภาพหรือการรับรอง


## อัปเดตพอร์ตงานวิจัย — 28 พฤศจิกายน 2026

กิจกรรมล่าสุดใน Repository ยืนยันว่ามีการ Merge ทะเบียนผลิตภัณฑ์ 6 รายการ เอกสารอ้างอิงด้านสิ่งแวดล้อม/วัสดุ/ความปลอดภัย งานทบทวนวรรณกรรมเบื้องต้นของ Coconut Harvest AI และ workflow การสื่อสารด้วย FreeCut แล้ว ส่วนกรอบการรับรู้รอบทิศทาง 360 องศาและ protocol การตรวจสอบยืนยันก็ Merge แล้วเช่นกัน ขณะที่สถาปัตยกรรม Hybrid End-to-End Multimodal AI ยังเป็น Pull Request ที่เปิดรอการทบทวน จึงยังไม่นับเป็น baseline ที่ได้รับการยอมรับหรือ Merge แล้ว

- งานที่ Merge แล้ว: [PR #6](https://github.com/Pui89/PUI89-Research/pull/6), [PR #7](https://github.com/Pui89/PUI89-Research/pull/7), [PR #9](https://github.com/Pui89/PUI89-Research/pull/9), [PR #10](https://github.com/Pui89/PUI89-Research/pull/10), [PR #11](https://github.com/Pui89/PUI89-Research/pull/11), [PR #12](https://github.com/Pui89/PUI89-Research/pull/12)
- อยู่ระหว่างทบทวน: [PR #8 — สถาปัตยกรรม Hybrid End-to-End Multimodal AI](https://github.com/Pui89/PUI89-Research/pull/8)
- รายการเหล่านี้เป็นความคืบหน้าด้าน Repository และเอกสาร ไม่ใช่หลักฐานว่าการทดลองเสร็จสิ้น มีผล benchmark ของโมเดล ผสานฮาร์ดแวร์ ทดสอบภาคสนาม หรือได้รับการรับรองแล้ว

**ขอบเขตพอร์ต:** ผลิตภัณฑ์ที่ดำเนินการอยู่มี 6 รายการเท่านั้น Shared AI Core เป็นโครงสร้างพื้นฐานร่วม ไม่ใช่ผลิตภัณฑ์ลำดับที่ 7 ส่วน Extreme Flood Rescue AI และขอบเขตงานคัดกรองยาเสพติด/X-ray ของ Sentinel ในอดีตไม่อยู่ในพอร์ตปัจจุบัน


## กรอบกำกับดูแลงานวิศวกรรมสำหรับผลิตภัณฑ์ทั้ง 6 (28 พฤศจิกายน 2026)

- [กรอบกำกับดูแลงานวิศวกรรม PUI89 ทั้ง 6 ผลิตภัณฑ์](docs/PUI89_SIX_PRODUCT_ENGINEERING_GOVERNANCE_V1.0.th.md) — ข้อกำหนดร่วม การอนุมัติโดยมนุษย์ ระดับหลักฐาน ความพร้อมด้านการผลิต มาตรฐาน เครื่องมือ/โมเดลฟรี และการควบคุมการเปลี่ยนแปลง
- [English version](docs/PUI89_SIX_PRODUCT_ENGINEERING_GOVERNANCE_V1.0.md).

เอกสารนี้เป็นกรอบกำกับดูแลที่เสนอ ไม่ใช่หลักฐานว่าผลิตภัณฑ์ปลอดภัย ได้รับการรับรอง ผู้ผลิตยอมรับ ทดลองเสร็จ หรือได้รับการตอบรับตีพิมพ์


## กรอบวิศวกรรมหลักของ PUI89

- [PUI89 Master Engineering Baseline v1.0](docs/PUI89_MASTER_ENGINEERING_BASELINE_V1.0.th.md) — กรอบวิศวกรรมร่วมสำหรับผลิตภัณฑ์ทั้ง 6 รายการ ครอบคลุมงาน AI/Perception ฮาร์ดแวร์และวัสดุ ตัวชี้วัดหลักฐาน ความปลอดภัย การทดสอบยืนยัน และ milestone
- [English version](docs/PUI89_MASTER_ENGINEERING_BASELINE_V1.0.md).


## เอกสารข้อกำหนดผลิตภัณฑ์ (PRS) — v0.1

เอกสารข้อกำหนดเสนอเพื่อให้เจ้าของโครงการทบทวน ครบทั้ง 6 ผลิตภัณฑ์ ค่า metric AI เป็นเป้าหมายวิจัยเบื้องต้น ส่วนขีดจำกัดทางกายภาพยังเป็น TBD จนกว่าจะกำหนด configuration วิเคราะห์ความเสี่ยง และอนุมัติ protocol การทดสอบ เอกสารไม่ได้ยืนยันว่ามีต้นแบบหรือผ่านการทดสอบแล้ว

| ผลิตภัณฑ์ | English PRS | ภาษาไทย |
|---|---|---|
| Coconut Harvest AI | [PRS](docs/prs/PUI89_COCONUT_HARVEST_AI_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_COCONUT_HARVEST_AI_PRS_V0.1.th.md) |
| Sentinel Robot Dog | [PRS](docs/prs/PUI89_SENTINEL_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_SENTINEL_PRS_V0.1.th.md) |
| AI HOME | [PRS](docs/prs/PUI89_AI_HOME_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_HOME_PRS_V0.1.th.md) |
| AI-Mobile-Assistant-Robot | [PRS](docs/prs/PUI89_AI_NOMAD_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_NOMAD_PRS_V0.1.th.md) |
| AI Global SUV | [PRS](docs/prs/PUI89_AI_GLOBAL_SUV_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_GLOBAL_SUV_PRS_V0.1.th.md) |
| AI Step-Through Scooter | [PRS](docs/prs/PUI89_AI_STEP_THROUGH_SCOOTER_PRS_V0.1.md) | [ข้อกำหนดภาษาไทย](docs/prs/PUI89_AI_STEP_THROUGH_SCOOTER_PRS_V0.1.th.md) |


## เมทริกซ์ความสามารถ AI และการประเมินโมเดลทั้ง 6 ผลิตภัณฑ์ — v0.1

- [เมทริกซ์ภาษาไทย](docs/PUI89_SIX_PRODUCT_AI_CAPABILITY_MODEL_EVALUATION_MATRIX_V0.1.th.md) — งาน AI รายผลิตภัณฑ์ ความต้องการภาพ/วิดีโอ กลุ่มวิธีการที่อาจใช้ Metric ระดับ Compute การจัดการความล้มเหลว การตรวจสิทธิ์/ต้นกำเนิด และประตูการทดสอบยืนยัน
- [English matrix](docs/PUI89_SIX_PRODUCT_AI_CAPABILITY_MODEL_EVALUATION_MATRIX_V0.1.md).

โมเดลและข้อมูลทุกชนิดยังเป็น Candidate จนกว่าจะตรวจสอบสิทธิ์เชิงพาณิชย์ Provenance และประเทศต้นกำเนิด/การควบคุมที่ไม่ขัดต่อนโยบาย ไม่มีการกล่าวอ้างผล Benchmark หรือการ Validate ผลิตภัณฑ์


## ทะเบียนชุดข้อมูลและหลักฐานภาพจริงทั้ง 6 ผลิตภัณฑ์ — v0.1

- [ทะเบียนภาษาไทยและขั้นตอนดำเนินงาน](docs/PUI89_SIX_PRODUCT_DATASET_REAL_IMAGE_EVIDENCE_REGISTER_V0.1.th.md).
- [English register](docs/PUI89_SIX_PRODUCT_DATASET_REAL_IMAGE_EVIDENCE_REGISTER_V0.1.md).
- CSV Template ว่างแยกตามผลิตภัณฑ์ทั้ง 6 อยู่ใน [datasets/register/](datasets/register/)

ทะเบียนนี้ยังไม่มีภาพ/วิดีโอที่จัดหามาแล้ว ต้องตรวจสิทธิ์เชิงพาณิชย์และ ML, provenance, Privacy, SHA-256, Automatic Ground Truth และ Split แยกทุก Asset ก่อนใช้งาน ทั้งนี้สื่อภาพ/วิดีโอจากจีนไม่ถูกตัดสิทธิ์เพียงเพราะประเทศต้นกำเนิด แต่เทคโนโลยีและระบบประมวลผลยังต้องผ่านข้อจำกัด China-origin/control

## ทะเบียนหัวข้องานวิจัย Q1 จำนวน 12 เรื่อง (6 ผลิตภัณฑ์)

ทะเบียนนี้ยึด [Canonical 12-Topic Registry](docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md) เป็นแหล่งข้อมูลหลัก มี 12 หัวข้อใน 6 ผลิตภัณฑ์ โดย AI-Mobile-Assistant-Robot มี N01 และ N02 ซึ่ง N02 ยังเป็นข้อเสนอที่ต้องผ่านการตรวจสอบความใหม่

| รหัส | ผลิตภัณฑ์ | ชื่อหัวข้องานวิจัย (ชื่ออ้างอิงภาษาอังกฤษ) |
|---|---|---|
| C01 | Coconut Harvest AI | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Coconut Harvest AI | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | PUI89 Sentinel | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | PUI89 Sentinel | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | AI HOME | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | AI HOME | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | AI-Mobile-Assistant-Robot | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | AI-Mobile-Assistant-Robot | Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage |
| V01 | PUI89 AI Global SUV | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | PUI89 AI Global SUV | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | AI Step-Through Scooter | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | AI Step-Through Scooter | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

**หมายเหตุ:** ชื่อหัวข้อเป็นชื่ออ้างอิงของ candidate studies ไม่ใช่หลักฐานความใหม่ ผลทดลอง หรือความพร้อมตีพิมพ์ Q1

### เหตุใดตอนนี้ยังไม่ควรกล่าวว่า “พร้อมตีพิมพ์ Q1”

- **ช่องว่างและความใหม่:** ต้องทบทวนวรรณกรรมล่าสุดอย่างทำซ้ำได้ และยืนยันว่าคำถาม/ผลงานใหม่แตกต่างจากงานเดิมจริง
- **ข้อมูลและสิทธิ:** ต้องมีข้อมูลที่ตรวจสอบที่มา สิทธิการใช้เชิงพาณิชย์และการฝึก ML ความเป็นส่วนตัว และสิทธิตีพิมพ์ครบถ้วน
- **Ground truth:** ต้องกำหนดหลักฐานอ้างอิงที่เหมาะกับแต่ละหัวข้อ; ห้ามใช้ pseudo-labels ทุกชนิด
- **ระเบียบวิธีและ Baseline:** ต้องตรึง protocol, grouped train/validation/test split, baseline, metric และแผนสถิติก่อนประเมินชุดทดสอบ
- **ผลทดลองที่ทำซ้ำได้:** ต้องมี run records, model/data/code versions, ablation, robustness, failure analysis และผลบนชุดทดสอบอิสระ
- **การตรวจสอบและต้นฉบับ:** ต้องผ่าน independent review, ตรวจข้อจำกัด/จริยธรรม และตรวจสถานะวารสารกับ quartile ของปีที่จะส่ง

สถานะตามหลักฐานที่มีในกรอบโครงการ: ยังไม่มีหลักฐานยืนยันการผ่าน Gate B ของชุดข้อมูล การฝึกที่ตรวจสอบย้อนกลับได้ หรือ checkpoint/ผลประเมินอิสระที่เพียงพอสำหรับอ้างความพร้อม Q1 ดังนั้นทั้ง 12 เรื่องยังเป็น candidate topics ที่ต้องผ่าน evidence gates ไม่ใช่บทความที่พร้อมส่ง

## การจัดแนวงานวิจัย 2027–2028

โครงการวิจัยสนับสนุนผลิตภัณฑ์ active ทั้ง 6 รายการ โดยมีหัวข้อวิจัยตาม Canonical Registry รวม 12 หัวข้อ ทิศทางประกอบด้วย การประเมินความแก่ของมะพร้าว 4 ระยะโดยคำนึงถึงความไม่แน่นอนและการวางแผนระยะเอื้อมของแขนกลเครน การฟื้นตัวของสมดุลและการปรับตัวตามพื้นผิวของหุ่นยนต์สี่ขา การตรวจสอบที่อ้างอิงหลักฐาน การรับรู้ภัยภายในอาคารแบบหลายเซนเซอร์ที่คุ้มครองความเป็นส่วนตัว การปรับตัวของล้อกับพื้นผิวและการเคลื่อนที่เชิงคาดการณ์ การสร้างแบบจำลองโลกเชิงเวลาเพื่อประเมินภัยถนน/น้ำท่วม และการรับรู้น้ำท่วมร่วมกับการสร้างแบบจำลองการเคลื่อนที่ของรถสองล้อ Mild Hybrid

ทั้งหมดเป็นทิศทางการวิจัย ไม่ใช่การยืนยันความใหม่ทางวิชาการ ผลการทดลองที่เสร็จสมบูรณ์ ผลที่ผ่านการตรวจสอบ หรือการรับประกันการตีพิมพ์ Q1 แต่ละหัวข้อต้องกำหนดช่องว่างจากวรรณกรรม สิทธิ์ข้อมูล Baseline ระเบียบวิธี ตัวชี้วัด แผนสถิติ ข้อจำกัด และชุดข้อมูล/โค้ดที่ทำซ้ำได้ด้วยตนเอง ต้องตรวจสอบสิทธิ์เชิงพาณิชย์และที่มาของทรัพยากร รวมถึงข้อจำกัดด้านแหล่งกำเนิดของ PUI89 ก่อนใช้งาน ทรัพยากรที่ยังไม่ผ่านการตรวจสอบให้คงสถานะ HOLD

**ขอบเขตระหว่างงานวิจัยกับผลิตภัณฑ์:** ผลวิจัยอาจใช้ประกอบข้อกำหนดผลิตภัณฑ์ แต่โมเดลหรือวิธีการจะยังไม่ถือเป็นความสามารถที่อนุมัติให้ใช้ในผลิตภัณฑ์ จนกว่าจะมีหลักฐานการเชื่อมระบบ การทบทวนความปลอดภัย และการตรวจสอบเฉพาะผลิตภัณฑ์

## แผนแม่บทการยกระดับระบบ 2027–2028

- [แผนยกระดับระบบผลิตภัณฑ์ 6 รายการ × งานวิจัย 12 หัวข้อ](docs/PUI89_SIX_PRODUCT_TWELVE_TOPIC_SYSTEM_UPGRADE_MASTER_PLAN_2027_2028.th.md)
- [ฉบับภาษาอังกฤษ](docs/PUI89_SIX_PRODUCT_TWELVE_TOPIC_SYSTEM_UPGRADE_MASTER_PLAN_2027_2028.md)

แผนที่เสนอนี้เชื่อมโยงระบบวิศวกรรมร่วม 12 ระบบกับผลิตภัณฑ์ active ทั้ง 6 รายการและหัวข้องานวิจัย 12 หัวข้อ พร้อมอินเทอร์เฟซ เกณฑ์การประเมิน ตัวชี้วัด และข้อกำกับ ไม่ใช่การกล่าวอ้างว่า Implement แล้ว มีความใหม่ทางวิชาการ ผ่านการ Validate หรือได้รับการตอบรับ Q1


## มาตรฐาน Automatic Label Generation สำหรับงานวิจัย 12 หัวข้อ

- [มาตรฐานและเมทริกซ์ภาษาไทย](docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.th.md)
- [English standard and topic matrix](docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md)

ใช้กับทั้ง 12 หัวข้อ: สร้าง label อัตโนมัติเท่านั้น ไม่ใช้ Human Annotation, Manual Correction หรือ Pseudo-Labels ใช้เฉพาะค่าจากเซนเซอร์ เรขาคณิตที่สอบเทียบ กฎ deterministic สมการฟิสิกส์ และ metadata ที่ตรวจสอบที่มาได้ หากหลักฐานไม่พอให้เป็น UNKNOWN ส่วน independent ground truth ต้องมาจากการวัดหรือ reference ที่แยกจากวิธีสร้าง label

## Independent Analytical Reference — ครบ 12 หัวข้อ
การเปลี่ยนแปลงไฟล์วิจัย, configuration, เอกสาร Q1 ทั้งหมด และ workflow จะถูกตรวจสอบด้วย GitHub Actions ตาม path filter ที่ขยายแล้ว


- [ทะเบียนความครอบคลุมภาษาไทย](docs/q1-publication/PUI89_INDEPENDENT_REFERENCE_GAP_REGISTER_20261230.th.md) · [English](docs/q1-publication/PUI89_INDEPENDENT_REFERENCE_GAP_REGISTER_20261230.md) — ผลรอบ 144,000 synthetic records: evaluable 113,328, agreement 113,090, disagreement 238 (99.79% ในกลุ่มที่ประเมินได้); เป็น software-consistency diagnostic ไม่ใช่ผลทดสอบทางกายภาพ

## ทะเบียนช่องว่างหลักและตัวติดตามการดำเนินงาน

- [ตัวติดตามการดำเนินงานภาษาไทย](docs/PUI89_MASTER_GAP_REGISTER_EXECUTION_TRACKER_20261216.th.md) — ทะเบียนงานตามลำดับความสำคัญ สถานะหลักฐาน dependency เกณฑ์วิศวกรรมของผลิตภัณฑ์ทั้ง 6 และลำดับดำเนินการแบบไม่มีค่าใช้จ่าย
- [English execution tracker](docs/PUI89_MASTER_GAP_REGISTER_EXECUTION_TRACKER_20261216.md).

เอกสารนี้ต่อยอดจาก Six-Product Gap & Upgrade Register v1.0 ไม่ได้กล่าวอ้างว่างานที่วางแผนไว้ การทดสอบ การฝึกโมเดล prototype หรือการตรวจสอบผลิตภัณฑ์เสร็จสมบูรณ์แล้ว


## ความมั่นคงปลอดภัยไซเบอร์ — 6 ผลิตภัณฑ์ × 12 หัวข้อ

- [ตารางความครอบคลุมภาษาไทย](docs/security/PUI89_CYBERSECURITY_COVERAGE_MATRIX_6X12_20261220.th.md) · [English](docs/security/PUI89_CYBERSECURITY_COVERAGE_MATRIX_6X12_20261220.md)
- [นโยบายความปลอดภัยของ repository](SECURITY.md)

## การตรวจสอบหลังติดตั้งแพตช์และการกู้คืนจากการบุกรุก

[การประเมินการบุกรุกคงค้างหลังแพตช์](POST_PATCH_COMPROMISE_ASSESSMENT.md) — ตรวจบัญชีผู้ดูแลและช่องทางคงอยู่ หมุนเวียนข้อมูลลับ ตรวจระบบปลายทาง และยืนยันความถูกต้องก่อนคืนระบบใช้งาน เอกสารนี้เป็น baseline; ยังไม่ใช่หลักฐานการทดสอบจริง

## รายงานตรวจสอบความปลอดภัยระยะที่ 2

[รายงานตรวจสอบความปลอดภัย PUI89 ระยะที่ 2](docs/security/PUI89_PHASE2_STATIC_SECURITY_AUDIT_20261220.th.md) — ตรวจสอบ workflow และมาตรการจาก source โดยไม่รัน Actions

## ผล audit synthetic reference ทั้ง 12 หัวข้อล่าสุด — 30 ธันวาคม 2026

- [GitHub Actions Run 52775311816](https://github.com/Pui89/PUI89-Research/actions/runs/52775311816): ผ่าน 4/4 jobs; 450 tests + 46 subtests ผ่าน
- คัดกรอง/วางแผน 72 workstreams (12 primary + 60 adaptation); รัน synthetic 10 seeds ครบ **144,000 records**
- Independent-reference audit: ประเมินได้ 111,476, agreement 111,476, disagreement 0, runtime errors 0; coverage 77.41%
- M01/V01 ใช้ three-sigma uncertainty abstention; กรณีช่วง uncertainty ทับ threshold ให้เป็น UNKNOWN; coverage M01 61.85%, V01 63.39%
- [Coverage register](docs/q1-publication/PUI89_INDEPENDENT_REFERENCE_GAP_REGISTER_20261230.th.md) และ [machine-readable register](config/independent_reference_gaps.v1.json)

**ขอบเขตหลักฐาน:** เป็นเพียง synthetic software-consistency เท่านั้น ยังไม่ได้ทำ physical/real-world validation, Deep Learning training หรือ classical baseline fitting; novelty, rights, independent physical references, locked-test statistics และ Q1 readiness ยังคง BLOCKED
