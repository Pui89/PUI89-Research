# PUI89 AI Training Pipeline — v1.0 (ภาษาไทย)

**สถานะ:** กำหนดสถาปัตยกรรมแล้ว / พัฒนาเครื่องมือตรวจ Manifest แล้ว; ยังไม่มีการฝึกโมเดลและยังไม่มีชุดข้อมูลที่ได้รับอนุมัติจากเอกสารนี้

## เป้าหมาย
สร้างกระบวนการเตรียมข้อมูลและหลักฐานแบบ Local-first ที่ใช้ร่วมกันได้กับผลิตภัณฑ์ PUI89 ทั้ง 6 รายการและงานวิจัย 12 หัวข้อ โดยแยกตัวฝึกโมเดลตามชนิดงาน เช่น classification, detection, segmentation, depth, temporal prediction, navigation และ control

## ด่านบังคับก่อนฝึก
1. **สิทธิ์:** ต้องมีหนังสือหรือหลักฐานจากผู้มีอำนาจที่ระบุสิทธิ์ Commercial ML Training, validation/testing, fine-tuning และ model deployment อย่างชัดเจน รวมถึงสิทธิ์ในงานอนุพันธ์/เผยแพร่ต่อเมื่อจำเป็น
2. **แหล่งที่มาและข้อจำกัดต้นกำเนิด:** ตรวจผู้สร้างต้นฉบับ ประเทศที่บันทึกสื่อ ผู้ถือผลประโยชน์/ผู้ควบคุม ระบบจัดเก็บ และประเทศที่ประมวลผล ภาพ วิดีโอ และข้อมูลดิบจากเซนเซอร์สามารถมาจากทุกประเทศรวมถึงจีนได้ หากสิทธิ์เชิงพาณิชย์สำหรับ AI Training, provenance และ privacy ผ่านการตรวจระดับไฟล์ ส่วนเทคโนโลยีที่มีต้นกำเนิด/การควบคุมจากจีนและการประมวลผลในจีนยังถูกห้าม หากไม่ทราบการควบคุมหรือสถานที่ประมวลผลให้ HOLD
3. **ความเป็นส่วนตัวและความปลอดภัย:** ต้องผ่าน consent, property permission, การลดข้อมูลส่วนบุคคล, retention/deletion และ safety review
4. **คุณภาพข้อมูล:** ตรวจ schema, ไฟล์เสีย, ภาพซ้ำ, คุณภาพ label, ความครอบคลุม class และ data leakage
5. **ทำซ้ำได้:** บันทึก dataset snapshot/hash, split manifest, code/config version, seed, environment และ model checkpoint hash
6. **ต้นทุน:** ใช้ทรัพยากรฟรี/ในเครื่องเท่านั้น ห้ามใช้ paid API, cloud GPU, subscription, ซื้อข้อมูล หรือ GitHub Actions โดยไม่ได้รับอนุมัติ และห้ามใช้ Kaggle

## 6 ผลิตภัณฑ์ / 12 workstreams
- Coconut Harvest AI: C01 จำแนกกลุ่มลักษณะภายนอกมะพร้าว; C02 ระบุตำแหน่ง 3 มิติและสร้างเรขาคณิตภายใต้การบัง
- AI HOME: H01 ประเมินการมีคนอยู่โดยไม่ระบุตัวตน; H02 ตรวจจับอันตรายหลายเซนเซอร์โดยคำนึงถึงความขัดข้องของเซนเซอร์
- Sentinel: S01 ประเมินการผ่านพื้นผิวตามเงื่อนไขของหุ่นยนต์; S02 แยกแรงสั่นจากพื้นผิวและความผิดปกติของหุ่นยนต์ด้วยหลักฟิสิกส์
- AI NOMAD: N01 สร้างเหตุการณ์การจัดการสัมภาระจากข้อมูลเซนเซอร์; N02 ตรวจความเสื่อมของระบบระบายความร้อนด้วย thermal-model residual และควบคุมพลังงาน
- Global SUV: V01 รับรู้ถนนและอันตรายจากน้ำ; V02 ประเมินความเสี่ยงจากหลายเซนเซอร์แบบ asynchronous พร้อม fault-aware abstention
- Step-Through Scooter: M01 ประเมินความลึกน้ำจากมุมมองผู้ขับขี่และอันตรายต่อรถสองล้อ; M02 ตรวจความผิดปกติด้านเสถียรภาพด้วยหลักฟิสิกส์เมื่อเซนเซอร์ขัดข้อง

## ลำดับ Pipeline
DISCOVER -> RIGHTS_HOLD/PASS -> AUTHORIZED_INGEST -> INTEGRITY_VERIFY -> AUTOMATIC_GROUND_TRUTH -> DETERMINISTIC_QA -> DEDUPLICATE -> GROUP_SPLIT -> BASELINE -> TRAIN -> EVALUATE -> MODEL_CARD -> RELEASE_REVIEW

- ห้ามนำ sample เข้า training หาก Manifest ไม่ผ่านทุกด่าน
- แบ่ง train/validation/test ตาม session, site, vehicle, person, orchard หรือ sequence ด้วย group_id เพื่อป้องกันภาพใกล้เคียงกันรั่วข้ามชุด
- ล็อก test set และห้ามใช้ test set ปรับโมเดล
- เริ่มจาก baseline ที่เรียบง่ายก่อนโมเดล VLM หรือ world model ที่ซับซ้อน
- รายงาน per-class metrics, calibration/uncertainty, ประสิทธิภาพแยกสภาพแวดล้อม, failure cases และ confidence intervals ตามความเหมาะสม
- งานที่เกี่ยวข้องกับความปลอดภัยต้องมี uncertainty/abstention และ safe-hold; AI เป็นคำแนะนำจนกว่าจะผ่านการตรวจสอบแยกต่างหาก
- ห้ามต่อโมเดลเข้ากับ actuator โดยตรง

## การตรวจ Manifest ในเครื่อง
ใช้ Python standard library:

    python tools/training/validate_dataset_manifest.py data/manifests/approved_samples.jsonl

Exit code: 0=PASS, 1=HOLD, 2=ไม่พบไฟล์ เครื่องมือนี้ตรวจ metadata ตามที่ระบุเท่านั้น ไม่ใช่การตรวจสอบใบอนุญาตทางกฎหมายโดยอิสระ


## Dataset Rights Gate และนโยบาย Zero-Human-Labeling (v2)

ยกเลิกแนวทาง Readiness แบบเดิมที่ต้องใช้ Annotation และ Agreement สำหรับ PUI89 ห้าม Human Annotation, Manual Label Correction และ Pseudo-labels ทั้งหมด Ground Truth ต้องมาจาก Synthetic Scene Geometry, Simulator States, Physics, Direct Sensor Measurements, Calibrated Geometry, Deterministic Rules หรือ Metadata ที่ตรวจสอบที่มาได้เท่านั้น หากหลักฐานไม่พอให้ใช้ UNKNOWN และห้ามใช้ AI Predictions เป็น Ground Truth

รัน Unit Tests:

    python -m pytest -q tests/test_dataset_readiness_gate.py

รัน Gate ในเครื่องด้วย Manifest 3 ชุดที่ตรวจสอบแล้ว:

    python tools/data_intake/dataset_readiness_gate.py --manifest path/to/assets.json --labels path/to/automatic_ground_truth.json --splits path/to/group_splits.json --out path/to/readiness_report.json

แต่ละ Asset ต้องมีหลักฐาน Source และ Rights Holder ที่แน่นอน สิทธิ์เข้าถึง/ดาวน์โหลด/ใช้เชิงพาณิชย์/AI Training/Derivative ที่ระบุชัดเจน ผลตรวจ Rights/Provenance/Privacy/Technology Exclusion, SHA-256, Group ID และ Split แยกกัน สื่อภาพ/วิดีโอไม่ถูกจำกัดตามประเทศต้นกำเนิด แต่เทคโนโลยี non-media ที่มีต้นกำเนิด/การควบคุมจากจีนและการประมวลผลในจีนถูกห้าม กลุ่ม Train/Validation/Test ต้องไม่ซ้ำกัน

สถานะสูงสุดจากระบบอัตโนมัติคือ READY_FOR_FOUNDER_APPROVAL ซึ่งยังไม่ใช่การอนุมัติ Training ต้องมีผู้ตรวจที่ได้รับอำนาจตรวจหลักฐานโดยอิสระและบันทึกการอนุมัติแยกต่างหากก่อนฝึก เอกสารนี้ไม่ได้อนุมัติ Dataset ใด

## สถานะปัจจุบัน
- Pipeline specification: SPECIFIED
- Rights/provenance validator: IMPLEMENTED
- นำเข้าข้อมูลจริง: NOT STARTED
- ชุดข้อมูลที่ผ่านสิทธิ์: NONE VERIFIED
- ฝึกโมเดล: NOT STARTED
- ประเมินโมเดล: NOT STARTED
- ตรวจสอบผลิตภัณฑ์จริง: NOT STARTED

## งานถัดไป
1. ตรวจสิทธิ์ข้อมูลต้นทาง DOA โครงการ 2359/2361 และโครงการ KU โดยยังไม่โอนหรือนำเข้าข้อมูลก่อนมีหนังสืออนุญาต
2. จัดทำ schema สำหรับ Automatic Ground Truth และ evaluation protocol แยกตาม Canonical Topic ID ทั้ง 12 หัวข้อ โดยห้าม Human Annotation, Manual Correction และ Pseudo-labels
3. เมื่อมีข้อมูลผ่านสิทธิ์แล้ว จึงรัน baseline ขนาดเล็กในเครื่องและบันทึกข้อจำกัด compute
4. เพิ่ม trainer adapter หลังยืนยันชนิดโมเดล schema ข้อมูล และ compute ที่อนุญาต
