# PUI89 Synthetic Vertical Slice — ขั้นตอนที่ 01–03

ต้นแบบอ้างอิงแบบไม่พึ่งพาไลบรารีภายนอก (Zero-dependency) ทำงานแบบ Offline-first สำหรับ Shared AI Core สามขั้นตอนแรก ใช้เฉพาะ Python Standard Library

## สิ่งที่ระบบสร้าง

- ลำดับเฟรม RGB เป็นภาพ PPM (ไม่ใช่ไฟล์ MP4 ที่เข้ารหัสแล้ว)
- แผนที่ความลึกเป็นภาพ PGM
- เรขาคณิตฉาก 3 มิติและสถานะ Simulator รายเฟรม (JSON)
- จุดคล้าย LiDAR ที่สุ่มจากเรขาคณิตอย่างกำหนดแน่นอน (CSV)
- สัญญาณ IMU จำลองแบบอุดมคติ (JSONL)
- ป้ายกำกับ Ground Truth ที่ฉายโดยตรงจากเรขาคณิตฉาก (JSONL)
- Dataset manifest พร้อม SHA-256 และขนาดไบต์ของแต่ละไฟล์

ไม่มีการใช้ Asset ภายนอก โมเดลที่ฝึกไว้ล่วงหน้า ผลทำนายจากโมเดล การทำ Annotation โดยมนุษย์ หรือ Pseudo-labels

## วิธีเรียกใช้งาน

เรียกจาก Repository root:

```bash
python -m tools.shared_ai_core.synthetic_vertical_slice generate --out ./artifacts/pui89_synth_demo --frames 5 --seed 89
python -m tools.shared_ai_core.synthetic_vertical_slice validate --dataset ./artifacts/pui89_synth_demo
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
```

ไดเรกทอรีผลลัพธ์ต้องไม่มีอยู่ก่อนหรือเป็นไดเรกทอรีว่าง Generator จะไม่เขียนทับไฟล์ที่มีอยู่

## ขอบเขตและข้อจำกัด

นี่เป็นชุดทดสอบซอฟต์แวร์ขนาดเล็กที่สร้างข้อมูลด้วยกระบวนการ (Procedural software smoke-test fixture) ไม่ใช่ Simulator แบบ Photorealistic หรือแบบจำลองเซนเซอร์ที่ผ่านการปรับเทียบ จุดคล้าย LiDAR มาจากการสุ่มบนเรขาคณิตวัตถุ ค่า IMU เป็นค่าอุดมคติ และลำดับเฟรมไม่ใช่วิดีโอที่เข้ารหัสแล้ว

ผล Validation PASS ตรวจสอบ Hash ภายใน Manifest โครงสร้างไฟล์ Timestamp ที่เพิ่มขึ้นตามลำดับ และความสอดคล้องระหว่าง Label แบบกำหนดแน่นอนกับ Geometry เท่านั้น ไม่ได้ยืนยันสิทธิ์ตามกฎหมายของ Dataset จากโลกจริง ความแม่นยำของเซนเซอร์ทางกายภาพ การถ่ายโอน Sim-to-real ประสิทธิภาพโมเดล ความปลอดภัย หรือการอนุญาตให้ฝึกโมเดล

Manifest ที่สร้างขึ้นจะบันทึก `training_authorized: false` เสมอ ต้องผ่านการทบทวนสิทธิ์/ความเป็นส่วนตัว/Provenance แยกต่างหาก และผ่าน Dataset admission gate ก่อนอนุมัติ Dataset จริงหรือการฝึกโมเดล
