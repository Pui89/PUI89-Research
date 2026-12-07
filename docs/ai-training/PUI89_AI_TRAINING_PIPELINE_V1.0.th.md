# PUI89 AI Training Pipeline — v1.0 (ภาษาไทย)

**สถานะ:** กำหนดสถาปัตยกรรมแล้ว / พัฒนาเครื่องมือตรวจ Manifest แล้ว; ยังไม่มีการฝึกโมเดลและยังไม่มีชุดข้อมูลที่ได้รับอนุมัติจากเอกสารนี้

## เป้าหมาย
สร้างกระบวนการเตรียมข้อมูลและหลักฐานแบบ Local-first ที่ใช้ร่วมกันได้กับผลิตภัณฑ์ PUI89 ทั้ง 6 รายการและงานวิจัย 12 หัวข้อ โดยแยกตัวฝึกโมเดลตามชนิดงาน เช่น classification, detection, segmentation, depth, temporal prediction, navigation และ control

## ด่านบังคับก่อนฝึก
1. **สิทธิ์:** ต้องมีหนังสือหรือหลักฐานจากผู้มีอำนาจที่ระบุสิทธิ์ Commercial ML Training, validation/testing, fine-tuning และ model deployment อย่างชัดเจน รวมถึงสิทธิ์ในงานอนุพันธ์/เผยแพร่ต่อเมื่อจำเป็น
2. **แหล่งที่มา:** ตรวจผู้สร้างต้นฉบับ ประเทศที่เก็บข้อมูล ผู้ถือผลประโยชน์/ผู้ควบคุม เจ้าของระบบจัดเก็บ และประเทศที่ประมวลผล หากไม่ทราบให้ HOLD; ไม่ใช้ข้อมูลหรือทรัพยากรที่มีต้นกำเนิด/การควบคุม/การประมวลผลจากจีน
3. **ความเป็นส่วนตัวและความปลอดภัย:** ต้องผ่าน consent, property permission, การลดข้อมูลส่วนบุคคล, retention/deletion และ safety review
4. **คุณภาพข้อมูล:** ตรวจ schema, ไฟล์เสีย, ภาพซ้ำ, คุณภาพ label, ความครอบคลุม class และ data leakage
5. **ทำซ้ำได้:** บันทึก dataset snapshot/hash, split manifest, code/config version, seed, environment และ model checkpoint hash
6. **ต้นทุน:** ใช้ทรัพยากรฟรี/ในเครื่องเท่านั้น ห้ามใช้ paid API, cloud GPU, subscription, ซื้อข้อมูล หรือ GitHub Actions โดยไม่ได้รับอนุมัติ และห้ามใช้ Kaggle

## 6 ผลิตภัณฑ์ / 12 workstreams
- Coconut Harvest AI: P01 ประเมินความสุกมะพร้าว 4 ระยะ; P02 ตรวจนับผลและระบุตำแหน่ง 3 มิติ
- AI HOME: P03 ตรวจจับอันตรายในพื้นที่ภายในแบบไม่ระบุตัวบุคคล; P04 การนำทางที่คำนึงถึงมนุษย์และ safe-hold
- Sentinel: P05 การรับรู้พื้นผิว/สิ่งกีดขวาง/การลื่น; P06 เสถียรภาพและการคาดการณ์การเสียสมดุล
- AI NOMAD: P07 free-space/traversability; P08 ปฏิสัมพันธ์ล้อกับพื้นและการคาดการณ์การติดขัด
- Global SUV: P09 multimodal temporal road-hazard world model; P10 ECHO-Safe evidence-conditioned risk
- Step-Through Scooter: P11 ตรวจน้ำท่วมและประมาณระดับน้ำ; P12 action-conditioned two-wheeler world models

## ลำดับ Pipeline
DISCOVER -> RIGHTS_HOLD/PASS -> INGEST -> PROFILE -> LABEL_QA -> DEDUPLICATE -> GROUP_SPLIT -> BASELINE -> TRAIN -> EVALUATE -> MODEL_CARD -> RELEASE_REVIEW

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
2. จัดทำ annotation schema และ evaluation protocol แยก P01–P12 ควบคู่กัน
3. เมื่อมีข้อมูลผ่านสิทธิ์แล้ว จึงรัน baseline ขนาดเล็กในเครื่องและบันทึกข้อจำกัด compute
4. เพิ่ม trainer adapter หลังยืนยันชนิดโมเดล schema ข้อมูล และ compute ที่อนุญาต
