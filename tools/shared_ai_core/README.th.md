# PUI89 Shared AI Core — คู่มือภาษาไทย

เอกสารนี้เป็นคู่มือภาษาไทยสำหรับโค้ด Shared AI Core ในโฟลเดอร์นี้ โดยคงชื่อไฟล์ ชื่อฟังก์ชัน ตัวแปร schema และรหัสหัวข้อวิจัยเป็นภาษาอังกฤษตามต้นฉบับ เพื่อให้ใช้งานร่วมกับ Python, API, logs และเอกสารวิจัยได้โดยไม่ต้องทำ codebase ซ้ำสองภาษา

เอกสารภาษาอังกฤษหลัก:
- [Synthetic Vertical Slice — Stages 01–03](SYNTHETIC_VERTICAL_SLICE_README.md)
- [Shared Runtime Implementation](SHARED_RUNTIME_IMPLEMENTATION.md)

## 1. โครงสร้างและหน้าที่ของไฟล์

| ไฟล์ | หน้าที่ |
|---|---|
| `shared_runtime.py` | ฟังก์ชันพื้นฐานที่ใช้ร่วมกันสำหรับ 6 ผลิตภัณฑ์และ 12 หัวข้อวิจัย |
| `test_shared_runtime.py` | ชุด unit tests สำหรับ shared runtime |
| `synthetic_vertical_slice.py` | สร้างและตรวจสอบชุดข้อมูลสังเคราะห์แบบ deterministic |
| `test_synthetic_vertical_slice.py` | ชุด unit tests สำหรับ synthetic vertical slice |
| `portfolio_12x6.json` | ทะเบียน machine-readable ของผลิตภัณฑ์ หัวข้อ และ 72 workstreams |

## 2. Shared Runtime — ความสามารถและข้อจำกัด

| ฟังก์ชัน | ความหมายภาษาไทย | ข้อจำกัดสำคัญ |
|---|---|---|
| `portfolio_matrix()` | สร้างภาพรวมพอร์ตโฟลิโอ 6 × 12 และ 72 workstreams | เป็นทะเบียนสถานะ ไม่ใช่หลักฐานว่าทุก workstream ถูกพัฒนาแล้ว |
| `sha256_file(path)` | คำนวณ SHA-256 ของไฟล์ | ยืนยัน hash ของไฟล์เท่านั้น ไม่ได้ยืนยันสิทธิ์หรือความถูกต้องของเนื้อหา |
| `validate_labels(rows)` | ตรวจสอบแหล่งที่มาของ Ground Truth และนโยบาย label | ไม่ได้พิสูจน์ความจริงทางกายภาพด้วยตัวเอง |
| `training_preflight(...)` | ตรวจ gate และสร้างแผนก่อนฝึกโมเดล | สร้างแผนเท่านั้น ไม่เรียก training process |
| `lora_plan(...)` | ตรวจเงื่อนไขและสร้างแผน LoRA/PEFT | ไม่ได้ฝึก adapter หรือสร้าง checkpoint |
| `align_streams(...)` | จับคู่ข้อมูลหลาย sensor ด้วย timestamp ที่ใกล้ที่สุด | ไม่มี calibration, transform หรือ interpolation |
| `temporal_windows(...)` | แบ่งข้อมูลเป็นหน้าต่างตามลำดับเวลาและ sequence | ไม่ได้ฝึก temporal model |
| `robust_ood_score(...)` | คำนวณ robust standardized-distance เพื่อคัดกรอง OOD | score ไม่ใช่ probability และยังต้อง calibration threshold |
| `edge_package_manifest(...)` | ตรวจข้อมูลเบื้องต้นสำหรับแผน package บนอุปกรณ์ปลายทาง | ไม่ได้ export, deploy หรือ benchmark อุปกรณ์ |
| `safety_interlock(...)` | ประเมินเงื่อนไข fail-closed เพื่อหยุดหรืออนุญาตให้ส่งคำขอเคลื่อนที่ | เป็น pure software decision function ไม่ใช่ safety PLC หรือ hardware interlock |
| `evaluate_classification(...)` | คำนวณ classification metrics และนับ abstention | ไม่ใช่ independent validation หรือการอนุมัติใช้งานจริง |

## 3. Synthetic Vertical Slice

ตัวสร้างข้อมูลสร้างตัวอย่างแบบสังเคราะห์จากกฎและเรขาคณิตของฉาก โดยไม่ใช้ external assets, pretrained models, model predictions, human annotations หรือ pseudo-labels

ข้อมูลที่สร้างประกอบด้วย:
- RGB frames ในรูปแบบ PPM
- Depth maps ในรูปแบบ PGM
- Scene geometry และ simulator state ใน JSON
- LiDAR-like point samples ใน CSV
- IMU simulator signals ใน JSONL
- Geometry-derived Ground Truth ใน JSONL
- Manifest ที่เก็บ file path, SHA-256 และขนาดไฟล์

คำสั่งสร้างข้อมูลและตรวจสอบ:

```bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
```

ผล validator PASS หมายถึงผ่านการตรวจสอบภายในที่โค้ดกำหนด เช่น manifest hashes, file layout, timestamps และความสอดคล้องของ label กับ geometry เท่านั้น ไม่ใช่การรับรอง photorealism, sensor calibration, sim-to-real transfer, model performance, safety หรือสิทธิ์การฝึก

Manifest จะระบุ `training_authorized: false` เสมอ การสร้าง synthetic dataset ไม่ได้อนุมัติการฝึกโมเดลโดยอัตโนมัติ

## 4. วิธีรัน Unit Tests

รันจาก repository root (โฟลเดอร์หลักของ repository):

```bash
python -m unittest tools.shared_ai_core.test_shared_runtime -v
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

หรือรันทั้งสองชุดต่อเนื่อง:

```bash
python -m unittest tools.shared_ai_core.test_shared_runtime tools.shared_ai_core.test_synthetic_vertical_slice -v
```

**การแปลผล**
- `OK`: test cases ที่ถูกรันผ่านทั้งหมดใน execution นั้น
- `FAIL`: มี assertion หรือ test case ล้มเหลว ต้องตรวจ traceback
- `ERROR`: test เกิด exception ที่ไม่ได้คาดหมาย
- การมีไฟล์ test อยู่ใน repository ไม่ได้หมายความว่า test เคยถูกรันแล้ว
- ต้องเก็บ command, environment/Python version, output, exit code และ commit SHA เพื่อให้ตรวจสอบซ้ำได้
- ห้ามรายงาน TESTED หรือ PASS หากไม่มี execution log จริง

### ขอบเขตของ test cases ที่มีอยู่

**Shared runtime**
1. ตรวจจำนวน 12 topics, 6 products และ 72 workstreams
2. ยอมรับ deterministic label และปฏิเสธ model prediction/pseudo-label
3. ตรวจว่า training preflight ถูก block เมื่อ gate ไม่ครบ และไม่เริ่ม execution
4. ตรวจเงื่อนไขสิทธิ์ baseline compute และ hash สำหรับ LoRA plan
5. ตรวจ nearest-timestamp sensor alignment โดยไม่มี interpolation
6. ตรวจ temporal windows ว่าไม่ข้าม sequence
7. ตรวจว่า OOD score ไม่ถูกตีความเป็น probability หรือ final decision
8. ตรวจว่า edge package preflight ไม่อ้างว่า deploy แล้ว
9. ตรวจ safety interlock ให้หยุดเมื่อ sensor fault
10. ตรวจ evaluation ที่นับ abstention และ UNKNOWN ground truth

**Synthetic vertical slice**
1. สร้างและ validate multimodal sequence
2. ตรวจ reproducibility ของข้อมูลที่สร้างด้วย seed เดียวกัน (ยกเว้น creation timestamp ใน manifest)
3. ตรวจว่าการแก้ไข label หลังสร้างข้อมูลถูกตรวจพบจาก hash
4. ปฏิเสธ manifest ที่ระบุ pseudo-label หรือ ground-truth policy ไม่ถูกต้อง
5. ปฏิเสธการเขียนทับ output directory ที่ไม่ว่าง

จำนวนและเนื้อหาของ tests ข้างต้นอ้างอิงจาก source files ที่มีอยู่ ณ เวลาจัดทำเอกสาร ไม่ใช่ผลการรัน test ล่าสุด

## 5. นโยบาย Ground Truth และข้อมูล

- ห้าม human annotation และ pseudo-labels
- ห้ามใช้ AI/model predictions เป็น Ground Truth
- แหล่ง Ground Truth ที่ยอมรับได้ต้องมาจาก synthetic scene geometry, simulator state, physics, measured sensor values, geometry หรือ deterministic rules ที่ตรวจสอบย้อนกลับได้
- หากไม่มีหลักฐานรองรับ ให้ใช้ `UNKNOWN` ห้ามเดาค่า
- แยก Synthetic Ground Truth ออกจาก Physical/Real-world Ground Truth
- การตรวจ label ผ่าน ไม่ได้แทนการตรวจสิทธิ์ dataset, privacy, provenance หรือ safety
- ข้อมูลจริงต้องผ่านการตรวจสิทธิ์ commercial use และ AI training ในระดับไฟล์ พร้อม provenance, privacy และ SHA-256 ก่อนอนุมัติ
- ต้องคง zero-cost/local-first policy และไม่ใช้ paid API/cloud/GPU/services หรือ Kaggle

## 6. สถานะหลักฐานที่ต้องใช้

ใช้สถานะตามสิ่งที่เกิดขึ้นจริงเท่านั้น:

- **DOCUMENTED** — มีเอกสารอธิบาย
- **IMPLEMENTED** — มีโค้ดหรือ workflow อยู่จริง
- **TESTED** — มีผลการรันและ log ที่ตรวจสอบได้
- **VALIDATED** — ผ่านเกณฑ์ independent validation ที่กำหนดไว้

ห้ามอนุมานว่า TRAINED, TESTED หรือ VALIDATED จากการมี source code หรือ test files เพียงอย่างเดียว

## 7. Thai–English convention

- ภาษาไทยใช้สำหรับคำอธิบาย คู่มือ และการสื่อสารกับผู้ใช้
- ภาษาอังกฤษคงไว้สำหรับ code identifiers, API names, JSON keys, schema fields, CLI commands, logs และ canonical research titles
- ห้ามแปลหรือเปลี่ยน stable IDs เช่น `C01`, `S01`, `H02`, `N01`, `V01`, `M01`
- เมื่อแปลคำสำคัญ ให้ใช้ glossary กลางของ PUI89 และรักษาความหมายเชิงเทคนิค/ความปลอดภัย
- เอกสารภาษาไทยเป็น language layer ไม่ใช่สำเนา codebase หรือแหล่งกำหนด schema แยกต่างหาก

---

**สถานะเอกสาร:** DOCUMENTED  
**สถานะการรัน tests:** NOT VERIFIED BY THIS DOCUMENT  
**Training authorization:** NOT GRANTED  
