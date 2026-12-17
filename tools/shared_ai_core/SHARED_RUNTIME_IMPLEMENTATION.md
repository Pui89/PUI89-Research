# Shared AI Core Runtime — portfolio implementation tranche

This tranche adds reusable, standard-library-only building blocks for the six-product,
12-topic portfolio. It is designed for fast replication: one shared implementation,
topic-specific configuration and evidence, not 72 copied codebases.

## Portfolio scope

- 6 product identities
- 12 canonical research topics
- 72 product-topic workstreams in the portfolio register
- Machine-readable register: \`portfolio_12x6.json\`
- Runtime: \`shared_runtime.py\`

## Modules delivered

| Capability | Implementation | What it does not claim |
|---|---|---|
| Label validator | \`validate_labels\` | Does not prove physical truth or legal provenance |
| Training runner gate | \`training_preflight\` | Creates a gated plan only; never launches training |
| LoRA / PEFT | \`lora_plan\` | Configuration plan only; no adapter trained |
| Sensor fusion | \`align_streams\` | Nearest-timestamp matching only; no calibration/transform/interpolation |
| Temporal AI | \`temporal_windows\` | Sequence windowing only; no temporal model trained |
| OOD screening | \`robust_ood_score\` | Robust-z screening only; no calibrated threshold/probability |
| Edge deployment | \`edge_package_manifest\` | Package preflight only; no export, device deployment or benchmark |
| Safety controller | \`safety_interlock\` | Pure decision function; no actuator/PLC/watchdog hardware |
| Evaluation | \`evaluate_classification\` | Metrics computation only; no independent validation or acceptance criteria |

## Run tests

From repository root:

\`\`\`bash
python -m unittest tools.shared_ai_core.test_shared_runtime -v
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
\`\`\`

Tests are committed as source but have **NOT YET BEEN RUN in this GitHub change**.
Do not infer a PASS from the presence of test files.

## Usage examples

\`\`\`python
from tools.shared_ai_core.shared_runtime import (
    portfolio_matrix, validate_labels, training_preflight,
    lora_plan, align_streams, temporal_windows, robust_ood_score,
    edge_package_manifest, safety_interlock, evaluate_classification,
)

print(portfolio_matrix()["workstream_count"])  # 72

# Only deterministic/measured/simulator-derived labels are admissible.
label_check = validate_labels(label_rows)

# Explicit approvals are required. This returns a plan; it does not train.
plan = training_preflight(
    dataset_manifest=manifest_path, model_card=model_card_path,
    topic_id="S01", rights_approved=False, privacy_approved=False,
    origin_control_approved=False, split_approved=False,
)

# Safety decision is fail-closed; it does not actuate hardware.
decision = safety_interlock(
    sensors_healthy=sensors_ok, watchdog_healthy=watchdog_ok,
    emergency_stop=estop, within_operating_limits=limits_ok,
    command_valid=command_ok,
)
\`\`\`

## Stage status after this tranche

- Stages 01–03: existing synthetic vertical-slice prototype; local verification was
  previously recorded for that earlier implementation only.
- Stage 04: training admission/preflight gate implemented; model training NOT RUN.
- Stage 05: LoRA/PEFT plan and policy blockers implemented; no adapter trained.
- Stage 06: timestamp-nearest alignment implemented; sensor calibration and physical
  synchronization NOT VERIFIED.
- Stage 07: sequence-safe temporal windowing implemented; no temporal network trained.
- Stage 08: robust standardized-distance OOD screening implemented; calibration,
  threshold selection and OOD benchmark NOT VERIFIED.
- Stage 09: edge artifact/package manifest preflight implemented; export, target-device
  runtime, latency, memory, power and thermal benchmarks NOT RUN.
- Stage 10: local fail-closed safety decision function implemented; no hardware,
  safety PLC, actuator, watchdog or hazard-analysis validation.
- Stage 11: classification metrics with abstention accounting implemented;
  independent evaluation, statistical confidence intervals and acceptance thresholds
  NOT VERIFIED.

## Non-negotiable gates

1. No human annotation and no pseudo-labels. AI predictions are never ground truth.
2. Unsupported targets remain \`UNKNOWN\`.
3. File-level commercial-use and AI-training rights, privacy, provenance and origin/control
   screening must pass before real data or models are admitted.
4. LoRA is optional and blocked without adaptation rights, a baseline, model hash and
   confirmed compute.
5. Sensor fusion is only used where the topic requires it; timestamp alignment is not
   calibration.
6. OOD scores are not probabilities and cannot independently authorize actions.
7. AI outputs never override a separate local safety mechanism.
8. No paid API/cloud/GPU/services, Kaggle, purchases or unapproved automation.
9. Never promote DOCUMENTED/IMPLEMENTED to TRAINED/TESTED/VALIDATED without actual logs,
   artifacts, target hardware and explicit acceptance evidence.

This tranche increases implementation coverage; it does not make 72 workstreams
trained, tested, validated, physically safe or publication-ready.

---

## ภาษาไทย (Thai)

### Shared AI Core Runtime — ชุดการพัฒนาระบบร่วมสำหรับพอร์ตโฟลิโอ

ชุดการพัฒนานี้เพิ่มส่วนประกอบที่นำกลับมาใช้ซ้ำได้ โดยใช้ Python standard library สำหรับผลิตภัณฑ์ 6 รายการและหัวข้อวิจัย 12 หัวข้อ ออกแบบให้ใช้ implementation ร่วมหนึ่งชุด พร้อม configuration และหลักฐานเฉพาะหัวข้อ แทนการคัดลอก codebase จำนวน 72 ชุด

### ขอบเขตพอร์ตโฟลิโอ
- ผลิตภัณฑ์ 6 รายการ
- หัวข้อวิจัยมาตรฐาน 12 หัวข้อ
- workstreams ระดับผลิตภัณฑ์–หัวข้อวิจัย 72 รายการในทะเบียนพอร์ตโฟลิโอ
- ทะเบียนข้อมูลแบบ machine-readable: `portfolio_12x6.json`
- Runtime: `shared_runtime.py`

### ความสามารถที่มี

| ความสามารถ | สิ่งที่ทำ | สิ่งที่ยังไม่ได้ยืนยัน |
|---|---|---|
| Label validator | ตรวจสอบป้ายกำกับด้วย `validate_labels` | ไม่ได้พิสูจน์ความจริงทางกายภาพหรือที่มาทางกฎหมาย |
| Training runner gate | `training_preflight` สร้างแผนที่ผ่าน gate เท่านั้น ไม่เริ่มฝึก |
| LoRA / PEFT | `lora_plan` สร้างแผน configuration ยังไม่มีการฝึก adapter |
| Sensor fusion | `align_streams` จับคู่ timestamp ที่ใกล้ที่สุด ยังไม่มี calibration, transform หรือ interpolation |
| Temporal AI | `temporal_windows` แบ่งหน้าต่างลำดับข้อมูล ยังไม่มีการฝึก temporal model |
| OOD screening | `robust_ood_score` คัดกรองด้วย robust-z ยังไม่มี threshold/probability ที่ผ่าน calibration |
| Edge deployment | `edge_package_manifest` ตรวจสอบความพร้อมของ package ยังไม่มีการ export ติดตั้งบนอุปกรณ์ หรือ benchmark |
| Safety controller | `safety_interlock` เป็นฟังก์ชันตัดสินใจ ยังไม่ได้เชื่อม actuator, PLC หรือ watchdog hardware |
| Evaluation | `evaluate_classification` คำนวณ metrics ยังไม่มี independent validation หรือเกณฑ์การยอมรับ |

### วิธีรันทดสอบ

รันจากโฟลเดอร์รากของ repository:

```bash
python -m unittest tools.shared_ai_core.test_shared_runtime -v
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

ไฟล์ทดสอบถูกบันทึกไว้ใน repository แล้ว แต่ **ยังไม่ได้รันในการเปลี่ยนแปลง GitHub ชุดนี้** ห้ามสรุปว่า PASS เพียงเพราะมีไฟล์ทดสอบ

### ตัวอย่างการใช้งาน

```python
from tools.shared_ai_core.shared_runtime import (
    portfolio_matrix, validate_labels, training_preflight,
    lora_plan, align_streams, temporal_windows, robust_ood_score,
    edge_package_manifest, safety_interlock, evaluate_classification,
)

print(portfolio_matrix()["workstream_count"])  # 72

# รับเฉพาะป้ายกำกับจากข้อมูลวัด/ตัวจำลอง/กฎ deterministic ที่ตรวจสอบได้
label_check = validate_labels(label_rows)

# ต้องได้รับอนุมัติอย่างชัดเจน ฟังก์ชันนี้สร้างแผน ไม่ได้เริ่มฝึก
plan = training_preflight(
    dataset_manifest=manifest_path, model_card=model_card_path,
    topic_id="S01", rights_approved=False, privacy_approved=False,
    origin_control_approved=False, split_approved=False,
)

# การตัดสินใจด้านความปลอดภัยเป็นแบบ fail-closed และไม่สั่งงานฮาร์ดแวร์
decision = safety_interlock(
    sensors_healthy=sensors_ok, watchdog_healthy=watchdog_ok,
    emergency_stop=estop, within_operating_limits=limits_ok,
    command_valid=command_ok,
)
```

### สถานะของขั้นตอนหลังชุดการพัฒนานี้

- ขั้นตอน 01–03: มีต้นแบบ synthetic vertical slice อยู่แล้ว; หลักฐานการตรวจสอบในเครื่องที่เคยบันทึกไว้เป็นของ implementation รุ่นก่อนเท่านั้น
- ขั้นตอน 04: มี training admission/preflight gate แล้ว แต่ **ยังไม่ได้ฝึกโมเดล**
- ขั้นตอน 05: มีแผน LoRA/PEFT และ policy blockers แล้ว แต่ **ยังไม่ได้ฝึก adapter**
- ขั้นตอน 06: จับคู่ข้อมูลตาม timestamp ที่ใกล้ที่สุดแล้ว แต่ **ยังไม่ยืนยันการสอบเทียบเซนเซอร์และการซิงโครไนซ์ทางกายภาพ**
- ขั้นตอน 07: แบ่ง temporal windows โดยรักษาลำดับข้อมูลแล้ว แต่ **ยังไม่มีการฝึก temporal network**
- ขั้นตอน 08: มี OOD screening ด้วย robust standardized distance แต่ **ยังไม่ยืนยัน calibration, threshold และ OOD benchmark**
- ขั้นตอน 09: มี edge package manifest preflight แต่ **ยังไม่ได้ export, ทดสอบ runtime บนอุปกรณ์เป้าหมาย หรือ benchmark latency, memory, power และ thermal**
- ขั้นตอน 10: มีฟังก์ชันตัดสินใจด้านความปลอดภัยแบบ fail-closed แต่ **ยังไม่มีการตรวจสอบกับฮาร์ดแวร์ safety PLC actuator watchdog หรือ hazard analysis**
- ขั้นตอน 11: คำนวณ classification metrics พร้อมนับ abstention แล้ว แต่ **ยังไม่ยืนยัน independent evaluation, confidence intervals และ acceptance thresholds**

### Gate ที่ห้ามละเมิด

1. ห้ามใช้ human annotation และ pseudo-labels; ผลทำนายของ AI ไม่ใช่ Ground Truth
2. เป้าหมายที่ไม่มีหลักฐานรองรับต้องคงสถานะเป็น `UNKNOWN`
3. ต้องผ่านการตรวจสอบสิทธิ์ commercial use และ AI training ในระดับไฟล์ ความเป็นส่วนตัว ที่มาของข้อมูล และแหล่งกำเนิด/การควบคุม ก่อนรับข้อมูลจริงหรือโมเดล
4. LoRA เป็นทางเลือก และต้องหยุดไว้หากไม่มีสิทธิ์ adaptation, baseline, model hash และการยืนยัน compute
5. ใช้ sensor fusion เฉพาะหัวข้อที่จำเป็น; การจับคู่ timestamp ไม่เท่ากับการ calibration
6. OOD score ไม่ใช่ probability และใช้อนุมัติการกระทำโดยลำพังไม่ได้
7. ผลลัพธ์ AI ต้องไม่ override กลไกความปลอดภัยแยกต่างหากในระบบ
8. ห้ามใช้ paid API/cloud/GPU/services, Kaggle, การซื้อทรัพยากร หรือ automation ที่ยังไม่ได้รับอนุมัติ
9. ห้ามเลื่อนสถานะ DOCUMENTED/IMPLEMENTED เป็น TRAINED/TESTED/VALIDATED หากไม่มี logs, artifacts, target hardware และหลักฐาน acceptance ที่เกิดขึ้นจริง

ชุดการพัฒนานี้เพิ่มความครอบคลุมของ implementation แต่ **ไม่ได้หมายความว่า workstreams ทั้ง 72 รายการผ่านการฝึก ทดสอบ ตรวจสอบความถูกต้อง ปลอดภัยทางกายภาพ หรือพร้อมตีพิมพ์แล้ว**
