> **N02 SCOPE SUPERSESSION — 19 December 2026:** This document preserves earlier 12-topic planning content. Any previous N02 mapping, title, method, baseline or product assignment in this file is historical and is superseded. The proposed current AI NOMAD N02 is **Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage**, defined in [the N02 research charter](PUI89_NOMAD_N02_THERMAL_MODEL_RESIDUAL_RESEARCH_CHARTER_20261219.md) and [the proposed 12-topic registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md). N02 remains G1 NOVELTY HOLD / NOT ESTABLISHED; no Novelty PASS is claimed.
>
> **Authority:** use the 19 December 2026 proposed registry and N02 charter for the replacement scope. This notice does not convert historical methods or results into evidence for the new N02.

# ชุดเตรียมบทความ Q1 แบบเร่งรัด PUI89 ครบ 12 หัวข้อ

วันที่ 18 ธันวาคม 2026  
เวอร์ชัน 1.0.0  
สถานะ: กำหนด Dossier แล้ว แต่ยังไม่พร้อมส่งบทความ

## เป้าหมาย

ทำงานทั้ง 12 Topics พร้อมกัน แต่แยกหลักฐานและเกณฑ์ส่งบทความเป็นรายหัวข้อ ไม่ต้องรอให้ครบทุกหัวข้อก่อนส่งบทความแรก

| Topic | ประเด็นวิจัยที่ต้องพิสูจน์ | ตัวชี้วัดหลัก |
|---|---|---|
| C01 | ความทนทานต่อแสง มุมมอง และความแปรผัน พร้อม abstention | Macro-F1 และ selective risk |
| C02 | รวมความไม่แน่นอนจาก detection, depth และ calibration เพื่อระบุตำแหน่ง 3D | 3D localization error |
| S01 | ประเมิน traversability ตามหุ่นยนต์และ gait พร้อมลด false-safe | False-safe rate |
| S02 | ทำนายการเสียสมดุลและประเมิน recovery แยกกัน | Event recall และ false-alarm budget |
| H01 | perception ที่ไม่ระบุตัวบุคคลและสมดุล privacy-utility | Task utility ภายใต้ privacy ceiling |
| H02 | แยก safe-hold ออกจากการวางแผนเส้นทาง | False-safe-go rate |
| N01 | ประเมิน wheel slip ตามฟิสิกส์ภายใต้พื้นผิวและน้ำหนักที่เปลี่ยน | Slip MAE/RMSE |
| N02 | ทำนาย mobility failure ระดับเส้นทาง | Failure recall และ lead time |
| V01 | ทำนายอันตรายบนถนนจากข้อมูลหลายเซนเซอร์และเวลา | Hazard recall และ warning lead time |
| V02 | ตรวจความเพียงพอของหลักฐานก่อนแจ้งเตือน | Unsupported-alert rate |
| M01 | ประเมินความลึกน้ำเทียบกับระดับถนน ณ จุดเดียวกัน | Depth MAE/RMSE และ false-safe |
| M02 | Hybrid world model ที่ใช้ action + physics + temporal residual | Multi-horizon state RMSE |

## มาตรฐานสถิติร่วม

- ใช้ seed อิสระอย่างน้อย 5 รอบสำหรับการเปรียบเทียบโมเดล
- รายงาน 95% confidence intervals ด้วย cluster bootstrap ตาม scene/episode/object/route/session
- เปรียบเทียบแบบ paired เมื่อใช้สถานการณ์เดียวกัน และรายงาน effect size
- กำหนด primary endpoint ล่วงหน้า และใช้ Holm correction สำหรับผลรองที่ยืนยันสมมติฐาน
- กำหนดจำนวนตัวอย่างจาก pilot variance และ effect size ก่อนเปิด locked test
- รายงานจำนวนเหตุการณ์จริง ช่วงความเชื่อมั่น UNKNOWN และ abstention
- แยกผล Synthetic, Simulator และ Physical Measurement ออกจากกัน

## ป้องกันหัวข้อซ้ำซ้อน

- V01 ทำนาย trajectory ของอันตรายบนถนน ส่วน M01 วัดความลึกน้ำเทียบกับพื้นถนนสำหรับมุมมองผู้ขับขี่รถสองล้อ
- V01 ทำนายเหตุ ส่วน V02 ตรวจว่าหลักฐานเพียงพอที่จะออกคำเตือนหรือไม่
- S01 ประเมินพื้นผิวตามหุ่นยนต์และ gait ส่วน S02 ทำนายการเสียสมดุลของหุ่นยนต์
- N01 คำนวณ wheel slip ส่วน N02 ทำนายการติดขัดระดับเส้นทาง
- H01 ศึกษา occupancy/privacy ส่วน H02 ศึกษาการนำทางและ safe-hold

## นโยบาย Ground Truth

ไม่ใช้ Human Annotation, Manual Correction หรือ Pseudo-labels และห้ามใช้ AI prediction เป็น Ground Truth ใช้เฉพาะ sensor measurement ที่สอบเทียบแล้ว, geometry, deterministic rules, physics และ metadata ที่ตรวจสอบย้อนกลับได้ หากหลักฐานไม่พอให้ใช้ UNKNOWN

การตรวจสอบอิสระต้องไม่ใช้สูตรและโค้ดชุดเดียวกับที่สร้าง label เพราะจะไม่ถือเป็น independent validation

## เกณฑ์ก่อนส่งวารสาร

1. Literature review ที่ทำซ้ำได้ พร้อมเกณฑ์คัดเลือกงาน
2. ตารางเปรียบเทียบงานใกล้เคียงและ research gap
3. Hypotheses และ primary endpoint ที่กำหนดล่วงหน้า
4. ตรวจสิทธิ์ข้อมูล โมเดล โค้ด ความเป็นส่วนตัว และแหล่งกำเนิด
5. Ground Truth validator และ independent reference
6. Grouped split และ leakage audit
7. Classical/physics baselines
8. การทดลองหลาย seed และการวิเคราะห์สถิติ
9. Locked-test, ablation, counterfactual, OOD และ fault tests
10. Failure analysis, UNKNOWN และ limitations
11. Reproducibility package พร้อม hash, config และ log
12. ตรวจ scope และ quartile ของวารสารในปีและสาขาที่จะส่ง

การผ่านตัวตรวจเอกสารหมายถึง Dossier ครบถ้วนเท่านั้น ไม่ได้หมายถึงผลวิจัยผ่านหรือได้รับการตอบรับจากวารสาร

คำสั่งตรวจ:
    python tools/validate_q1_submission_dossiers.py
    python -m unittest tests.test_validate_q1_submission_dossiers -v
