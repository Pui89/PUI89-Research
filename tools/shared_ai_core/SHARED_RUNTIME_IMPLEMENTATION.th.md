# Shared AI Core Runtime — ชุดการพัฒนาโครงสร้างพื้นฐานร่วม

ชุดการพัฒนานี้เพิ่ม Building blocks ที่นำกลับมาใช้ซ้ำได้ โดยใช้เฉพาะ Python Standard Library สำหรับพอร์ตโฟลิโอ 6 ผลิตภัณฑ์ 12 หัวข้อ ออกแบบเพื่อขยายผลอย่างรวดเร็วด้วย Implementation กลางหนึ่งชุด พร้อม Configuration และ Evidence เฉพาะหัวข้อ แทนการทำ Codebase ซ้ำ 72 ชุด

## ขอบเขตพอร์ตโฟลิโอ

- อัตลักษณ์ผลิตภัณฑ์ 6 รายการ
- หัวข้อวิจัยมาตรฐาน 12 หัวข้อ
- Workstreams ผลิตภัณฑ์-หัวข้อ 72 รายการใน Portfolio register
- ทะเบียนที่เครื่องอ่านได้: `portfolio_12x6.json`
- Runtime: `shared_runtime.py`

## โมดูลที่ส่งมอบ

| ความสามารถ | Implementation | สิ่งที่ไม่ได้กล่าวอ้าง |
|---|---|---|
| ตัวตรวจสอบ Label | `validate_labels` | ไม่ได้พิสูจน์ความจริงทางกายภาพหรือที่มาทางกฎหมาย |
| Training runner gate | `training_preflight` | สร้างเฉพาะแผนที่มี Gate ควบคุม ไม่เริ่มการฝึก |
| LoRA / PEFT | `lora_plan` | เป็นแผน Configuration เท่านั้น ยังไม่มีการฝึก Adapter |
| Sensor fusion | `align_streams` | จับคู่เฉพาะ Timestamp ที่ใกล้ที่สุด ไม่ทำ Calibration/Transform/Interpolation |
| Temporal AI | `temporal_windows` | แบ่งหน้าต่างลำดับข้อมูลเท่านั้น ยังไม่ได้ฝึก Temporal model |
| OOD screening | `robust_ood_score` | คัดกรองด้วย Robust-z เท่านั้น ไม่มี Threshold/Probability ที่ผ่าน Calibration |
| Edge deployment | `edge_package_manifest` | ตรวจสอบความพร้อม Package เบื้องต้น ไม่มีการ Export, Deploy ลงอุปกรณ์ หรือ Benchmark |
| Safety controller | `safety_interlock` | เป็นฟังก์ชันตัดสินใจล้วน ไม่มี Actuator/PLC/Watchdog hardware |
| Evaluation | `evaluate_classification` | คำนวณ Metrics เท่านั้น ไม่มี Independent validation หรือเกณฑ์ Acceptance |

## การรันทดสอบ

เรียกจาก Repository root:

```bash
python -m unittest tools.shared_ai_core.test_shared_runtime -v
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

ไฟล์ทดสอบถูก Commit เป็น Source แล้ว แต่ **ยังไม่ได้รันในการเปลี่ยนแปลง GitHub ครั้งนี้** ห้ามอนุมานว่า PASS เพียงเพราะมีไฟล์ทดสอบอยู่

## ตัวอย่างการใช้งาน

```python
from tools.shared_ai_core.shared_runtime import (
    portfolio_matrix, validate_labels, training_preflight,
    lora_plan, align_streams, temporal_windows, robust_ood_score,
    edge_package_manifest, safety_interlock, evaluate_classification,
)

print(portfolio_matrix()["workstream_count"])  # 72

# อนุญาตเฉพาะ Label ที่ได้จากกฎกำหนดแน่นอน/การวัด/S
# imulator เท่านั้น
label_check = validate_labels(label_rows)

# ต้องมีการอนุมัติอย่างชัดเจน ฟังก์ชันนี้คืนแผน ไม่ได้ฝึกโมเดล
plan = training_preflight(
    dataset_manifest=manifest_path, model_card=model_card_path,
    topic_id="S01", rights_approved=False, privacy_approved=False,
    origin_control_approved=False, split_approved=False,
)

# การตัดสินใจด้านความปลอดภัยเป็นแบบ Fail-closed และไม่สั่งงานฮาร์ดแวร์
decision = safety_interlock(
    sensors_healthy=sensors_ok, watchdog_healthy=watchdog_ok,
    emergency_stop=estop, within_operating_limits=limits_ok,
    command_valid=command_ok,
)
```

## สถานะขั้นตอนหลังชุดการพัฒนานี้

- **ขั้นตอน 01–03:** มีต้นแบบ Synthetic vertical slice อยู่ก่อนแล้ว; การตรวจสอบในเครื่องที่เคยบันทึกไว้ใช้ได้เฉพาะ Implementation รุ่นก่อนหน้านั้น
- **ขั้นตอน 04:** Implement Training admission/preflight gate แล้ว; ยังไม่ได้ฝึกโมเดล
- **ขั้นตอน 05:** Implement แผน LoRA/PEFT และ Policy blockers แล้ว; ยังไม่มี Adapter ที่ผ่านการฝึก
- **ขั้นตอน 06:** Implement การจัดแนวด้วย Timestamp ที่ใกล้ที่สุดแล้ว; ยังไม่ได้ยืนยัน Sensor calibration และ Physical synchronization
- **ขั้นตอน 07:** Implement การแบ่ง Temporal window ที่รักษาลำดับข้อมูลแล้ว; ยังไม่ได้ฝึก Temporal network
- **ขั้นตอน 08:** Implement OOD screening ด้วย Robust standardized-distance แล้ว; Calibration, threshold selection และ OOD benchmark ยังไม่ได้ตรวจสอบ
- **ขั้นตอน 09:** Implement การตรวจสอบเบื้องต้นของ Edge artifact/package manifest แล้ว; ยังไม่ได้รัน Export, Runtime บนอุปกรณ์เป้าหมาย หรือ Benchmark ด้าน Latency, Memory, Power และ Thermal
- **ขั้นตอน 10:** Implement ฟังก์ชันตัดสินใจด้านความปลอดภัยแบบ Fail-closed ในเครื่องแล้ว; ไม่มี Hardware, Safety PLC, Actuator, Watchdog หรือการตรวจสอบ Hazard analysis
- **ขั้นตอน 11:** Implement Metrics การจำแนกพร้อมการนับ Abstention แล้ว; ยังไม่ได้ตรวจสอบ Independent evaluation, Statistical confidence intervals และ Acceptance thresholds

## Gate ที่ไม่สามารถผ่อนปรนได้

1. ห้ามทำ Annotation โดยมนุษย์และห้ามใช้ Pseudo-labels ผลทำนายจาก AI ไม่ใช่ Ground Truth
2. เป้าหมายที่ไม่มีหลักฐานรองรับต้องคงเป็น `UNKNOWN`
3. ต้องผ่านการคัดกรองสิทธิ์เชิงพาณิชย์และสิทธิ์ AI training ระดับไฟล์ ความเป็นส่วนตัว Provenance และประเทศต้นทาง/ผู้ควบคุม ก่อนรับข้อมูลจริงหรือโมเดลเข้าสู่ระบบ
4. LoRA เป็นทางเลือก และถูกระงับหากไม่มีสิทธิ์ Adaptation, Baseline, Model hash และการยืนยัน Compute
5. ใช้ Sensor fusion เฉพาะหัวข้อที่จำเป็น; การจัดแนว Timestamp ไม่ใช่ Calibration
6. OOD scores ไม่ใช่ Probability และใช้อนุมัติการกระทำโดยลำพังไม่ได้
7. ผลลัพธ์ AI ไม่มีสิทธิ์ Override กลไกความปลอดภัยเฉพาะที่ซึ่งแยกเป็นอิสระ
8. ห้ามใช้ Paid API/Cloud/GPU/Services, Kaggle, การซื้อทรัพยากร หรือ Automation ที่ไม่ได้รับอนุมัติ
9. ห้ามยกระดับ DOCUMENTED/IMPLEMENTED เป็น TRAINED/TESTED/VALIDATED หากไม่มี Logs, Artifacts, ฮาร์ดแวร์เป้าหมาย และหลักฐาน Acceptance จริง

ชุดการพัฒนานี้เพิ่มความครอบคลุมด้าน Implementation แต่ไม่ได้ทำให้ Workstreams ทั้ง 72 รายการผ่าน Training, Testing, Validation, ความปลอดภัยทางกายภาพ หรือพร้อมตีพิมพ์
