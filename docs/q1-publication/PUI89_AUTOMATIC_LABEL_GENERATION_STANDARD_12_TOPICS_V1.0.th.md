> **N02 SCOPE SUPERSESSION — 19 December 2026:** This document preserves earlier 12-topic planning content. Any previous N02 mapping, title, method, baseline or product assignment in this file is historical and is superseded. The proposed current AI NOMAD N02 is **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage**, defined in [the N02 research charter](PUI89_NOMAD_N02_THERMAL_MODEL_RESIDUAL_RESEARCH_CHARTER_20261219.md) and [the proposed 12-topic registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). N02 remains G1 NOVELTY HOLD / NOT ESTABLISHED; no Novelty PASS is claimed.
>
> **Authority:** use the 19 December 2026 proposed registry and N02 charter for the replacement scope. This notice does not convert historical methods or results into evidence for the new N02.

---

# มาตรฐาน PUI89 Automatic Label Generation — งานวิจัย 12 หัวข้อ

**Version:** 1.0 | **ขอบเขต:** C01–M02 | **สถานะ:** นโยบายที่ผู้ก่อตั้งอนุมัติ การนำไปใช้และผลทดลองต้องมีหลักฐานแยกต่างหาก

## 1. ข้อบังคับ
- สร้าง Label อัตโนมัติเท่านั้น
- ไม่ใช้ Human Annotation, Manual Correction, Expert-created Labels หรือการวาดกรอบ/Mask ด้วยมือ
- ไม่ใช้ Model-generated, Clustering-derived, Self-training หรือ Prediction-recycled Pseudo-Labels
- ห้ามสร้าง Ground Truth ขึ้นเอง
- หากหลักฐาน การสอบเทียบ หรือความเทียบเท่าของข้อมูลไม่พอ ให้ใช้ UNKNOWN หรือ abstain
- แยก Operational Labels ออกจาก Independent Evaluation References
- บันทึก provenance, rights, calibration, synchronization, เวอร์ชันกฎ/สูตร, timestamp, uncertainty และ generation logs
- หากไม่มี independent reference ให้รายงาน repeatability/consistency เท่านั้น ไม่อ้าง accuracy หรือความถูกต้องทางกายภาพ

## 2. วิธีสร้าง Label ที่อนุญาต 5 ประเภท
1. **Sensor-derived:** ค่าที่เครื่องมือวัดได้โดยตรงและ telemetry ที่ซิงโครไนซ์ เช่น IMU, LiDAR, depth, joint/foot force, wheel encoder, motor current, vehicle telemetry และ water-level gauge
2. **Geometry-based:** คำนวณระยะ ตำแหน่ง ความชัน ความขรุขระ ความสูงขั้น รูปทรงสิ่งกีดขวาง clearance และ waterline จากข้อมูลที่สอบเทียบ
3. **Rule-based:** เงื่อนไข/threshold แบบ deterministic มีเวอร์ชัน หน่วย และกรณี UNKNOWN/boundary ชัดเจน
4. **Physics-based:** สมการและข้อจำกัดจลนศาสตร์/พลศาสตร์ที่ระบุสมมติฐาน ผล Simulation ต้องระบุ SIMULATED และแยกจากผลฮาร์ดแวร์
5. **Metadata-based:** timestamp, calibration, route/site/session, instrument logs, ค่าที่วัดจริง และ reference records ที่ตรวจสอบสิทธิ์และความหมายได้

## 3. เมทริกซ์รายหัวข้อ
| ID | Label เป้าหมาย | แหล่งข้อมูลที่อนุญาต | การตรวจสอบอิสระ/ข้อจำกัด |
|---|---|---|---|
| C01 | กลุ่มลักษณะภายนอก เขียวอ่อน/เขียวแก่/เหลือง/น้ำตาล, image quality, visibility, UNKNOWN | ค่าสีเทียบ calibrated colour reference; กฎสี/พื้นผิว deterministic; temporal measurements; capture metadata | หากไม่มี reference ทางกายภาพ/เกษตรอิสระ ให้ประเมิน repeatability และความสม่ำเสมอข้ามสวนเท่านั้น ห้ามอ้าง biological maturity, คุณภาพภายใน หรือ harvest readiness จากภาพอย่างเดียว |
| C02 | ตำแหน่งมะพร้าว ระยะ 3D pose, visibility, occlusion, uncertainty | RGB-D/LiDAR geometry ที่สอบเทียบ, multi-view triangulation, camera/arm calibration และค่าระยะ/pose ที่วัดจริง | ตรวจ error กับ target reference ที่วัดแยกต่างหาก การตรวจพบไม่ใช่หลักฐานว่าแขนกลเอื้อมถึงอย่างปลอดภัย |
| S01 | รูปทรงพื้นผิว ความชัน ความขรุขระ ขั้น/สิ่งกีดขวาง traversability และ uncertainty | Depth/LiDAR ที่สอบเทียบ, IMU/joint/foot telemetry, terrain rules และ physics constraints | ผล traversability ต้องมี instrumented hardware trials หรือ Simulation ที่แยกชัดเจน Simulation ไม่พิสูจน์การเดินจริง |
| S02 | stable/degraded-balance/balance-loss/recovery-attempt/recovered/safe-stop/failed-recovery | IMU, joint, foot-contact/force และ body-pose ที่ซิงโครไนซ์; thresholds ที่กำหนดล่วงหน้า; controlled-trial logs | ใช้ independent instrumented references และ protocol ปลอดภัย ไม่ใช้ manual event annotation ห้ามอ้าง autonomous recovery ก่อนทดสอบฮาร์ดแวร์ |
| H01 | occupancy, person-present แบบไม่ระบุตัวตน, obstacle, privacy-processing state, UNKNOWN | Depth geometry, thermal/range sensors, occupancy counters ที่ไม่ระบุตัวตน, consent/session metadata และ synthetic fixtures ที่ระบุว่าเป็น synthetic | วัด identity leakage แยกด้วย privacy tests ห้ามอนุมานตัวตนหรือสร้าง resident profiles |
| H02 | free-space, obstacle geometry, human-occupied zone, clearance, route blockage, safe-hold trigger | Depth/range ที่สอบเทียบ, robot pose/odometry, clearance rules และ instrumented navigation logs | ตรวจ clearance/near-miss ด้วย geometry ที่วัดและ controlled trials ไม่ใช้ manual trajectory labels |
| N01 | เหตุการณ์จัดการกระเป๋า (ยก เอียง ลาก/กลิ้ง วาง กระแทก) แรงสัมผัส/แรงกระแทก และการเปลี่ยนทิศทาง | IMU acceleration/angular velocity, contact events, rigid-body simulator state, payload และ sensor transforms | สร้างป้ายกำกับจากสถานะ rigid-body ใน simulator และกฎ contact/event แบบ deterministic; impact exposure ไม่ใช่การยืนยันความเสียหาย |
| V01 | road-scene geometry, lane/obstacle relations, hazard timing, vehicle-state context, uncertainty | Camera/range geometry ที่สอบเทียบ, vehicle telemetry, instrumented event logs และ metadata ถนน/อากาศที่มีสิทธิ์ | ใช้ event records อิสระและแบ่ง route/drive ห้ามใช้ model predictions เป็น event truth เป็นระบบเตือนเท่านั้น |
| V02 | evidence completeness/conflict, warning eligibility, abstain/withhold, warning event | Sensor-health/coverage telemetry, deterministic evidence rules, source provenance และ vehicle/event logs | ประเมิน unsupported/missed alerts กับ instrumented event records อิสระ Self-challenge ห้ามสร้าง label หรือรับรองตัวเอง |
| M01 | water presence, waterline geometry, measured depth, flood-hazard state, uncertainty, UNKNOWN | Camera geometry ที่สอบเทียบร่วมกับ gauge/ultrasonic/laser หรือ official measured water-level records และ deterministic thresholds | ภาพอย่างเดียวไม่ยืนยันความลึกน้ำจริง ต้องเทียบ gauge อิสระ ห้ามเก็บข้อมูลโดยให้ผู้ขับขี่เสี่ยง |
| M02 | action-conditioned state transition, speed/yaw/acceleration response, wheel dynamics, stability/mobility state | Vehicle telemetry, IMU, wheel speed, engine/motor state, physical parameters ที่วัด และ physics simulation | รายงาน simulation และรถจริงแยกกัน ห้ามอ้างพฤติกรรมรถจริงจาก simulation อย่างเดียว และไม่อ้าง autonomous control |

## 4. โครงสร้าง Label Record ขั้นต่ำ
แต่ละ record ต้องมี sample_id, topic_id, label_name/value, method_type, source_asset_ids, source_measurements, units, sensor_calibration_id, time_sync_status, rule_or_formula_id/version, timestamp, uncertainty_or_confidence, unknown_reason, reference_type, reference_independence, rights_status และ generation_software_version

Confidence ไม่ใช่สิ่งทดแทน independent correctness ผลจาก deterministic rule เป็น derived label ไม่ใช่ ground truth โดยอัตโนมัติ

## 5. การประเมิน Q1
- ตรึงกฎสร้าง label ก่อนประเมิน final test set
- แบ่งตามกลุ่มอิสระ เช่น tree/orchard/session, robot/site/mission, building/session, route/drive และ vehicle/rider/session
- รายงาน coverage, UNKNOWN rate, sensor failure, calibration, uncertainty, error เทียบ independent references และ failure cases
- ใช้ metric เมื่อมี independent reference ที่จำเป็นเท่านั้น หากไม่มีให้ระบุว่ายังประเมินไม่ได้
- ทำ ablation ของ sensor modalities และ label sources
- แยก simulation, synthetic fixtures, third-party datasets และ hardware measurements
- ตรวจ commercial-use/training rights, provenance, privacy และ publication rights แยกทุก asset

## 6. ขอบเขตสถานะ
เอกสารนี้เป็นข้อกำหนดนโยบายเท่านั้น ไม่ยืนยันว่าชุดข้อมูลผ่านอนุมัติ สร้าง labels แล้ว ฝึกโมเดลแล้ว ทดลองเสร็จ พิสูจน์ novelty หรือพร้อมส่ง Q1