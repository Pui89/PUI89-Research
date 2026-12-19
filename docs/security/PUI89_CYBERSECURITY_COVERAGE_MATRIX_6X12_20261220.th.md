# ตารางความครอบคลุม Cybersecurity ของ PUI89 — 6 ผลิตภัณฑ์ × 12 หัวข้อวิจัย

**วันที่:** 20 ธันวาคม 2026 · **สถานะ:** DOCUMENTED เป็นข้อกำหนดเท่านั้น ไม่ได้ยืนยันการพัฒนา ทดสอบ หรือรับรอง

## ข้อกำหนดร่วม
ทุกหัวข้อต้องระบุสินทรัพย์/ขอบเขตความเชื่อถือ แหล่งที่มาและสิทธิข้อมูล ความเป็นส่วนตัว threat model การยืนยันตัวตนและสิทธิขั้นต่ำ ความถูกต้องของข้อมูล/โค้ด/โมเดล/การตั้งค่า การตรวจ SBOM และ dependency การบันทึกเหตุการณ์อย่างปลอดภัย การทำงานเมื่อผิดพลาด การทดสอบที่ทำซ้ำได้ และความเสี่ยงคงเหลือ การทดลองสังเคราะห์ไม่ใช่หลักฐานความปลอดภัยในโลกจริง นโยบายนี้ไม่อนุญาต human annotation, manual label correction หรือ AI pseudo-labels

## ครอบคลุมรายหัวข้อ canonical

| ID | ผลิตภัณฑ์ / หัวข้อ | ข้อกำหนดความปลอดภัยเฉพาะ |
|---|---|---|
| C01 | Coconut Harvest AI — Automatic Coconut Appearance-Group Classification under Visual Variations | ตรวจแหล่งที่มาและสิทธิ commercial AI training ของภาพ ลบ EXIF/พิกัดที่ไม่จำเป็น ป้องกันไฟล์ผิดรูป/ใช้ทรัพยากรเกิน ตรวจ hash ของ manifest/model และคง UNKNOWN |
| C02 | Coconut Harvest AI — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction | ตรวจ camera calibration, coordinate frame และ geometry ปฏิเสธ depth/point cloud ที่ผิดรูป ป้องกันไฟล์ calibration/reconstruction ถูกแก้ไข จำกัดทรัพยากร และห้ามใช้ localization สั่งเครื่องจักร |
| S01 | Sentinel — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation | ยืนยันตัวตนหุ่นยนต์/เซ็นเซอร์/คำสั่ง ตรวจ timestamp และ replay แยก perception จาก locomotion มี motion limits และ emergency stop อิสระ |
| S02 | Sentinel — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies | ปกป้อง IMU/actuator telemetry และ calibration ตรวจ spoofing/missing/replay ปกป้อง firmware/diagnostics และคง safe-stop |
| H01 | AI HOME — Identity-Free Occupancy Estimation | ลดข้อมูลและไม่อนุมานตัวบุคคล ประมวลผลภายในเครื่องเมื่อเหมาะสม ปกป้อง occupancy timeline ควบคุมสิทธิและระยะเวลาเก็บ/ลบ และห้ามใช้ occupancy เป็นหลักฐานยืนยันตัวบุคคล |
| H02 | AI HOME — Sensor-Fault-Aware Home Hazard Detection and Evidence Assessment | ยืนยันแหล่งเซ็นเซอร์ ตรวจ freshness/calibration/consistency ป้องกัน alert spoofing/suppression เก็บสถานะ fault/uncertainty และไม่พึ่ง AI/cloud เป็นระบบช่วยชีวิตเพียงชุดเดียว |
| N01 | AI NOMAD — Luggage Handling-Event Reconstruction from Multimodal Sensor Data | ลด travel/location metadata ปกป้อง pairing และ sensor identity ตรวจ replay ปกป้อง event log และห้ามใช้ event classification อนุญาตปลดล็อก/เคลื่อนที่ |
| N02 | AI NOMAD — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage | ปกป้อง thermal readings/calibration/controller config ยืนยัน firmware/update จำกัด fan/thermal commands และคง battery/thermal protection อิสระ |
| V01 | AI Global SUV — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions | ปกป้อง camera/depth/map และ model assets แยก infotainment/telematics จาก vehicle control ปฏิเสธข้อมูลเก่า/ปลอม และไม่มี cloud-to-actuator path |
| V02 | AI Global SUV — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention | ปกป้อง synchronization/sensor identity ตรวจ replay/delay/spoofing/dropout ระบุ abstention ชัดเจน และแยกจาก steering/braking/throttle |
| M01 | AI Step-Through Scooter — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment | ปกป้อง rider-view streams/calibration ตรวจ depth reference/freshness ลด location data และให้ผลเป็นคำเตือน ไม่ override ผู้ขับขี่ |
| M02 | AI Step-Through Scooter — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults | ปกป้อง IMU/wheel-speed/calibration ตรวจ sensor spoof/failure ปกป้อง firmware/diagnostics และคงระบบเบรก/ขับเคลื่อนอิสระ |

## สถานะหลักฐาน
- **DOCUMENTED:** ระบุภัยคุกคาม มาตรการ ผู้รับผิดชอบ และวิธีทดสอบ
- **IMPLEMENTED:** มีโค้ด/การตั้งค่า/แบบระบบที่อ้างอิงได้
- **TESTED:** รันทดสอบจริงและบันทึกรุ่นระบบ สภาพแวดล้อม ขั้นตอน ผล และข้อจำกัด
- **VALIDATED:** มีหลักฐานตรวจสอบอิสระหรือทดสอบระดับระบบที่เหมาะสม
- **NOT YET VERIFIED / UNKNOWN:** หลักฐานไม่เพียงพอ ห้ามสรุป PASS

ก่อนเผยแพร่งานวิจัยต้องตรวจ canonical scope สิทธิข้อมูล/โมเดล privacy threat model, SBOM การทดสอบข้อมูลผิดรูป/เซ็นเซอร์ขัดข้อง data leakage ความถูกต้องของข้อมูล safe failure/abstention และความเสี่ยงคงเหลือ
