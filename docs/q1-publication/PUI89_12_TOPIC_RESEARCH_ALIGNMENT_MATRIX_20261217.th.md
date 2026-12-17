# PUI89 — เมทริกซ์ความสอดคล้องงานวิจัยทั้ง 12 หัวข้อ

**เวอร์ชัน:** 1.0 | **วันที่:** 17 ธันวาคม 2026  
**สถานะ:** DOCUMENTED / PROPOSED — เป็นการจัดแนวการออกแบบเท่านั้น ไม่มีการกล่าวอ้างว่าทดลองแล้ว  
**แหล่งข้อมูลหลัก:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`  
**ระเบียบวิธี:** `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md`

## 1. วัตถุประสงค์และเกณฑ์ตัดสินใจ

เมทริกซ์นี้เชื่อมโยงแต่ละหัวข้อกับคำถามวิจัยที่หักล้างได้ สมมติฐาน ตัวแปรอิสระ GT อัตโนมัติ ผลลัพธ์หลัก และเงื่อนไขหยุด เพื่อป้องกัน Scope drift, Target leakage, ป้ายกำกับผิด และหัวข้อซ้ำ คะแนนสูงบนข้อมูลสังเคราะห์เพียงอย่างเดียวไม่ยืนยันสมมติฐาน หัวข้อจะเดินหน้าต่อเมื่อ G1 สนับสนุนช่องว่างวิจัย; G2/G3 กำหนด Target/GT อย่างอิสระ ทำซ้ำได้ และผ่านสิทธิ์; G4 ตรึง Baseline/split/metrics/thresholds; G5 ดีกว่า Baseline พร้อมความไม่แน่นอน/วิเคราะห์ความล้มเหลว; และ G6 ทำซ้ำได้โดยอิสระ

## 2. การจัดแนวรายหัวข้อ

### C01 — การจำแนกกลุ่มลักษณะภายนอกของมะพร้าวโดยอัตโนมัติ
- **คำถาม:** ตัวบ่งชี้ภาพและหลักฐานตามเวลาจำแนก 4 กลุ่มลักษณะภายนอกได้สม่ำเสมอภายใต้แสง มุม พื้นผิว ภาพเบลอ และการบดบังหรือไม่?
- **สมมติฐาน:** Appearance representation ที่ปรับเทียบและ Temporal consistency/Abstention ลดข้อผิดพลาดในสภาวะแย่ที่สุดและการสลับคลาสที่ไม่มีเหตุผลเหนือ HSV/Texture baseline โดยไม่บังคับจำแนกตัวอย่างกำกวม
- **ตัวแปร:** แสง เงา มุมกล้อง ระยะ Blur พารามิเตอร์พื้นผิว/วัสดุ การบดบัง ความยาวลำดับภาพ และพารามิเตอร์วัตถุ/Generator ที่กันไว้
- **GT:** พารามิเตอร์วัสดุ/รูปลักษณ์เชิงกระบวนการและกฎ 4 กลุ่มแบบกำหนดแน่นอน; ขอบเขตกำกวมเป็น UNKNOWN
- **ผลลัพธ์:** Macro-F1, Worst-condition F1, nuisance-condition consistency, temporal class flips, ECE/Brier, selective risk และ UNKNOWN coverage
- **หยุดเมื่อ:** นิยามกลุ่มโดยไม่ใช้ดุลยพินิจมนุษย์ไม่ได้ ขอบเขตกฎไม่เสถียร หรือวิธีใหม่ไม่ดีกว่ากฎง่าย ๆ
- **ขอบเขต:** ลักษณะภายนอกเท่านั้น ไม่ใช่ความสุกทางชีวภาพ คุณภาพภายใน สายพันธุ์ หรือความพร้อม/ความปลอดภัยในการเก็บเกี่ยว

### C02 — การระบุตำแหน่งมะพร้าวสามมิติและการสร้างเรขาคณิตโดยคำนึงถึงการบดบัง
- **คำถาม:** Geometry-supervised perception ระบุตำแหน่งเป้าหมายที่มองเห็นใน 3 มิติและประเมินความไม่แน่นอนเมื่อถูกบดบัง/เปลี่ยนมุมมองได้หรือไม่?
- **สมมติฐาน:** Calibrated multi-view geometry พร้อม visibility-aware uncertainty ลด 3D localization error และ false acceptance เหนือ Single-view/Detector-only baselines
- **ตัวแปร:** จำนวนมุม/ระยะฐานกล้อง Camera pose/calibration perturbation ระยะเป้าหมาย สัดส่วนบดบัง แสง สิ่งรบกวน และพื้นผิวที่เห็น
- **GT:** 3D object geometry/transforms, camera intrinsics/extrinsics, Z/Depth buffer, projected masks/boxes และพิกัดกล้อง/โลก
- **ผลลัพธ์:** 3D centre/range MAE/RMSE, reprojection error, AP ตามระยะ/การบดบัง, uncertainty interval coverage และ fully-occluded false acceptance
- **หยุดเมื่อ:** Multi-view geometry ไม่เหนือกว่า Single-view/geometry baselines ในเงื่อนไขที่กันไว้
- **ขอบเขต:** Localization ไม่ใช่ Reachability, collision-free manipulation หรือ safe harvesting

### S01 — การประเมิน Traversability ตามเงื่อนไขหุ่นยนต์พร้อมความไม่แน่นอน
- **คำถาม:** Geometry/observations ประเมิน Traversability ตามรูปทรงหุ่นยนต์สี่ขา Gait และ Operating envelope ที่ประกาศ พร้อมงดตัดสินนอกขอบเขตได้หรือไม่?
- **สมมติฐาน:** Robot/gait-conditioned physics features และ calibrated uncertainty ลด False-safe predictions เหนือ Generic terrain classification/geometry-only baselines
- **ตัวแปร:** ความลาดชัน ความขรุขระ ขั้น/ช่องว่าง แรงเสียดทาน ความยืดหยุ่น ความชื้น Robot footprint, gait, speed, payload และ sensor degradation
- **GT:** Terrain mesh/height map, local geometry, contact/support state, simulator configuration และ deterministic traversability rules
- **ผลลัพธ์:** Traversability PR-AUC, false-safe rate, terrain Macro-F1, physics constraint violations, calibration/risk-coverage และ UNKNOWN coverage
- **หยุดเมื่อ:** Label ไม่ผูกกับ Robot/gait assumptions, Simulator ให้ Contact/clearance GT ที่ทำซ้ำไม่ได้ หรือไม่ลด False-safe errors
- **ขอบเขต:** ไม่มี Universal safe-terrain label หรือ Physical validation claim

### S02 — การแยกแรงสั่นจากภูมิประเทศและ Robot anomalies ด้วยหลักฟิสิกส์
- **คำถาม:** Body, IMU, joint และ contact signals ที่ซิงโครไนซ์แยก Terrain-induced vibration จาก Robot/system anomalies ภายใต้ Terrain/gait/payload/sensor changes ได้หรือไม่?
- **สมมติฐาน:** Terrain-conditioned physics residual ลด False robot-anomaly alarms และเพิ่ม Injected-fault detection เหนือ Vibration-only thresholds/Unconditioned temporal baselines ภายใต้งบ False alarm ที่กำหนด
- **ตัวแปร:** Terrain excitation, gait, speed, payload, actuator/system shifts, sensor bias/drift/dropout/delay และ fault onset
- **GT:** Simulator terrain/contact excitation, body/joint dynamics, actuator/system parameters, injected fault/sensor-fault schedules และ deterministic multi-cause/UNKNOWN rules
- **ผลลัพธ์:** Anomaly PR-AUC/F1, terrain/robot/sensor attribution Macro-F1, onset delay, false alarms/hour, physics residual, fault recall และ calibration
- **หยุดเมื่อ:** แยก Terrain-only disturbance จาก Injected robot faults ไม่ได้ หรือคะแนนดีขึ้นเพราะระงับ Alarm ทั้งหมด
- **ขอบเขต:** ไม่ใช่ Physical fault diagnosis หรือ Autonomous recovery certification

### H01 — การประมาณ Occupancy แบบไม่ระบุตัวบุคคล
- **คำถาม:** Home robot ประมาณ Occupancy/obstacles โดยไม่มี Identity recognition, persistent IDs หรือ cross-session tracking พร้อมวัด Privacy leakage/task utility ได้หรือไม่?
- **สมมติฐาน:** Identity-free task-specific representation คง Occupancy/obstacle utility และลด Identity leakage เหนือ unrestricted visual representation ภายใต้ Threat model ที่กำหนด
- **ตัวแปร:** จำนวน/ตำแหน่งคน ผังห้อง การบดบัง แสง Sensor modality/resolution, privacy transformation และ session reset
- **GT:** Simulator occupancy cells, agent geometry/position, obstacle geometry, visibility/sensor state; simulator identity ใช้ประเมินเท่านั้น
- **ผลลัพธ์:** Occupancy IoU/recall, obstacle recall, privacy leakage probes, privacy-utility frontier, retention/session-isolation audit และ calibration
- **หยุดเมื่อ:** Probe กู้คืนข้อมูลบ่งชี้อัตลักษณ์เกินเกณฑ์ หรือ Occupancy utility ลดลงโดยไม่มี Privacy benefit ที่วัดได้
- **ขอบเขต:** ไม่มี Face recognition, demographic inference, cross-session identity หรือ Legal-compliance claim

### H02 — การตรวจจับอันตรายในบ้านหลายโมดัลที่รับรู้ Sensor faults
- **คำถาม:** Home monitoring แยก Supported hazard, supported no-hazard และ insufficient evidence พร้อมตรวจ Sensor faults/contradictions ได้หรือไม่?
- **สมมติฐาน:** Fault-aware evidence fusion ลด Unsupported alerts เหนือ ordinary score fusion โดยคง Missed-hazard rate ต่ำกว่าเกณฑ์
- **ตัวแปร:** Hazard source/type/intensity, room layout, precursor, sensor availability, delay, drift, stuck values, noise และ cross-sensor contradiction
- **GT:** Simulator hazard/event state, source intensity, sensor response models, event timing, injected faults และ versioned evidence rules
- **ผลลัพธ์:** Hazard PR-AUC/recall, missed/unsupported-alert rates, precursor lead time, fault recall, three-way accuracy และ ECE/Brier/risk-coverage
- **หยุดเมื่อ:** Three-way decision ไม่เหนือ simple fault-aware rules หรือการลด Unsupported alerts ทำให้ Missed hazards เกินเกณฑ์
- **ขอบเขต:** ไม่ทดแทนอุปกรณ์ตรวจจับควัน/ไฟ/ก๊าซ/ไฟฟ้า/น้ำที่ได้รับรองหรือระบบฉุกเฉิน

### N01 — การสร้างเหตุการณ์จัดการสัมภาระจากข้อมูลหลายโมดัล
- **คำถาม:** Time-aligned inertial/handling telemetry สร้าง Handling events และวัด Impact exposure ในทิศทาง/น้ำหนัก/การขนส่งต่างกัน โดยไม่ถือ Impact เป็น Damage proof ได้หรือไม่?
- **สมมติฐาน:** Temporal features และ payload/configuration-aware physics indicators ดีกว่า Peak-acceleration thresholds เมื่อมี Noise, missing samples และ held-out sequences
- **ตัวแปร:** Handling sequence, impact direction/magnitude, orientation, payload, sensor placement, vibration, sampling rate, bias, delay และ dropout
- **GT:** Rigid-body simulator state, contact events/impulses, acceleration/angular velocity, sensor transforms, payload และ deterministic rules
- **ผลลัพธ์:** Event Macro-F1, boundary/onset/duration error, impact exposure/impulse MAE, calibration, UNKNOWN coverage และ held-out robustness
- **หยุดเมื่อ:** ไม่ดีกว่า Threshold/rule baselines หรือ Label แยก Normal handling จาก Impact event ไม่ได้
- **ขอบเขต:** Impact exposure ไม่ใช่ Damage confirmation; ต้องมี Independent physical damage GT และ Protocol แยกต่างหาก

### N02 — การรับรู้สภาพแวดล้อมการเดินทางโดยคุ้มครองความเป็นส่วนตัว
- **คำถาม:** Mobile luggage assistant ประมาณ Free space และ Dynamic-obstacle motion พร้อมลด Identity-bearing data และเปิดเผย uncertainty ภายใต้ crowding/occlusion/context shifts ได้หรือไม่?
- **สมมติฐาน:** Task-limited privacy-minimized representation คง Free-space/obstacle performance และลด Identity leakage เหนือ unrestricted scene representation
- **ตัวแปร:** Travel layout, crowd density, obstacle speed/direction, occlusion, camera motion, lighting, modality, privacy transform และ sensor delay
- **GT:** Simulator free-space geometry, obstacle positions/velocities, camera pose, visibility/occlusion และ sensor state; Episode-local IDs ใช้ประเมินเท่านั้น
- **ผลลัพธ์:** Free-space IoU, obstacle AP/recall, velocity/trajectory error, prediction coverage, privacy leakage, calibration/abstention และ collision/near-miss simulation proxies
- **หยุดเมื่อ:** Privacy minimization ลด Task utility โดยไม่ลด Leakage ที่วัดได้ หรือแยกจาก Prior art ที่ใกล้เคียงไม่ได้
- **ขอบเขต:** ไม่มี Face recognition, persistent identity, re-identification หรือ Zero-privacy-risk claim

### V01 — การรับรู้ถนนและอันตรายจากน้ำจากมุมรถยนต์
- **คำถาม:** Multimodal perception ประมาณ Road geometry, water extent/depth และ road hazards ในสภาพอากาศไม่เอื้อ พร้อมเปิดเผยบริเวณใต้น้ำที่สังเกตไม่ได้ได้หรือไม่?
- **สมมติฐาน:** Geometry-referenced multimodal perception ลด Depth/hazard error เหนือ RGB-only ภายใต้ weather/visibility shifts เมื่อเห็น Road reference
- **ตัวแปร:** Water level, road profile, rainfall, visibility, reflection, turbidity, vehicle pose/speed, camera/LiDAR calibration และ sensor faults
- **GT:** Simulator road elevation/profile, water geometry, camera/vehicle pose, calibration, depth, weather และ deterministic hazard rules
- **ผลลัพธ์:** Road/water IoU, water-depth MAE/RMSE, road-water consistency, hazard PR-AUC/recall, false-safe rate และ depth/UNKNOWN coverage
- **หยุดเมื่อ:** Geometry reference ไม่เพิ่มผลเหนือ Flood-depth baselines หรือบังคับ Known labels ให้บริเวณที่มองไม่เห็น
- **ขอบเขต:** ไม่กล่าวอ้าง SUV wading capability, safe-crossing depth หรือ roadworthiness

### V02 — การประมาณความเสี่ยงรถยนต์จากข้อมูลหลายโมดัลไม่พร้อมกัน
- **คำถาม:** Asynchronous vehicle sensors สร้าง Calibrated risk state ที่เปิดเผย Timestamp uncertainty, modality contradiction และ sensor faults ได้หรือไม่?
- **สมมติฐาน:** Timestamp freshness, contradiction และ sensor-health gates ลด Risk error/unsupported high-confidence decisions เหนือ Naive fusion
- **ตัวแปร:** Sampling rates, clock offsets, latency, jitter, dropout, drift, calibration error, weather, route และ modality disagreement
- **GT:** Simulator world/vehicle state, acquisition timestamps, clock offsets, injected latency/jitter/dropout/drift, calibration และ risk rules
- **ผลลัพธ์:** Risk Macro-F1/MAE, hazard PR-AUC, alignment residual, stale-data/contradiction detection, fault recall, ECE/Brier/NLL และ risk-coverage
- **หยุดเมื่อ:** ไม่เหนือ Naive/established fusion baselines หรือ Abstention ซ่อน Missed hazards
- **ขอบเขต:** เป็น Evidence fusion/risk estimation ไม่ใช่ Road/water perception หรือ Autonomous steering/braking

### M01 — การประมาณความลึกน้ำท่วมจากมุมผู้ขับขี่และอันตรายสองล้อ
- **คำถาม:** Rider-view perception ประมาณน้ำเทียบ Local road geometry และประเมิน Two-wheel hazard envelope พร้อมงดตัดสินเมื่อจุดอ้างอิงมองไม่เห็นได้หรือไม่?
- **สมมติฐาน:** Co-located road-reference geometry และ UNKNOWN handling ลด Overconfident depth errors/False-safe decisions ภายใต้ reflection/turbidity เหนือ RGB-only
- **ตัวแปร:** Water level, road cross-section/camber, curb, turbidity, reflection, rainfall, camera pose, visibility และ scooter geometry/clearance
- **GT:** Simulator road profile/elevation, water geometry, rider-view camera pose/calibration, local depth และ deterministic two-wheel rules
- **ผลลัพธ์:** Water IoU, local-depth MAE/RMSE, road-water consistency, hazard-envelope Macro-F1, false-safe rate, depth calibration/coverage และ UNKNOWN coverage
- **หยุดเมื่อ:** Rider-view geometry ไม่เพิ่ม Depth/False-safe outcomes หรือกำหนด Two-wheel envelope จากพารามิเตอร์ชัดเจนไม่ได้
- **ขอบเขต:** ต่างจาก V01 ที่มุมผู้ขับขี่ Local-road GT และ Two-wheel outcome; ห้ามทดสอบขับขี่ในน้ำท่วมอันตรายหรือรับประกันความปลอดภัย

### M02 — การตรวจจับความผิดปกติเสถียรภาพรถสองล้อด้วยหลักฟิสิกส์
- **คำถาม:** Physics-guided temporal residual ตรวจจับ Incipient instability และแยก Physical disturbance จาก Sensor faults ภายในขอบเขต Vehicle/rider simulation ได้หรือไม่?
- **สมมติฐาน:** Hybrid physics-plus-temporal residual เพิ่ม Instability detection และลด False alarms เหนือ Physics-only/Learned-only ภายใต้ Parameter shifts, road disturbances และ sensor faults
- **ตัวแปร:** Speed, steering/braking/lean input, road profile, friction, payload, vehicle parameters, physical disturbance และ sensor bias/drift/delay/dropout
- **GT:** Simulator pose/velocity/acceleration/yaw/roll, contact state, rider inputs, vehicle parameters, disturbance/fault schedules และ deterministic instability rules
- **ผลลัพธ์:** State MAE/RMSE by horizon, instability F1/PR-AUC/lead time, dynamics residual/constraint violations, disturbance-vs-sensor-fault attribution, false alarms, OOD false acceptance และ calibration
- **หยุดเมื่อ:** Hybrid residual ไม่เหนือ Physics-only/Learned-only บนชุดที่กันไว้ หรือสับสน Sensor faults กับ Physical instability
- **ขอบเขต:** ไม่ใช่ Roll-angle estimation ทั่วไป Actuator control หรือ Riding safety certification

## 3. การแยกหัวข้อและป้องกันงานซ้ำ

| คู่หัวข้อ | ความแตกต่างที่ต้องรักษา |
|---|---|
| C01/C02 | Appearance-group classification เทียบกับ 3D localization/geometry |
| S01/S02 | Traversability ตาม Robot/gait เทียบกับการระบุสาเหตุ Terrain excitation/Robot anomaly |
| H01/H02 | Identity-free occupancy/privacy utility เทียบกับ Multimodal hazard/fault evidence |
| H01/N02 | Home occupancy context เทียบกับ Travel free-space/dynamic obstacles |
| N01/N02 | Luggage inertial/contact telemetry เทียบกับ Camera/geometry travel perception |
| V01/M01 | SUV-view road/water perception เทียบกับ Rider-view local depth/Two-wheel hazard |
| V01/V02 | Road/water perception เทียบกับ Asynchronous sensor integrity/risk fusion |
| M01/M02 | Flood/road geometry เทียบกับ Dynamic stability/anomaly |
| S02/M02 | Quadruped vibration/system anomaly เทียบกับ Two-wheel instability; พลวัต GT และ Event definitions ต่างกัน |

## 4. มาตรการทดลองร่วมกัน

- แบ่งข้อมูลแบบ Episode/scene/configuration-disjoint; ห้ามสุ่มแบ่งเฟรมติดกัน
- ตรึง Definitions, thresholds, baselines และ Test split ก่อน Final evaluation
- รายงาน UNKNOWN/Abstained samples และ Coverage; ห้ามแปลง UNKNOWN เป็น Negative
- ใช้ Paired counterfactual interventions และหลาย Seeds เมื่อทำได้
- รายงาน Confidence intervals และ Worst-condition results ไม่ใช่ Aggregate accuracy อย่างเดียว
- แยก Synthetic GT จาก Physical measurements ในอนาคต
- ห้าม Model outputs เข้า GT pipeline
- ตรวจ Dataset/Model rights, provenance, privacy, origin/control และ SHA-256 ก่อนใช้
- ห้าม Human annotation, Manual label correction และ Pseudo-labels
- ห้าม Paid services/API/Cloud/GPU, Kaggle หรือ GitHub Actions ที่ไม่ได้รับอนุมัติ

## 5. สถานะ

ทั้ง 12 รายการเป็น Research-design proposals ไม่ใช่หลักฐานว่า Generator, Dataset, Experiments, Training หรือ Validation เสร็จแล้ว G1 ยังคง HOLD ทั้ง 12 จนกว่าการทบทวนงานใกล้เคียงแบบเป็นระบบ/อ่านฉบับเต็มเสร็จ G2–G8 ยังต้องผ่าน Evidence gates และห้ามระบุ PASS หากไม่มี Artifacts รองรับ
