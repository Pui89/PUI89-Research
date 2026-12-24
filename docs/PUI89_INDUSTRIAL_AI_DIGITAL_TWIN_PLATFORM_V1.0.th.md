# มาตรฐานสถาปัตยกรรม PUI89 Industrial AI & Digital Twin Platform v1.0

**สถานะ: DOCUMENTED / PROPOSED ARCHITECTURE** ยังไม่มีการเชื่อมต่อโรงงานจริง การควบคุม SCADA จริง การเชื่อมต่อฮาร์ดแวร์ การรับรอง หรือการตรวจสอบภาคกายภาพ

## 1. วัตถุประสงค์และขอบเขต

กำหนดสถาปัตยกรรม Industrial AI และ Digital Twin กลางที่ใช้ซ้ำได้กับผลิตภัณฑ์ PUI89 เดิมทั้ง 6 รายการและหัวข้องานวิจัยมาตรฐาน 12 หัวข้อ โดยเป็นโครงสร้างพื้นฐานร่วม ไม่ใช่ผลิตภัณฑ์ตัวที่ 7 และไม่ใช่หัวข้อวิจัยที่ 13 เอกสารนี้ไม่เปลี่ยน Canonical Product Register หรือ Canonical 12-Topic Registry

ใช้วงจรวิศวกรรม Research → Design → Simulation → Prototype → Testing → Manufacturing → Maintenance → End of Life พร้อม Safety-by-Design และ Cybersecurity-by-Design ตลอดวงจร

## 2. สถาปัตยกรรมอ้างอิง

1. **ชั้นเครื่องจักรและเซนเซอร์:** มอเตอร์ แอคชูเอเตอร์ แบตเตอรี่ ระบบความร้อน กล้อง IMU encoder เซนเซอร์สภาพแวดล้อมและสัญญาณสภาพเครื่องจักร ตามความเหมาะสมของแต่ละผลิตภัณฑ์
2. **การเชื่อมต่อและ Edge Gateway:** ตัวเชื่อม OPC UA, MQTT และ Modbus เมื่ออุปกรณ์จริงรองรับ พร้อม timestamp การปรับหน่วย device identity การพักข้อมูลและส่งต่อเมื่อเครือข่ายกลับมา ห้ามถือว่ารองรับ protocol จนกว่าจะทดสอบกับอุปกรณ์ที่เลือก
3. **Historian และธรรมาภิบาลข้อมูล:** บันทึกเหตุการณ์ ทะเบียนอุปกรณ์ metadata การสอบเทียบ provenance การควบคุมสิทธิ์ นโยบายเก็บรักษา และ SHA-256 manifest สำหรับไฟล์ทดลอง
4. **SCADA/HMI:** เริ่มจาก read-only แสดง alarm, trend, สถานะเครื่องจักร การรับทราบ alarm สิทธิ์ผู้ใช้และ audit trail การเขียนคำสั่งควบคุมต้องปิดไว้ใน simulation และต้องมี safety case แยกก่อนใช้กับระบบจริง
5. **Digital Twin:** โมเดล 3D และ asset hierarchy ที่มีเวอร์ชัน ตัวแปรสถานะทางกล/ความร้อน/ไฟฟ้า operating modes เวลา simulation การจับคู่ข้อมูลเซนเซอร์ ความไม่แน่นอน และความคลาดเคลื่อนระหว่างโมเดลกับของจริง
6. **AI Intelligence:** anomaly detection, condition monitoring, forecasting, energy analytics, uncertainty และ decision support ผล AI เป็นคำแนะนำ เว้นแต่มี safety case เฉพาะผลิตภัณฑ์อนุมัติขอบเขตการทำงาน
7. **รายงานและส่วนติดต่อผู้ใช้:** Dashboard ไทย/อังกฤษ timeline เหตุการณ์ และการส่งออก PDF/CSV/XLSX เมื่อ implement แล้ว พร้อมเชื่อมโยงกลับไปยังข้อมูลต้นทาง

## 3. สัญญาข้อมูลขั้นต่ำ

ไฟล์เริ่มต้นแบบ machine-readable:
- [Telemetry event JSON Schema](../schemas/industrial-telemetry-event.schema.json)
- [Template ทะเบียน Asset และ Signal (CSV)](../templates/industrial_asset_signal_register.csv)

ทุก telemetry/event ควรมี asset_id, component_id, signal_id, value, unit, data_type, event_time_utc, ingestion_time_utc, source_device_id, acquisition_method, calibration_id หรือ UNCALIBRATED, quality flag (VALID, DEGRADED, MISSING, STALE, UNKNOWN), provenance/reference และ schema_version

ไฟล์ทดลอง/ส่งออกที่ต้องรักษาความถูกต้องให้มี integrity hash ห้ามแทนค่าที่หายหรือไม่ถูกต้องโดยไม่บันทึก ต้องรักษาสถานะ UNKNOWN และบันทึก clock drift, sensor dropout, saturation และ out-of-range

## 4. ระดับความเที่ยงตรงของ Digital Twin

- **DT-0 Concept:** โครงสร้างสินทรัพย์และภาพ 3D แบบคงที่ ไม่กล่าวอ้างข้อมูลสด
- **DT-1 Simulated:** สถานะจำลองพร้อม telemetry และ ground truth ที่ทราบที่มา
- **DT-2 Shadow:** เชื่อมข้อมูลจริงแบบอ่านอย่างเดียว เปรียบเทียบค่าประมาณกับการวัด ไม่มีคำสั่งควบคุมกลับ
- **DT-3 Validated operational twin:** มี calibration, uncertainty, fault coverage และการตรวจสอบทางกายภาพโดยอิสระใน operating envelope ที่ระบุ
- **DT-4 Bounded closed-loop:** ทำได้ต่อเมื่อมี hazard analysis, safety controller อิสระ, fail-safe, cybersecurity review, human override และการอนุมัติ release อย่างเป็นทางการ ระดับนี้ยังไม่ได้รับอนุญาตจากเอกสารนี้

ภาพ 3D เพียงอย่างเดียวคือ DT-0 ไม่ใช่ Digital Twin ที่ผ่านการ Validate

## 5. ขอบเขตความปลอดภัยและ Cybersecurity

- PLC และ independent safety controller ต้องมีอำนาจเหนือ emergency stop, interlock, overspeed/overtemperature และฟังก์ชัน safety-rated
- AI/LLM ห้ามข้าม interlock เขียนคำสั่งไปยัง actuator ที่มีผลต่อความปลอดภัยโดยตรง หรือแปลงการคาดการณ์ที่ไม่แน่นอนเป็นคำสั่งอัตโนมัติ
- เริ่มจาก offline simulation แล้วจึง read-only shadow mode การควบคุมอุปกรณ์จริงต้องมี hazard analysis, risk reduction, verification และ commissioning ที่ได้รับอนุญาตแยกต่างหาก
- ใช้ least privilege, device identity เฉพาะ, authenticated/encrypted transport เมื่อรองรับ, network segmentation, signed/versioned configuration, secrets management, backup/restore test และ audit log
- Alarm ต้องมี severity, trigger, timestamp, acknowledgement, escalation และ recovery state พร้อมป้องกัน alarm flood
- เสียงประกาศภาษาไทยเป็นข้อมูลประกอบเท่านั้น Alarm สำคัญต้องมีสัญญาณภาพ/เสียงที่ชัดเจนและสอดคล้องกับขั้นตอนหน้างาน

## 6. ข้อกำหนด AI และ Analytics

ทุก AI feature ต้องระบุเป้าหมาย input/output ความไม่แน่นอน abstention rule failure modes baseline metric operating envelope และการตอบสนองของมนุษย์ ประเมิน false alarm, missed detection, latency, drift, sensor missing/noise, out-of-distribution และ recovery

การวัดพลังงานต้องระบุขอบเขตการวัด หน่วย ช่วงเวลา และตัวหารการผลิต เช่น kWh/ตัน ห้ามรวมผลจำลองกับผลวัดจริงโดยไม่แยกประเภท

## 7. การประยุกต์ใช้กับผลิตภัณฑ์ทั้ง 6

| ผลิตภัณฑ์ | ขอบเขต Digital Twin / Monitoring | ขอบเขตความปลอดภัย |
|---|---|---|
| Sentinel All-Terrain Inspection Robot Dog | สถานะหุ่นยนต์ พื้นผิว การเคลื่อนที่ แบตเตอรี่และสุขภาพเซนเซอร์ | AI ให้คำแนะนำ มีระบบหยุดฉุกเฉินและป้องกันการเคลื่อนที่อิสระ |
| AI HOME | บริบทห้อง occupancy สิ่งแวดล้อม อันตรายและสุขภาพอุปกรณ์ | ไม่ใช้ face identification; ระบบป้องกันควัน/ไฟ/ไฟฟ้าต้องแยกอิสระ |
| AI NOMAD | สถานะกระเป๋าสี่ล้อ thermal model ระบบทำความเย็น แบตเตอรี่และพลังงาน | ไม่อนุญาตการเคลื่อนที่อัตโนมัติหรือควบคุมความร้อนเกินขีดจำกัดที่ตรวจสอบแล้ว |
| PUI89 AI Global SUV | สถานะรถ/สภาพแวดล้อม ถนน น้ำท่วม สุขภาพเซนเซอร์และ diagnostics | ให้คำแนะนำเท่านั้น ไม่ควบคุมพวงมาลัย คันเร่ง หรือเบรก |
| PUI89 AI Step-Through Scooter | สถานะรถสองล้อ พลังงาน Mild Hybrid ความร้อน/ไฟฟ้าและภัยถนน | ให้คำแนะนำเท่านั้น ไม่ควบคุมพวงมาลัย คันเร่ง หรือเบรก |
| Coconut Harvest AI | รูปทรงเครื่องจักร/แขนกล สถานะแอคชูเอเตอร์ โหลด ระยะเอื้อมและการบำรุงรักษา | เครื่องจักรมี guard, interlock และการควบคุมโดยมนุษย์ |

## 8. การเชื่อมโยงกับงานวิจัยมาตรฐาน 12 หัวข้อ

แพลตฟอร์มนี้เป็นโครงสร้างพื้นฐานและวิธีประเมินผลร่วม ไม่เปลี่ยนชื่อ รวม หรือเพิ่มหัวข้อวิจัย

| หัวข้อ | สิ่งที่แพลตฟอร์มสนับสนุน |
|---|---|
| C01 | metadata ภาพ/ฉาก การจำลอง visual conditions และการประเมิน classification ที่ตรวจสอบย้อนกลับได้ |
| C02 | เรขาคณิต 3D การจำลอง occlusion พิกัดอ้างอิงและการวัด geometric error |
| S01 | การซิงโครไนซ์สถานะพื้นผิว/หุ่นยนต์ การแสดง traversability และ uncertainty |
| S02 | telemetry การสั่นสะเทือน/สถานะหุ่นยนต์ physics residual และ sensor-fault injection |
| H01 | occupancy แบบไม่ระบุตัวบุคคล การรวมข้อมูลและการแสดงหลักฐานโดยไม่ระบุตัวตน |
| H02 | สุขภาพเซนเซอร์หลายชนิด fault state ลำดับเหตุการณ์อันตรายและ abstention |
| N01 | handling events แบบ timestamp การจัดแนวข้อมูลหลาย modality และ event reconstruction |
| N02 | thermal state/residual การจำลอง cooling degradation และ energy-aware advisory; novelty ยังคง HOLD ตามเกณฑ์เดิม |
| V01 | ฉากถนน/น้ำท่วมแบบ vehicle-centric การจำลองสภาพแวดล้อมและการแสดงภัย |
| V02 | asynchronous sensor alignment, risk uncertainty, stale-data detection และ fault-aware abstention |
| M01 | geometry มุมมองผู้ขับ การจำลองความลึกน้ำและตัวชี้วัดภัยรถสองล้อ |
| M02 | vehicle dynamics, stability residual, sensor-fault injection และ uncertainty |

สิทธิ์ข้อมูล Automatic Ground Truth, baseline, split และเกณฑ์ตีพิมพ์ยังยึด Canonical Registry และ protocol เดิม Ground truth สังเคราะห์ต้องมาจาก simulator state, geometry, physics หรือ deterministic measurements เท่านั้น ไม่ใช้ human annotation, manual label correction หรือ AI pseudo-labels

## 9. ชุดเครื่องมือฟรีและ Local-first

เครื่องมือต่อไปนี้เป็น candidate ต้องตรวจสอบเวอร์ชัน ใบอนุญาต แหล่งกำเนิด dependency และความเข้ากันได้กับฮาร์ดแวร์ก่อนเลือกใช้:
- Blender สำหรับ 3D assets/visualization
- BlenderProc หรือ simulator ที่ได้รับอนุญาตสำหรับ synthetic sensor outputs
- Node-RED สำหรับต้นแบบ data flow
- Eclipse Mosquitto สำหรับ MQTT
- open62541 สำหรับ OPC UA
- Python สำหรับ analytics/evaluation แบบ deterministic
- Grafana สำหรับ dashboard
- SQLite หรือ local-first store สำหรับ prototype
- FFmpeg/OpenCV สำหรับประมวลผลสื่อที่มีสิทธิ์

ระยะเริ่มต้นไม่จำเป็นต้องใช้ paid cloud, hosted API, SCADA subscription หรือเช่า GPU แต่ระบบ local ไม่ได้ปลอดภัยหรือพร้อมใช้งานจริงโดยอัตโนมัติ

## 10. Verification และ Release Gates

- **G0 Design review:** มี architecture, asset inventory, signal dictionary, threat model และ hazard analysis
- **G1 Synthetic verification:** ตรวจ simulator ground truth, schema, deterministic replay, fault injection, time sync และ reproducibility
- **G2 Bench verification:** เชื่อมอุปกรณ์จริงบน bench ที่แยกจากระบบอื่น ตรวจ calibration, protocol, alarm, data loss และ recovery
- **G3 Shadow deployment:** อ่าน telemetry จริงอย่างเดียว ตรวจ twin-to-measurement residual, uncertainty, cybersecurity และ workflow โดยผู้ตรวจอิสระ
- **G4 Operational release:** มี safety case เฉพาะผลิตภัณฑ์/สถานที่ อนุมัติ commissioning แผนบำรุงรักษา backup/recovery และหลักฐานมาตรฐานที่เกี่ยวข้อง
- **G5 Bounded control:** ต้องได้รับอนุญาตและตรวจสอบความปลอดภัยแยกต่างหาก ห้ามอนุมานว่าได้รับอนุญาตเพียงเพราะผ่าน G0–G4

บันทึกสถานะ PROPOSED, DOCUMENTED, IMPLEMENTED, TESTED หรือ VALIDATED พร้อม commit/version, configuration, test procedure, raw evidence, result, reviewer และวันที่ หากไม่มีหลักฐานให้ระบุ NOT YET VERIFIED

## 11. งานเริ่มต้น

1. เผยแพร่มาตรฐานนี้และเชื่อมจาก README ภาษาอังกฤษ/ไทย
2. สร้าง template ทะเบียน asset/signal และ telemetry JSON schema
3. สร้าง vertical slice แบบ synthetic-only: ฉาก 3D + telemetry replay
4. เพิ่ม alarm/event history, data-quality flags และ deterministic fault injection
5. เพิ่ม AI analytics หลัง data contract และ baseline tests ผ่านแล้ว
6. เชื่อม bench/shadow แบบ read-only เมื่อมีอุปกรณ์จริง การอนุญาตและ safety review

**สถานะปัจจุบัน:** การเปลี่ยนแปลงครั้งนี้เป็นเอกสารและลิงก์นำทางเท่านั้น Runtime integration, test execution, live SCADA connectivity, physical deployment และ validation ยังเป็น NOT YET VERIFIED
