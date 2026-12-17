# PUI89 Synthetic Vertical Slice — Stages 01–03

A zero-dependency, offline-first reference implementation for the first three
Shared AI Core stages. Uses only the Python standard library.

## What it generates

- RGB frame sequence as PPM images (not an encoded MP4)
- Depth maps as PGM images
- Per-frame 3D scene geometry and simulator state (JSON)
- Deterministic geometry-sampled LiDAR-like points (CSV)
- Idealized IMU simulator signals (JSONL)
- Ground-truth labels projected directly from scene geometry (JSONL)
- Dataset manifest with per-file SHA-256 and byte sizes

No external assets, pretrained models, model predictions, human annotations or
pseudo-labels are used.

## Run

From the repository root:

\`\`\`bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
\`\`\`

The output directory must be empty or absent. The generator never overwrites
existing files.

## Scope and limitations

This is a small procedural software smoke-test fixture, not a photorealistic
simulator or calibrated sensor model. The LiDAR-like point samples are derived
from object geometry; IMU values are idealized; the frame sequence is not an
encoded video. A validation PASS checks internal manifest hashes, file layout,
monotonic timestamps and deterministic label-to-geometry consistency. It does
not establish legal rights for real-world datasets, physical sensor accuracy,
sim-to-real transfer, model performance, safety or training authorization.

The generated manifest always records \`training_authorized: false\`. A separate
rights/privacy/provenance review and dataset admission gate are required before
any real dataset or model training can be approved.

---

## ภาษาไทย (Thai)

### PUI89 Synthetic Vertical Slice — ขั้นตอน 01–03

ตัวอย่างอ้างอิงนี้เป็นการทำงานแบบออฟไลน์ ไม่ต้องติดตั้งไลบรารีภายนอก และใช้เฉพาะ Python standard library เพื่อสร้างข้อมูลสังเคราะห์สำหรับทดสอบกระบวนการ Shared AI Core เบื้องต้น

**สิ่งที่สร้าง**
- ลำดับภาพ RGB เป็นไฟล์ PPM (ไม่ใช่วิดีโอ MP4 ที่เข้ารหัสแล้ว)
- แผนที่ความลึกเป็นไฟล์ PGM
- รูปทรงเรขาคณิต 3 มิติของฉากและสถานะตัวจำลองในรูปแบบ JSON
- จุดคล้ายข้อมูล LiDAR ที่สุ่มจากเรขาคณิตของวัตถุในรูปแบบ CSV
- สัญญาณ IMU จำลองแบบอุดมคติในรูปแบบ JSONL
- ป้ายกำกับ Ground Truth ที่ฉายจากเรขาคณิตของฉากโดยตรงในรูปแบบ JSONL
- Dataset manifest ที่บันทึก SHA-256 และขนาดไฟล์แต่ละรายการ

ไม่มีการใช้ไฟล์ภายนอก โมเดลที่ฝึกไว้ล่วงหน้า ผลทำนายของโมเดล การกำกับข้อมูลโดยมนุษย์ หรือ pseudo-labels

**วิธีเรียกใช้งาน**

รันคำสั่งต่อไปนี้จากโฟลเดอร์รากของ repository:

```bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

โฟลเดอร์ปลายทางต้องยังไม่มีอยู่หรือเป็นโฟลเดอร์ว่าง ตัวสร้างข้อมูลจะไม่เขียนทับไฟล์เดิม

**ขอบเขตและข้อจำกัด**

นี่เป็นชุดทดสอบซอฟต์แวร์เชิงขั้นตอนขนาดเล็ก ไม่ใช่ตัวจำลองภาพเสมือนจริงหรือแบบจำลองเซนเซอร์ที่ผ่านการสอบเทียบ จุด LiDAR-like สร้างจากเรขาคณิตของวัตถุ ค่า IMU เป็นค่าอุดมคติ และลำดับเฟรมไม่ใช่วิดีโอที่เข้ารหัสแล้ว

ผล PASS จาก validator ตรวจสอบ hash ใน manifest โครงสร้างไฟล์ ลำดับเวลา และความสอดคล้องระหว่างป้ายกำกับกับเรขาคณิตแบบ deterministic เท่านั้น ไม่ได้ยืนยันสิทธิ์ทางกฎหมายของชุดข้อมูลจริง ความแม่นยำของเซนเซอร์จริง การถ่ายโอนจาก simulation สู่โลกจริง ประสิทธิภาพโมเดล ความปลอดภัย หรือการอนุญาตให้ฝึกโมเดล

ใน manifest จะกำหนด `training_authorized: false` เสมอ ต้องผ่านการตรวจสอบสิทธิ์ ความเป็นส่วนตัว ที่มาของข้อมูล และ gate การรับข้อมูลแยกต่างหากก่อนอนุมัติชุดข้อมูลจริงหรือการฝึกโมเดล
