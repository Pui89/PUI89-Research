# ทะเบียนชุดข้อมูลและหลักฐานภาพจริงสำหรับผลิตภัณฑ์ PUI89 ทั้ง 6 รายการ

**รหัสเอกสาร:** PUI89-DATA-REG-001  
**เวอร์ชัน:** 0.1  
**วันที่:** 3 ธันวาคม 2026  
**สถานะ:** แนวทางกำกับดูแลข้อมูลและหลักฐานที่เสนอ — รอเจ้าของโครงการทบทวน  
**ขอบเขต:** ผลิตภัณฑ์ที่ดำเนินการอยู่ 6 รายการเท่านั้น Shared AI Core เป็นโครงสร้างพื้นฐานร่วม ไม่ใช่ผลิตภัณฑ์ลำดับที่ 7

> **นโยบาย Label ปัจจุบัน:** ห้าม Human Annotation, Manual Correction และ Pseudo-labels ทั้งหมด Automatic Ground Truth ต้องมาจาก Synthetic Scene Geometry, Simulator States, Physics, Direct Sensor Measurements, Calibrated Geometry, Deterministic Rules หรือ Metadata ที่ตรวจสอบที่มาได้เท่านั้น หากหลักฐานไม่พอให้เป็น UNKNOWN

> **สถานะสำคัญ:** เอกสารนี้เป็น Schema และขั้นตอนตรวจสอบ ไม่ใช่ Dataset และไม่มีภาพ/วิดีโอจริงแนบมาหรืออ้างว่าได้จัดหา ตรวจสิทธิ์ อนุมัติ ติดป้ายกำกับ หรือ Validate แล้ว ไฟล์ CSV ทั้ง 6 เป็น Template ว่าง ห้ามดาวน์โหลด คัดลอก อัปโหลด ฝึกโมเดล หรือเผยแพร่ต่อ จนกว่าจะตรวจสอบสิทธิ์และต้นกำเนิดและได้รับอนุมัติตามนโยบาย PUI89

## 1. วัตถุประสงค์และกฎบังคับ

ทะเบียนนี้ทำให้ภาพ วิดีโอ เฟรมที่แยกออกมา ป้ายกำกับ Ground Truth ที่สร้างอัตโนมัติ และ Dataset Split ทุกชิ้นตรวจสอบย้อนกลับไปยังแหล่งที่มาและขอบเขตการใช้งานที่อนุญาตได้ เป็นสะพานเชื่อมระหว่าง AI Capability Matrix กับการทดลอง Dataset/Model ในอนาคต

1. ใช้เชิงพาณิชย์เท่านั้น: สิทธิ์ Non-commercial, Research-only, Personal-use, ไม่ชัดเจน หรือขัดแย้งกัน ไม่ผ่านเกณฑ์
2. Media-origin neutrality: ภาพ วิดีโอ และข้อมูลดิบจากเซนเซอร์สามารถมาจากทุกประเทศรวมถึงจีนได้ หากสิทธิ์เชิงพาณิชย์ระดับไฟล์ Provenance และ Privacy ผ่านการตรวจ ส่วนเทคโนโลยีที่มีต้นกำเนิด/การควบคุมจากจีนและการประมวลผลในจีนยังถูกห้าม หากไม่ทราบการควบคุมหรือสถานที่ประมวลผลให้ HOLD
3. ต้องมีหลักฐานก่อนใช้: URL ผลค้นหา Badge ใน Model Card ดาวน์โหลดฟรี หรือการเปิดดูสาธารณะ ไม่ใช่หลักฐาน License เชิงพาณิชย์
4. ตรวจสิทธิ์แยกตามกิจกรรม: เข้าถึง ดาวน์โหลด จัดเก็บ แก้ไข Annotation, ML Training, Evaluation, Publication, Redistribution และ Commercial Product Use
5. Code, Model Weights, Dataset, Image, Video, Annotation และ Metadata อาจมีสิทธิ์ต่างกัน
6. เอกสารนี้ไม่อนุมัติดาวน์โหลด ซื้อ สมัครบริการ ใช้ External API ประมวลผล Cloud หรือถ่ายภาพภาคสนาม
7. พบแหล่งข้อมูล ≠ ได้ไฟล์; ได้ไฟล์ ≠ ผ่านสิทธิ์; ผ่านสิทธิ์ ≠ สร้าง Automatic Ground Truth; สร้าง Ground Truth ≠ Benchmark; Benchmark ≠ Validate ผลิตภัณฑ์

## 2. ไฟล์ทะเบียน

| ไฟล์ | วัตถุประสงค์ |
|---|---|
| datasets/register/coconut_harvest_ai_assets.csv | ภาพ/วิดีโอผลและทะลายมะพร้าว รวมเรือนยอดสูง |
| datasets/register/sentinel_assets.csv | พื้นผิว สิ่งกีดขวาง งานตรวจสอบ และหลักฐานเซนเซอร์หุ่นยนต์ |
| datasets/register/ai_home_assets.csv | Lobby/Corridor/Doorway และสิ่งกีดขวางในพื้นที่ส่วนกลางคอนโด |
| datasets/register/ai_nomad_assets.csv | พื้นผิว ทางลาด ธรณีประตู และสิ่งกีดขวางสำหรับรถช่วยเคลื่อนที่ 4 ล้อ |
| datasets/register/global_suv_assets.csv | ผู้ใช้ถนน บริบทถนน อากาศ อันตราย และน้ำบนถนน |
| datasets/register/step_through_scooter_assets.csv | มุมมองผู้ขับ ผู้ใช้ถนน พื้นผิว หลุม น้ำ และอันตราย |

CSV แต่ละไฟล์มีเฉพาะ Header โดยตั้งใจ ให้สร้างหนึ่งแถวต่อหนึ่ง Asset ต้นฉบับ หากใช้วิดีโอ ให้ลงทะเบียนวิดีโอต้นฉบับและเฟรมที่แยกออกมาแต่ละเฟรมแยกกัน โดยเชื่อม Parent Video และ Timestamp ห้ามใช้หนึ่งแถวแทนคอลเลกชันที่ไม่เกี่ยวข้องกัน

## 3. กลุ่มฟิลด์ที่ต้องบันทึก

| กลุ่ม | ฟิลด์และความหมาย |
|---|---|
| ตัวตน | asset_id (รหัส PUI89 ถาวร), product_id, asset_type (image/video/frame/depth/pointcloud/other), record_status |
| แหล่งที่มา | source_title, source_url, source_owner, creator, source_platform, capture_date, access_date, original_filename |
| License | license_name, license_version, license_url, license_evidence_ref, attribution_text, license_review_status, reviewer, review_date, review_notes |
| กิจกรรมที่อนุญาต | ฟิลด์ yes/no/unknown แยกสำหรับ commercial_use, ml_training, evaluation, modification, annotation, publication, redistribution, local_storage และ derivative_frames |
| Origin/Provenance | creator_country, source_country, controlling_entity, hosting_country, supplier_origin, origin_review_status, origin_evidence_ref |
| ความสมบูรณ์ไฟล์ | sha256, file_size_bytes, mime_type, width_px, height_px, duration_ms, frame_rate_fps, codec, metadata_status, transformation_log |
| บริบท | capture_location_code (ไม่ระบุตัวบุคคล), environment, lighting, weather, sensor_type, viewpoint, range_m, session_id, parent_asset_id, frame_timestamp_ms |
| Automatic Ground Truth | task_ids, class_labels, label_generation_method, ground_truth_source, rule_or_simulator_version, source_ref, unknown_policy |
| ความเป็นส่วนตัว | personal_data_present, consent_status, face_plate_screening, privacy_review_status, retention_rule |
| ML Governance | split_group_id, dataset_split, leakage_check_status, duplicate_check_status, intended_use, approval_status, approval_scope, notes |

หากไม่ทราบให้ใช้ unknown ห้ามเดา ใช้วันที่/เวลา ISO 8601 หน่วย SI และคำศัพท์ควบคุม ห้ามบันทึกชื่อบุคคล ที่อยู่ส่วนตัว เบอร์โทร หรือข้อมูลส่วนบุคคลที่ไม่จำเป็น

## 4. คำศัพท์สถานะ

วงจรชีวิต Asset:
- DISCOVERED — พบแหล่งข้อมูลที่อาจใช้ ยังไม่อนุมัติ
- METADATA_PENDING — กำลังตรวจข้อมูลแหล่งที่มา
- RIGHTS_HOLD — หลักฐาน License/Commercial Use ไม่ครบหรือกำกวม
- ORIGIN_HOLD — ยังไม่ชัดเจนเรื่องต้นกำเนิด/การควบคุม
- REJECTED_RIGHTS — สิทธิ์ไม่ผ่านนโยบาย PUI89
- REJECTED_ORIGIN — ต้นกำเนิด/การควบคุมขัดต่อนโยบาย PUI89
- APPROVED_FOR_ACQUISITION — เจ้าของอนุมัติการจัดหา หลังผ่านสิทธิ์และต้นกำเนิดเท่านั้น ไม่อนุมัติการใช้จ่ายหรือบริการแบบชำระเงิน
- ACQUIRED_UNVERIFIED — ได้ไฟล์ไว้ในพื้นที่จัดเก็บที่อนุมัติ แต่ยังไม่ตรวจ Integrity/Privacy ครบ
- INTEGRITY_VERIFIED — บันทึก SHA-256 และ Metadata แล้ว
- AUTO_GT_PENDING — ยังไม่สร้าง Ground Truth ด้วยวิธี deterministic/synthetic/sensor
- AUTO_GT_GENERATED_PENDING_QA — มี Label ที่สร้างอัตโนมัติแล้ว แต่ยังตรวจ integrity/consistency ไม่ครบ
- AUTO_GT_VERIFIED — ตรวจ provenance ของการสร้าง กฎ deterministic และ integrity checks ผ่านสำหรับงาน/เวอร์ชันที่ระบุ ไม่ใช่การ Validate ทางกายภาพโดยอิสระ
- SPLIT_ASSIGNED — กำหนด Split Group และ Partition โดยคุม Leakage แล้ว
- EXCLUDED — ตัดออกจาก Dataset พร้อมเหตุผล
- REVOKED — สิทธิ์ถูกถอนหรือหลักฐานใช้ไม่ได้ ต้องกักกัน/นำออกจาก Workflow ที่อนุญาตตามการทบทวนด้านกฎหมาย

สถานะการตรวจ: PASS, FAIL, HOLD, NOT_REVIEWED, NOT_APPLICABLE การไม่มีหลักฐาน License หรือ Origin ห้ามระบุ PASS

สถานะการใช้ Dataset: NOT_FOR_USE, METADATA_ONLY, EVALUATION_ONLY, TRAINING_AND_EVALUATION, PUBLICATION_RESTRICTED ใช้เฉพาะเมื่อสิทธิ์ที่แน่นอนอนุญาต ห้ามอนุมานสิทธิ์หนึ่งจากอีกสิทธิ์หนึ่ง

## 5. การตรวจสิทธิ์และต้นกำเนิดที่บังคับ

ก่อนจัดหาหรือใช้ ML ต้องเก็บข้อความ License ที่แน่นอนหรือหลักฐานอ้างอิงถาวร และตรวจ:
- เจ้าของ Asset ผู้สร้าง และผู้อัปโหลดมีอำนาจให้สิทธิ์หรือไม่
- ชื่อ/เวอร์ชัน License และเงื่อนไขแพลตฟอร์ม ข้อจำกัดสัญญา Attribution, Share-alike, Field-of-use หรือ No-derivatives
- สิทธิ์เชิงพาณิชย์ชัดเจน และสิทธิ์แยกสำหรับ ML Training, Evaluation, Modification, Annotation, Publication และ Redistribution
- License ครอบคลุมตัวภาพ/วิดีโอ ไม่ใช่แค่เว็บไซต์หรือโค้ดรอบข้าง
- Model Release, Property Release, ข้อจำกัดสถานที่ และ Privacy/Consent เมื่อเกี่ยวข้อง
- ประเทศที่สร้าง เจ้าของ/ผู้ดูแล องค์กรควบคุม Supplier ที่เกี่ยวข้อง และความสัมพันธ์ด้าน Hosting/Control
- หลักฐานไม่ชัดหรือขัดแย้งให้ HOLD หากเป็น Non-commercial/Research-only/Personal-use หรือแหล่งกำเนิดต้องห้าม ให้ Reject

Search Thumbnail, Social Media Post, หน้าเว็บสาธารณะ, ป้าย Free, Badge Creative Commons ที่ไม่ตรวจ Variant/แหล่งต้นฉบับ, License โค้ดที่ไม่เกี่ยวข้อง หรือหน้า Dataset ที่ไม่ระบุสิทธิ์ภาพต้นฉบับ ไม่เพียงพอเมื่อใช้เพียงอย่างเดียว

## 6. Metadata เฉพาะผลิตภัณฑ์

### ผลิตภัณฑ์ 1 — Coconut Harvest AI

สำหรับภาพตัวอย่างเรือนยอดสูง ต้องบันทึก:
- tree_height_m, tree_height_method, tree_height_uncertainty_m
- canopy_height_m, canopy_height_method, canopy_height_uncertainty_m
- camera_to_target_distance_m เป็นคนละค่ากับความสูงต้น/เรือนยอด ห้ามใช้แทนกัน
- camera_height_m, viewpoint_elevation_m, view_angle_deg, tree_id, orchard_id และ cultivar
- C01 appearance_group: หนึ่งใน 4 กลุ่มลักษณะภายนอกที่สังเกตได้ตาม Canonical Registry สร้างจากพารามิเตอร์ฉากสังเคราะห์หรือกฎ deterministic เท่านั้น ห้ามอนุมานความแก่ทางชีวภาพ พันธุ์ คุณภาพภายใน หรือความพร้อมเก็บเกี่ยว และห้ามใช้ Human Annotation
- fruit_count_visible, bunch_id, occlusion_level และ harvest_outcome เฉพาะเมื่อสังเกตและยืนยันจริง

เป้าหมายความครอบคลุม: ความสูงต้น/เรือนยอด 0–30 ม.; ชุดเริ่มต้นที่วัดจริง 0–20 ม. ยอมรับได้ ต้องแยกความสูงกับระยะกล้องถึงเป้าหมาย เก็บภาพจากพื้นหรือแท่นยกที่ปลอดภัยและได้รับอนุญาตเท่านั้น ห้ามปีนต้นไม้หรือเก็บภาพด้วยวิธีเสี่ยง

### ผลิตภัณฑ์ 2 — Sentinel

บันทึก Configuration เซนเซอร์จริง (RGB/Depth/Stereo/LiDAR/IMU), ตำแหน่งติดตั้ง, Calibration, Pose หุ่นยนต์เมื่อทราบ, คลาสพื้นผิว, Ground Truth ความชัน/ความขรุขระ, ขนาด/ระยะสิ่งกีดขวาง และสุขภาพเซนเซอร์ ห้ามติด Label ว่าผ่านได้จากภาพอย่างเดียวเมื่อจำเป็นต้องมีค่าทางกายภาพจริง

### ผลิตภัณฑ์ 3 — AI HOME

จำกัดสถานการณ์เฉพาะพื้นที่ส่วนกลางคอนโด เช่น Lobby, Corridor และ Doorway บันทึกรหัสโซน ชนิดพื้น แสง กระจก/พื้นสะท้อน ประเภทสิ่งกีดขวาง ตำแหน่งเซนเซอร์ และ Privacy Review ห้ามเก็บภาพห้องส่วนตัวหรือทำ Face Identification

### ผลิตภัณฑ์ 4 — AI NOMAD

บันทึกมุมมองแพลตฟอร์ม 4 ล้อ ชนิดพื้น/พื้นผิว ความชันทางลาด ความสูงธรณีประตู/ขั้น ขนาดสิ่งกีดขวาง น้ำหนักบรรทุกเฉพาะเมื่อวัดจริง สถานะการเคลื่อนที่ และ Configuration เซนเซอร์ แยกหลักฐานใน/นอกอาคารที่ควบคุมการทดสอบออกจากกัน

### ผลิตภัณฑ์ 5 — AI Global SUV

บันทึก Configuration กล้อง/Radar/LiDAR, Calibration, Pose รถและเซนเซอร์, ประเภทถนน, อากาศ/แสง, คลาสผู้ใช้ถนน, Timestamp เหตุการณ์ และค่ามาตรฐานจริง สำหรับ Label ความลึกน้ำ ต้องระบุวิธีวัดทางกายภาพและความไม่แน่นอน ลักษณะภาพเพียงอย่างเดียวไม่ใช่ Ground Truth ของความลึก

### ผลิตภัณฑ์ 6 — AI Step-Through Scooter

บันทึกมุมมองผู้ขับ/กล้อง ตำแหน่งติดตั้งและแรงสั่น พื้นถนน หลุม/เศษวัสดุ/น้ำ อากาศ/แสง ความเร็วเฉพาะเมื่อวัดจริง Configuration เซนเซอร์ และ Reference ของ Event Lead Time สำหรับความลึกน้ำท่วมต้องใช้ Ground Truth ที่วัดจริง ห้ามอนุมานความปลอดภัยในการขี่ลุยน้ำจากภาพ

## 7. กฎวิดีโอและเฟรมที่แยกออกมา

1. ลงทะเบียนวิดีโอต้นฉบับเป็น Asset แยก พร้อมสิทธิ์ แหล่งที่มา และ SHA-256
2. ลงทะเบียนเฟรมแต่ละเฟรมแยก พร้อม parent_asset_id, timestamp_ms และวิธี/เวอร์ชันการ Extract
3. บันทึกอัตรา Sampling และ Temporal Filtering พร้อมเชื่อม Source Video ID ในทุกไฟล์อนุพันธ์
4. ห้ามแบ่งเฟรมที่อยู่ติดกันจากวิดีโอ/Session เดียวกันไปอยู่ Train, Validation และ Test คนละชุด
5. จัดกลุ่มตามสวน/ต้น/Session, อาคาร/พื้นที่/Session, เส้นทาง/วัน/Session หรือรถ/ผู้ขับ/Session ตามงาน
6. ตรวจ Near-duplicate ระหว่างวิดีโอและ Burst จากกล้อง พร้อมเก็บรายงาน
7. เก็บเฉพาะ Metadata/ไฟล์อนุพันธ์ที่ License ต้นทางอนุญาต เมื่อสิทธิ์ถูกถอน ต้องดำเนินการกับเฟรมและ Manifest ที่เกี่ยวข้องด้วย

## 8. การแบ่ง Dataset และควบคุม Data Leakage

- กำหนด split_group_id เป็นหน่วยอิสระจริงก่อนแบ่งชุด
- ใช้ Group-wise Train/Validation/Test เช่น ต้น/สวน, Robot Mission/Site, อาคาร/Session, เส้นทาง/วัน หรือรถ/ผู้ขับ/Session
- ล็อก Test Data ห้ามใช้ปรับ Threshold, Prompt, เลือกโมเดล หรือนโยบาย Annotation
- แยก Simulation/Synthetic ด้วย Domain Label; ห้ามรวมผลกับ Real-world Test
- ตรวจ SHA-256 และ Perceptual/Near-duplicate ก่อนแบ่งชุด
- บันทึก Split Algorithm, Random Seed, วันที่, Code/Config Version และ Manual Override
- การแบ่งใหม่ต้องสร้าง Dataset Version ใหม่พร้อมเหตุผลเป็นลายลักษณ์อักษร

## 9. Integrity, Storage และ Audit

- คำนวณ SHA-256 จาก Byte ของไฟล์ต้นฉบับหลังได้รับอนุมัติให้จัดหาเท่านั้น ห้ามสร้างหรือคัดลอก Hash จากหน้าเว็บ
- เก็บไฟล์ต้นฉบับแบบ Read-only; ไฟล์อนุพันธ์ต้องมี Asset ID และ Hash ใหม่
- จัดเก็บเฉพาะใน Local Storage ที่เจ้าของอนุมัติและควบคุมสิทธิ์ เอกสารนี้ไม่อนุมัติ Public Bucket หรือ Cloud Upload
- เก็บ Change Log แบบ Append-only สำหรับการเปลี่ยนสิทธิ์ Metadata, Annotation, Split และการเพิกถอน
- ห้าม Commit ไฟล์ภาพ/วิดีโอ Binary หรือข้อมูลส่วนบุคคลลง Git ให้เก็บเฉพาะ Schema, Metadata Template และเอกสาร
- การโอนย้ายไฟล์ในอนาคตต้องตรวจ Hash ก่อน/หลังและบันทึกผู้ดูแล/วันที่
- Checksum พิสูจน์ความสมบูรณ์ไฟล์ ไม่ได้พิสูจน์ลิขสิทธิ์ Provenance หรือความจริงของ Label

## 10. มาตรฐานการสร้าง Automatic Ground Truth

ห้าม Human Annotation, Manual Label Correction และ Pseudo-labels ในทั้ง 12 หัวข้อ สร้าง Label ได้จาก Synthetic Scene Geometry, Simulator States, Physics, Direct Sensor Measurements, Calibrated Geometry, Deterministic Rules และ Metadata ที่ตรวจสอบที่มาได้เท่านั้น
- บันทึก topic_id, label_generation_method, ground_truth_source, source_ref, เวอร์ชัน Generator/Rule และ Asset Hash
- แยก Synthetic Ground Truth ออกจากค่าที่วัดจากระบบจริงเสมอ ผลจาก Simulation ไม่ใช่ Physical Validation
- ห้ามใช้ AI/Model Predictions เป็น Ground Truth หรือวนกลับมาเป็น Pseudo-labels
- หากหลักฐานที่อนุญาตไม่เพียงพอ ให้ใช้ UNKNOWN ห้ามเดาหรือแก้ Label ด้วยมือ
- ใช้ Deterministic Schema, Range, Geometry, Timestamp, Integrity และ Consistency Checks พร้อมเก็บรายการที่ไม่ผ่านและเหตุผล ห้ามแก้ไขด้วยมือ
- Independent Physical Ground Truth ที่จำเป็นต้องมาจากกระบวนการวัดด้วยเซนเซอร์/Reference แยกต่างหากและตรวจสอบย้อนกลับได้ ไม่ใช่ Human Annotation

## 11. ประตูการอนุมัติ

| Gate | หลักฐานที่ต้องมี | สถานะที่อนุญาต |
|---|---|---|
| R0 — Candidate | พบแหล่งข้อมูลและกำหนด Asset ID | DISCOVERED |
| R1 — Rights | ตรวจ License ของ Asset และสิทธิ์ Commercial/ML ที่ชัดเจน | PASS หรือ HOLD/FAIL |
| R2 — Origin | ตรวจประเทศ เจ้าของ/ผู้ควบคุม และ Supplier เทียบกับนโยบาย PUI89 | PASS หรือ HOLD/FAIL |
| R3 — Acquisition | เจ้าของอนุมัติขอบเขตและวิธีจัดหาโดยชัดแจ้ง | APPROVED_FOR_ACQUISITION |
| R4 — Integrity/Privacy | Hash ไฟล์ Metadata Privacy/Consent และ Storage Review | INTEGRITY_VERIFIED |
| R5 — Automatic Ground Truth | แหล่ง Synthetic/Simulator/Sensor, เวอร์ชัน Generator/Rule, Integrity Checks และการใช้ UNKNOWN | AUTO_GT_VERIFIED |
| R6 — Split | Group-wise Split, Duplicate/Leakage Check และ Manifest Version | SPLIT_ASSIGNED |
| R7 — Experiment | Dataset Version ที่ทำซ้ำได้ Benchmark Protocol และ Model ที่อนุมัติ | อนุมัติเฉพาะการทดลองที่ระบุ |

ห้ามเลื่อน Gate โดยการอนุมาน หากสิทธิ์/ต้นกำเนิดถูกเพิกถอน ให้ Asset และไฟล์อนุพันธ์ที่เกี่ยวข้องกลับไป HOLD/REVOKED และระงับ Dataset Version ที่พึ่งพาข้อมูลดังกล่าวเพื่อทบทวน

## 12. ลำดับดำเนินงานทันที

1. สร้าง Candidate Record จากแหล่งข้อมูลที่พบ โดยยังไม่ดาวน์โหลดไฟล์
2. ตรวจสิทธิ์แหล่งต้นฉบับและสิทธิ์ Commercial ML ที่แน่นอน
3. ตรวจ Media Provenance แยกจากการตรวจต้นกำเนิด/การควบคุมของ non-media technology และสถานที่ประมวลผล
4. ขอเจ้าของอนุมัติขอบเขตและวิธีจัดหา
5. หลังอนุมัติแล้วเท่านั้น จึงจัดหาไฟล์ที่อนุญาต คำนวณ Hash และตรวจ Metadata
6. พัฒนา Automatic Ground-Truth Generator และ Deterministic Quality Checks แยกตามหัวข้อ โดยไม่สร้างกระบวนการ Human Annotation
7. กำหนด Group/Split โดยควบคุม Leakage
8. เผยแพร่ Dataset Manifest และ Evidence Report ก่อนเริ่มทดลองโมเดล

**สถานะหลักฐานปัจจุบัน:** PR นี้เพิ่มเฉพาะเอกสารและ CSV Template ว่าง ไม่ได้เพิ่มภาพ/วิดีโอจริง ไม่ได้ยืนยันการผ่าน License ไม่ได้สร้าง Dataset ไม่ได้สร้าง Label ไม่ได้คำนวณ Hash ของ Asset และไม่ได้ Benchmark โมเดล

---
**PUI89 — Independent AI & Robotics Initiative**  
**Build the Core. Prove the Products. Scale Globally.**
