# PUI89 — ดัชนีการย้ายหัวข้อวิจัยและเอกสารเก่า

**วันที่:** 17 ธันวาคม 2026 | **สถานะ:** DOCUMENTED — บันทึกควบคุมขอบเขตใน Repository  
**แหล่งข้อมูลมาตรฐาน:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md`

## 1. ลำดับความสำคัญของแหล่งข้อมูล

1. `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` — ID เจ้าของผลิตภัณฑ์ ชื่อมาตรฐาน ขอบเขต และ GT
2. `PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md` — คำถาม สมมติฐาน ตัวแปร ผลลัพธ์ และเกณฑ์หักล้าง
3. `PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md` — วิธีดำเนินงานและประเมินผล
4. `SHARED_AI_CORE_11_STAGE_MASTER_SPEC.th.md` — โครงสร้างพื้นฐาน 11 ขั้นตอนและการจับคู่ 12 หัวข้อ
5. `tools/shared_ai_core/portfolio_12x6.json` และ `src/pui89_core/topics.py` — ดัชนี Metadata สำหรับเครื่อง/Runtime ซึ่งต้องตรงกับ Registry

หากเอกสารเก่าขัดแย้ง ให้ยึด Registry และ Protocol ปัจจุบัน

## 2. เอกสารที่ถูกแทนที่และเก็บไว้เพื่อประวัติ

รายการต่อไปนี้เป็น Historical traceability เท่านั้น ห้ามใช้เป็นนิยามหัวข้อปัจจุบัน:
- `docs/portfolio/PUI89_SIX_PRODUCT_TWELVE_TOPIC_FULL_OPTIONS_V1.0.md` — แผน P01–P12 วันที่ 9 ธันวาคม
- `docs/q1-publication/PUI89_12_TOPIC_Q1_RESEARCH_AND_COLLABORATION_FRAMEWORK_2026-12-05.md` และ `.th.md` — ภาพรวมหัวข้อวันที่ 5 ธันวาคม
- `docs/q1-publication/PUI89_12_TOPIC_SHARED_AI_CORE_MODEL_AND_METHOD_MAPPING_2026-12-16.md` Version 1.0 — วิธีเก่าที่ถูกแทน; Version 2.0 อ้างอิง Scope ปัจจุบัน
- `docs/ai-training/PUI89_12_Q1_TOPIC_ANNOTATION_SCHEMA_REGISTER_V1.0.json` และ `PUI89_P01_P12_ANNOTATION_SCHEMAS_V1.0.json` — Legacy P01–P12 schemas ที่เก็บถาวร
- `datasets/intake-manifests/PUI89_6_PRODUCT_12_TOPIC_DATA_NEEDS_MATRIX_V1.0.csv` — Intake matrix เก่า; ห้ามถือว่า P08 four-wheel task เป็น N01/N02
- `docs/portfolio/PUI89_72_PRODUCT_TOPIC_APPLICABILITY_MATRIX_V1.0.csv` — Historical 6×12 matrix ใช้ P01–P12
- `reports/shared_ai_core/PUI89_72_WORKSTREAM_EXECUTION_STATUS_2026-12-13.csv` และ `PUI89_PORTFOLIO_READINESS_72_WORKSTREAMS_2026-12-13.csv` — Historical snapshots ไม่ใช่ Registry C/S/H/N/V/M
- `docs/PUI89_SIX_PRODUCT_TWELVE_TOPIC_SYSTEM_UPGRADE_MASTER_PLAN_2027_2028.md` — เก็บเป็น Engineering strategy; title register เก่าไม่ใช่แหล่งกำหนด Scope

ห้ามจับคู่ P01–P12 กับ C01/C02/S01/S02/H01/H02/N01/N02/V01/V02/M01/M02 โดยอัตโนมัติ การย้ายรหัสต้องมี Crosswalk ที่ให้เหตุผลและได้รับอนุมัติ ห้ามอนุมานจากลำดับผลิตภัณฑ์

## 3. การแก้ไขขอบเขต AI NOMAD N01/N02

นิยามเดิมที่ยกเลิก:
- N01: Adaptive Wheel–Terrain Interaction สำหรับผู้ช่วยสี่ล้อ
- N02: Uncertainty-aware Traversability/Mobility-failure prediction สำหรับหุ่นยนต์กลางแจ้งสี่ล้อ

นิยามปัจจุบัน:
- N01: Luggage handling-event reconstruction จากข้อมูลเซนเซอร์หลายโมดัล
- N02: Privacy-preserving travel free-space และ dynamic-obstacle perception

Wheel–terrain ยังอาจเป็น Product engineering ของ NOMAD แบบสี่ล้อ แต่ไม่ใช่ Paper scope N01/N02 ปัจจุบัน ห้ามใช้ ID เหล่านี้ซ้ำ

## 4. มาตรการหลักฐานและ Labeling

- Human review, Expert adjudication หรือ Manual annotation ในเอกสารเก่าไม่ใช่คำสั่งที่ใช้งาน
- นโยบายปัจจุบันห้าม Human annotation, Manual correction และ Pseudo-labels
- GT ที่อนุญาต: Deterministic geometry, physics, simulator state, direct sensor measurements และ traceable metadata
- เป้าหมายที่หลักฐานไม่พอคงเป็น UNKNOWN
- Metadata migration ไม่ได้อนุมัติ Dataset rights, acquisition, training, testing, novelty clearance หรือ physical validation

## 5. เครื่องมือตรวจสอบ

รันจาก Repository root:

```bash
python tools/shared_ai_core/validate_canonical_topic_registry.py
```

ตัวตรวจสอบ Standard Library นี้ตรวจ Registry, 12 topic records, title references ใน 72 portfolio workstreams และ Python runtime index แต่ไม่ตรวจ Archived documents, Scientific validity, Data rights, GT physics, novelty หรือผลทดลอง

## 6. การย้าย Dataset, Training และ Runtime

บันทึกการเปลี่ยนแปลงในดัชนีต้นฉบับ:
- `docs/ai-training/PUI89_AI_TRAINING_PIPELINE_V1.0.md` — ปรับ Canonical C/S/H/N/V/M table และ Automatic-GT stages; P01–P12 table ถูกแทน
- `docs/ai-training/PUI89_DATA_INTAKE_AND_RIGHTS_EVIDENCE_REGISTRY_V1.0.md` — Intake ใช้ Canonical IDs; ห้ามใช้ Legacy workstream IDs
- `datasets/intake-manifests/PUI89_6_PRODUCT_12_TOPIC_DATA_NEEDS_MATRIX_V1.0.csv` — 12 แถวเก่าระบุ ARCHIVED และชี้ Registry ใหม่
- `datasets/intake-manifests/PUI89_72_WORKSTREAM_INTAKE_MATRIX_v1.0.csv` — 72 แถวเป็น Generic pipeline dimensions ไม่ใช่ Research topic IDs
- `datasets/intake-manifests/README.md` — อธิบายความต่างของ IDs และ Intake policy
- `docs/q1-publication/PIRB_12_TOPIC_MAPPING.md` — ปรับ Topic labels/N01 event-impact metrics; Impact ไม่ใช่ Damage truth
- `docs/q1-publication/PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md` และฉบับไทย — แก้ N01/N02 GT targets/sources
- `tools/shared_ai_core/pipeline_registry.py` — Pipeline routing ใช้ C/S/H/N/V/M IDs
- `tools/shared_ai_core/portfolio_orchestrator.py` — Evaluation contracts ครบ 12 IDs
- `tools/shared_ai_core/task_adapters.py` — P01–P12 เป็น Generic task-archetype IDs ไม่ใช่ Research topics; Topic-to-trainer mapping ยัง NOT YET IMPLEMENTED
- Pipeline/Orchestrator tests ปรับให้คาดหวัง Canonical IDs แต่ยังไม่ได้รันใน Change นั้น

เอกสารอื่นที่ปรับ:
- `docs/q1-publication/end-to-end/01-coconut-harvest-ai.md` ถูกระบุ Superseded เพราะ Biological maturity/Human annotation ขัดกับ C01
- `docs/q1-publication/end-to-end/04-ai-nomad.md` ปรับเป็น N01 luggage-event และ N02 privacy-preserving travel perception
- `docs/q1-publication/PROJECT_STUDY_BLUEPRINTS.md` ระบุ Legacy
- `docs/q1-publication/TECHNOLOGY_BASELINE_AND_MODEL_MAP.md` เก็บเป็น Technology snapshot และกำหนด Canonical scope precedence
- `docs/q1-publication/PIRB_6_PRODUCT_PROFILES.md` ปรับ NOMAD เป็น handling-event/impact-exposure ไม่ใช่ Damage inference
- `docs/q1-publication/SHARED_AI_CORE_INTEGRATION.md` ตัด Human annotation จาก Observation/GT sources ที่อนุญาต

Founder D7 approval IDs เก่า เช่น `PR01-P01` ไม่ได้จับคู่กับ Canonical workstream IDs โดยอัตโนมัติ การย้าย Scope ไม่สืบทอด Training authorization; ต้องอนุมัติ D7 ใหม่โดยระบุ Canonical workstream หลังผ่าน D2–D6 และ Model readiness gates

Schema keys `d5_annotation` และ `annotation_version` คงไว้เพื่อ Compatibility เท่านั้น ความหมายปัจจุบันคือ Deterministic GT provenance/validation ไม่ใช่ Human annotation/Pseudo-label approval

### การแก้ Synthetic visual-scene scope (PR #162)

ตรวจ Branch `research/visual-synthetic-scenes-12topics-clean-20261217` เทียบ Registry และแก้:
- H02 ใช้ Sensor-fault-aware multimodal home-hazard evidence ไม่ใช่ Indoor robot navigation
- N01 ใช้ Smart-luggage handling events, contact impulses และ time-aligned inertial data; Impact ไม่ใช่ Damage proof
- N02 ใช้ Privacy-preserving travel free-space/dynamic-obstacle geometry และปิด Identity persistence
- ปรับ Scene geometry/Regression tests; Generator version 0.2.0
- PR #162 ยังเป็น DRAFT; Tests NOT YET EXECUTED; ไม่มี Training authorization หรือ Real-world validation

### Canonical dataset intake และเครื่องมือ

- `datasets/intake-manifests/PUI89_CANONICAL_12_TOPIC_DATA_NEEDS_20261217.csv` — Active 12-row dataset needs matrix แทน Legacy P01–P12
- `tools/training/task_registry.py` — C01–M02 task contracts; Baselines/GT sources มีเอกสาร แต่ Model adapters ยัง NOT_IMPLEMENTED และ `training_authorized=false`
- `tools/training/run_canonical_task_contract_smoke.py` และ `tools/training/test_all_workstream_smoke.py` — Metadata-only smoke/tests; ไม่มี Model training หรือ Performance metrics
- `schemas/dataset_manifest.schema.json` — v2.0 ใช้ Canonical topic IDs/ownership; `topic_id` เป็นหลัก ส่วน `workstream_id` เป็น Deprecated alias ไม่ใช่ 72-row workstream ID
- `tools/training/create_intake_record.py` — แนะนำ `--topic-id`; `--workstream-id` เป็น Deprecated alias; ปฏิเสธ P01–P12 และ Topic/Product mismatch
- `tools/training/validate_dataset_manifest.py` — ตรวจ Canonical IDs และ Product ownership
- `tools/training/tests/test_create_intake_record.py` และ `test_manifest_validator.py` — เขียน Regression tests สำหรับ Legacy-ID rejection/Topic-Product mismatch แต่ NOT YET EXECUTED
- `schemas/PUI89_ASSET_INTAKE_v1.0.schema.json` และ `tools/intake/validate_asset_manifest.py` — Legacy P01–P12; ห้ามใช้กับ C01–M02
- ทั้ง 12 หัวข้อยัง NOT DISCOVERED OR RIGHTS APPROVED; Matrix ไม่ได้อนุมัติ Dataset หรือ Training

## 7. การซิงโครไนซ์เว็บไซต์

การเปลี่ยนเว็บไซต์เตรียมไว้ใน Branch `feat/canonical-12-topic-alignment-20261217`; website `main` ไม่เปลี่ยนและยังไม่เผยแพร่

ไฟล์ที่ปรับใน Branch:
- `ai-core.html` / `ai-core-th.html` — เพิ่ม Canonical 12-topic portfolio และแก้ Coconut C01/NOMAD N01/N02
- `index.html` — เปลี่ยน Research cards ทั้ง 6 ผลิตภัณฑ์และเชื่อม Registry
- `RESEARCH_PORTFOLIO.md` — เพิ่ม 12 topics/GT boundaries
- `PRODUCT_STATUS.md` — แก้ Coconut scope, NOMAD form และ No-human-annotation policy
- `PUI89_AI_CORE_LEVEL_12_CONFORMANCE.md` — แก้ Rollout จาก 7 เป็น 6 active products และปรับ Evidence boundaries
- `data/product-details-v2/coconut.json` — เปลี่ยน Maturity claims เป็น Observable appearance groups
- `coconut.html` / `coconut-th.html` — แก้ C01 และลบ Pseudo-label/Human-annotation instructions
- `nomad.html` / `nomad-th.html` — เพิ่ม N01/N02; แยก Wheel/chassis engineering จาก Paper scope
- `sentinel.html` / `sentinel-th.html`, `home.html` / `home-th.html`, `ai-global-suv.html` / `ai-global-suv-th.html`, `ai-robot-motorcycle.html` / `ai-robot-motorcycle-th.html` — เพิ่ม Canonical scopes ที่เกี่ยวข้อง
- Coconut SVG assets และ product JSON ปรับภาษาเป็น Appearance-group/Deterministic-GT

เว็บไซต์ Branch ต้องผ่าน Review และ Pull Request ก่อนเปลี่ยน `main` หรือเผยแพร่ ไม่มี PR, Merge หรือ Deploy ในบันทึกดังกล่าว

## 8. Automatic Ground Truth Engine Pilot — 17 ธันวาคม 2026

- เพิ่ม `tools/ground_truth/engine.py` เป็น Standard-library metadata pipeline สำหรับ C01/H02/N01: Generator/Simulator state → deterministic topic adapter → SHA-256 GT manifest → invariant validation → quality metadata report
- เพิ่ม `schemas/ground_truth_record.schema.json` และ Unit tests ที่ `tools/ground_truth/tests/test_engine.py`
- แยก Synthetic/Real evidence; Real records ต้องมี Rights/Provenance/Privacy/China-control evidence และ Independent non-AI reference ซึ่งเป็นการบันทึกหลักฐาน ไม่ใช่ Independent legal verification
- คง UNKNOWN เมื่อ C01 visibility ไม่พอ, H02 sensor evidence ไม่พอ หรือ N01 ไม่มี contact events; ห้าม Human annotation, Pseudo-labels และ AI predictions เป็น GT
- Training gate CLOSED ทุก Record; Pilot ไม่ดาวน์โหลดข้อมูล ไม่สร้างฉากภาพ ไม่ฝึก ไม่คำนวณ Performance metrics ไม่อนุมัติ Rights และไม่รัน GitHub Actions
- C01/H02/N01 adapters: `IMPLEMENTED_METADATA_PILOT_NOT_RUNTIME_VERIFIED`; อีก 9 หัวข้อ: `NOT_IMPLEMENTED`
- Evidence: Commit files แล้วแต่รอ Read-back; Runtime tests NOT YET RUN; Dataset NOT YET CREATED; Training NOT AUTHORIZED
