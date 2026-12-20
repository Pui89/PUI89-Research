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

## ความครอบคลุมการตรวจ persistence และการกู้คืนหลังแพตช์ (ครบทั้ง 12 Topics)

การอัปเดตซอฟต์แวร์/โมเดล/ข้อมูล/การตั้งค่า ไม่ถือว่าเป็นการกู้คืนจนกว่าจะมีหลักฐานตรวจบัญชีและสิทธิ์ ช่องทางคงอยู่ การเปิดเผยข้อมูลลับ ระบบปลายทาง ความถูกต้อง และความปลอดภัยตามหัวข้อที่เกี่ยวข้อง หากไม่มีองค์ประกอบใดให้ระบุ NOT APPLICABLE พร้อมเหตุผล

| Topic | หลักฐานการตรวจและกู้คืนหลังแพตช์ที่ต้องมี |
|---|---|
| C01 | กระทบบัญชีผู้ปฏิบัติงาน/บริการและสิทธิ์ data pipeline; เทียบ manifest, ground-truth generator และ model hash; ตรวจการส่งออกข้อมูลผิดปกติ; หมุนเวียน credentials; ยืนยันว่าการกู้คืนไม่ทำให้เครื่องเก็บเกี่ยวทำงานเอง |
| C02 | ตรวจตัวตนกล้อง/depth, calibration และ coordinate frame; ตรวจ config/สิทธิ์ reconstruction; ตรวจการส่งออก point cloud; หมุนเวียน gateway/model-registry credentials; ยืนยันการแยกจาก actuator |
| S01 | ตรวจบัญชี robot, teleoperation, ROS/middleware และ maintenance; ตรวจ node/service/key ใหม่และ locomotion config; เพิกถอน session/token; ยืนยัน emergency stop และ safe stationary state โดยไม่พึ่ง AI |
| S02 | ตรวจตัวตน IMU/actuator telemetry, calibration และ firmware; ตรวจ baseline/diagnostic ที่ถูกแก้ไข; หมุนเวียน credentials; ยืนยันว่า anomaly output ข้าม motion limit หรือ safe stop ไม่ได้ |
| H01 | ตรวจ household admin, paired devices, camera/sensor grants และ sessions; ตรวจการเข้าถึง/ส่งออก occupancy data; เพิกถอนอุปกรณ์/token ที่ไม่รู้จัก; คง camera privacy/pause และ retention/deletion settings |
| H02 | ตรวจ sensor identity, alert-routing account และ config; ตรวจการเปลี่ยน threshold/การปิดกั้น alert; หมุนเวียน credentials; ยืนยัน alert fail-safe โดยไม่พึ่ง cloud เพียงอย่างเดียว |
| N01 | ตรวจ pairing ของกระเป๋า/แอป, BLE/Wi-Fi identity, event-log access และ update keys; ตรวจการส่งออก travel/location data; เพิกถอน session แปลกปลอม; ยืนยันว่า credentials ที่กู้คืนไม่สามารถปลดล็อกหรือเคลื่อนย้ายกระเป๋า |
| N02 | ตรวจ thermal calibration, firmware, controller config และ update signing; ตรวจ fan/thermal policy และ battery-management access; หมุนเวียน credentials; ยืนยัน battery/thermal cut-off อิสระ |
| V01 | ตรวจ telematics, diagnostics, OTA และ service identities; ตรวจ gateway route, map/model/config changes และ data export; หมุนเวียน keys/certificates; ยืนยันว่า cloud/infotainment ไปถึง actuator ไม่ได้ |
| V02 | ตรวจ sensor identity, time-sync/fusion config, diagnostic sessions และ gateway rules; เพิกถอน session เก่าหรือ replay ได้; หมุนเวียน credentials; ยืนยัน abstention และระบบ steering/braking/throttle อิสระ |
| M01 | ตรวจ rider/device pairing และ diagnostics; ตรวจ camera/depth calibration และ firmware; ตรวจ location/route export; เพิกถอน token ที่ไม่รู้จัก; ให้ hazard estimate เป็นคำเตือนและผู้ขับขี่ยังคงควบคุม |
| M02 | ตรวจ IMU/wheel-speed identity, calibration, firmware และ diagnostics; ตรวจ threshold stability ที่ถูกแก้; หมุนเวียน credentials; ยืนยันระบบเบรก/ขับเคลื่อนอิสระและ safe degraded mode |

**เกณฑ์ปิดงานร่วม:** ระบุ asset/version และช่วงเวลาที่เสี่ยง; เก็บ audit evidence; เทียบบัญชี privileged กับทะเบียนอนุมัติ; ตรวจ persistence/configuration; ตัดสินใจหมุนเวียน/เพิกถอน secrets; ตรวจระบบปลายทาง; กู้คืนจากแหล่งที่เชื่อถือได้พร้อม hash; ตรวจ safety functions; มีผู้รับผิดชอบอนุมัติและบันทึก residual risk. Log ไม่ครบหรือพบบัญชี privileged ที่อธิบายไม่ได้ = CONDITIONAL/HOLD ไม่ใช่ PASS. การเพิ่มเอกสารนี้ไม่ทำให้หัวข้อใดเป็น IMPLEMENTED, TESTED หรือ VALIDATED โดยอัตโนมัติ
