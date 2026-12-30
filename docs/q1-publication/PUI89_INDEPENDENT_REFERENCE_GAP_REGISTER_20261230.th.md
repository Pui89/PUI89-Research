# ทะเบียนความครอบคลุม Independent Analytical Reference ทั้ง 12 หัวข้อ — 30 ธันวาคม 2026

**สถานะ implementation:** ครบ 12/12 หัวข้อ และชุดทดสอบ CI ผ่านครบ  
**Independent physical reference:** ยังไม่มี 0/12  
**Physical validation:** ยังไม่ได้ดำเนินการ  
**Q1 readiness:** ยัง BLOCKED ทั้ง 12 หัวข้อ

## ขอบเขตการ Implement

| หัวข้อ | Computational reference ที่ Implement | การทดสอบหลัก |
|---|---|---|
| C01 | คำนวณคะแนนและจัดกลุ่มลักษณะภายนอก 4 กลุ่ม | ทดสอบขอบเขตกลุ่มและ UNKNOWN |
| C02 | Triangulation จากรังสี pinhole camera หลายมุม | ทดสอบการสร้างพิกัด 3 มิติและกรณี baseline เสื่อมสภาพ |
| S01 | ตรวจเงื่อนไข traversability และระยะขอบ support polygon | ทดสอบ COM ภายใน/ภายนอก support polygon |
| S02 | แยกองค์ประกอบ gait harmonic และวิเคราะห์ residual ตาม contact | ทดสอบสัญญาณ gait ปกติ |
| H01 | นับ occupancy จากตำแหน่ง anonymous agent ภายใน polygon | ทดสอบการนับโดยไม่ใช้ identity |
| H02 | ประเมิน hazard จาก threshold, sensor fault, freshness และจำนวน modality | ทดสอบหลักฐานเพียงพอและไม่เพียงพอ |
| N01 | แบ่ง contact event และคำนวณ impulse ด้วย trapezoidal integration | ทดสอบแรงคงที่กับ impulse เชิงวิเคราะห์ |
| N02 | จำลองการตอบสนอง thermal RC แบบ first-order | ทดสอบสมการ step response และ steady state |
| V01 | คำนวณ TTC จาก relative velocity และตรวจ water-depth threshold | ทดสอบ TTC เชิงวิเคราะห์ |
| V02 | จัดแนว timestamp แบบ asynchronous และ abstain เมื่อข้อมูลขัดแย้ง | ทดสอบการจัดแนวและ contradiction |
| M01 | คำนวณจุดตัด camera ray กับระนาบถนน/ผิวน้ำ | ทดสอบความลึกจากระนาบแนวนอนและ ray ขนาน |
| M02 | คำนวณ lean angle และ friction utilization ของรถสองล้อ | ทดสอบกรณีวิ่งตรงและ sensor fault |

## ไฟล์ที่เกี่ยวข้อง

- [โค้ด reference ทั้ง 12 หัวข้อ](../../src/pui89_core/independent_references.py)
- [Unit tests](../../tests/test_independent_reference_coverage.py)
- [Machine-readable register](../../config/independent_reference_gaps.v1.json)
- [Validator](../../tools/validate_independent_reference_gaps.py)
- [English report](PUI89_INDEPENDENT_REFERENCE_GAP_REGISTER_20261230.md)

โค้ด reference แยกจาก generator และไม่ import `topic_generators.py` หรือฟังก์ชันสร้าง target ของ generator

## ข้อจำกัดสำคัญ

ผล CI **439 passed + 34 subtests passed** ยืนยันความสอดคล้องของซอฟต์แวร์และกรณีทดสอบเชิงวิเคราะห์เท่านั้น ไม่ได้ยืนยันว่าแบบจำลองตรงกับโลกจริง มี sensor calibration, simulator fidelity, physical ground truth, safety validation หรือ sim-to-real performance

แบบจำลองมีสมมติฐานเฉพาะ เช่น pinhole camera ที่แกนกล้องขนาน, support polygon ที่กำหนดไว้, gait residual decomposition, threshold ของ sensor, single-node thermal RC, constant-velocity TTC, ระนาบถนน/ผิวน้ำ และ steady-state two-wheel dynamics

## ผล Full Fast Track

- GitHub Actions: [52712903414 — SUCCESS](https://github.com/Pui89/PUI89-Research/actions/runs/52712903414)
- 4/4 workflow jobs ผ่าน
- 72 workstreams: วางแผน 12 primary + 60 adaptation; ไม่ใช่ 72 การทดลองที่รันแล้ว
- 10 seeds, 12 topics × 1,200 records × 10 = **144,000 synthetic records**
- Semantic audits 120/120 ผ่าน ครอบคลุม 144,000 records
- Structural audits 120/120 ผ่าน ครอบคลุม 144,000 records
- Seed artifact/hash/group-split audits 10/10 ผ่าน
- Artifact: [165 files](https://github.com/Pui89/PUI89-Research/actions/runs/52712903414/artifacts/18225805246)

ยังไม่ได้ฝึก Deep Learning, ยังไม่ได้ fit classical baselines, ยังไม่มี physical/real-world validation และยังไม่มีการยืนยัน novelty หรือสิทธิข้อมูลครบถ้วน


## ผลตรวจ cross-check synthetic reference ทั้ง 12 หัวข้อ — รอบล่าสุด

รอบ GitHub Actions [52716530814](https://github.com/Pui89/PUI89-Research/actions/runs/52716530814) ผ่านทุก workflow jobs และรัน reference-candidate audit ครบ 144,000 synthetic records ด้วย 12 workers ไม่มี runtime errors

- ประเมินเทียบได้ 106,454 records (73.93%); agreement 102,341; disagreement 4,113
- Agreement rate ในกลุ่มที่ประเมินได้ 96.14% — เป็นเพียง software-consistency diagnostic บน synthetic data ไม่ใช่ model accuracy หรือ physical ground truth
- C02 agreement 80.36% และ S02 77.28% ยังมี disagreement ต้องทบทวน; V02 coverage เพียง 2.61% เพราะข้อมูลจำนวนมากต้อง abstain เป็น UNKNOWN
- UNKNOWN ไม่ถูกนับเป็น safe หรือ positive และไม่ถูกแปลงเป็น PASS

| หัวข้อ | ประเมินได้ | Agreement | Disagreement | Agreement rate |
|---|---:|---:|---:|---:|
| C01 | 10,853 | 10,853 | 0 | 100.00% |
| C02 | 10,532 | 8,463 | 2,069 | 80.36% |
| H01 | 12,000 | 12,000 | 0 | 100.00% |
| H02 | 5,019 | 5,019 | 0 | 100.00% |
| M01 | 8,547 | 8,417 | 130 | 98.48% |
| M02 | 8,924 | 8,924 | 0 | 100.00% |
| N01 | 12,000 | 12,000 | 0 | 100.00% |
| N02 | 10,507 | 10,507 | 0 | 100.00% |
| S01 | 11,510 | 11,510 | 0 | 100.00% |
| S02 | 7,915 | 6,117 | 1,798 | 77.28% |
| V01 | 8,334 | 8,226 | 108 | 98.70% |
| V02 | 313 | 305 | 8 | 97.44% |

Artifact: [167 files](https://github.com/Pui89/PUI89-Research/actions/runs/52716530814/artifacts/18226791904), SHA-256 `ffaa1e1766ab0144fca0cfa7dd9f51ff6cba8bcf850ec5e0621a6e2d10598566`.


## ผล remediation รอบที่ 2 — Full Coverage Fast Track วันที่ 30 ธันวาคม 2026

**GitHub Actions:** [Run 52769274275](https://github.com/Pui89/PUI89-Research/actions/runs/52769274275) ผ่านครบทั้ง 4 workflow jobs; **446 tests passed + 46 subtests passed** รวมการวางแผน 72 workstreams, การสร้าง synthetic portfolio 10 seeds และ independent-reference audit แบบ 12 workers

- 12 หัวข้อ × 10 seeds × 1,200 records = **144,000 synthetic records**
- ประเมินเทียบได้ 113,328 records (coverage 78.70%)
- Agreement 113,090; disagreement 238; ไม่มี runtime errors
- Agreement ในกลุ่มที่ประเมินได้ **99.79%**
- ตัวเลขนี้เป็น software-consistency diagnostic บนข้อมูลสังเคราะห์ ไม่ใช่ model accuracy, physical ground truth หรือผลใช้งานจริง

| หัวข้อ | ประเมินได้ / 12,000 | Agreement | Disagreement | Agreement rate |
|---|---:|---:|---:|---:|
| C01 | 10,853 | 10,853 | 0 | 100.00% |
| C02 | 10,532 | 10,532 | 0 | 100.00% |
| H01 | 12,000 | 12,000 | 0 | 100.00% |
| H02 | 5,019 | 5,019 | 0 | 100.00% |
| M01 | 8,547 | 8,417 | 130 | 98.48% |
| M02 | 8,924 | 8,924 | 0 | 100.00% |
| N01 | 12,000 | 12,000 | 0 | 100.00% |
| N02 | 10,507 | 10,507 | 0 | 100.00% |
| S01 | 11,510 | 11,510 | 0 | 100.00% |
| S02 | 7,915 | 7,915 | 0 | 100.00% |
| V01 | 8,334 | 8,226 | 108 | 98.70% |
| V02 | 7,187 | 7,187 | 0 | 100.00% |

### ผลแก้ไขแยกตามหัวข้อ

- **C02:** agreement ของ reprojection-validity เท่ากับ 100% ในกลุ่มที่ประเมินได้ ยกเลิกการใช้ binary threshold ระยะ 10 ซม. แบบตายตัว และแยกเก็บ 3D position error: median 0.0388 m, p90 0.1508 m, p95 0.2114 m, maximum 0.9525 m ทั้งหมดเป็นค่าจาก synthetic geometry ไม่ใช่ความแม่นยำที่วัดกับผลจริง
- **S02:** เพิ่มการ fit gait harmonics, contact-triggered terrain response, actuator-imbalance frequency และ ramped friction-related gait component; agreement 7,915/7,915 records ที่ประเมินได้ ส่วน sensor-degraded 4,085 records ยังคงเป็น UNKNOWN
- **V02:** เพิ่ม evaluable coverage จาก 313/12,000 (2.61%) เป็น 7,187/12,000 (59.89%) หรือประมาณ 22.96 เท่า โดยมี abstention scenarios สำหรับข้อมูลไม่พอ ข้อมูลเก่า คุณภาพต่ำ และสัญญาณขัดแย้ง สัดส่วนเหล่านี้เป็นสัดส่วนทดสอบ ไม่ใช่ความชุกในโลกจริง
- **ยังมี disagreement:** M01 จำนวน 130 และ V01 จำนวน 108 records ต้องทบทวนสมการและ measurement noise ต่อไป

**Artifact:** [pui89-q1-full-fast-track-52769274275.zip](https://github.com/Pui89/PUI89-Research/actions/runs/52769274275/artifacts/18249286498) — 167 files, 68,784,460 bytes, SHA-256 `741acba31dcdcbd24b46da42c584eba8c43f09587b0333e0a22a296bf5630b68`, เก็บถึง 29 มกราคม 2027

สถานะ portfolio ยังคงเป็น `TEN_SEED_SYNTHETIC_EVIDENCE_GENERATED_DOSSIER_STRUCTURE_PASS_NOT_Q1_READY` ยังไม่มี physical reference, calibration, physical/real-world validation, novelty clearance, data-rights clearance หรือ independent validation ครบถ้วน ยังไม่ได้ฝึก Deep Learning หรือ fit classical baselines และ Q1 readiness ทั้ง 12 หัวข้อยัง BLOCKED

## ผลปิด M01/V01 ด้วย uncertainty-aware audit — Run 52775311816

**GitHub Actions:** [Run 52775311816](https://github.com/Pui89/PUI89-Research/actions/runs/52775311816) ผ่านครบ **4/4 workflow jobs**  
**Commit:** `20895f30d70306772afd83d359e6087972e1fa3d`  
**Python tests:** **450 passed + 46 subtests passed** ใน 34.57 วินาที  
**Portfolio:** วางแผน/คัดกรอง 72 workstreams (12 primary + 60 adaptation); รัน synthetic 10 seeds ครบ 12 topics × 1,200 records × 10 = **144,000 records** และ independent-reference audit ด้วย 12 workers ไม่มี runtime errors

- ประเมินเทียบได้ **111,476 / 144,000 (77.41%)**
- Agreement: **111,476**
- Disagreement: **0**
- Agreement ในกลุ่มที่ประเมินได้: **100.00%**
- Evidence class: `SYNTHETIC_REFERENCE_CANDIDATE_CONSISTENCY_ONLY`

| หัวข้อ | ประเมินได้ / 12,000 | Agreement | Disagreement | Coverage |
|---|---:|---:|---:|---:|
| C01 | 10,853 | 10,853 | 0 | 90.44% |
| C02 | 10,532 | 10,532 | 0 | 87.77% |
| H01 | 12,000 | 12,000 | 0 | 100.00% |
| H02 | 5,019 | 5,019 | 0 | 41.83% |
| M01 | 7,422 | 7,422 | 0 | 61.85% |
| M02 | 8,924 | 8,924 | 0 | 74.37% |
| N01 | 12,000 | 12,000 | 0 | 100.00% |
| N02 | 10,507 | 10,507 | 0 | 87.56% |
| S01 | 11,510 | 11,510 | 0 | 95.92% |
| S02 | 7,915 | 7,915 | 0 | 65.96% |
| V01 | 7,607 | 7,607 | 0 | 63.39% |
| V02 | 7,187 | 7,187 | 0 | 59.89% |

### ผลแก้ M01/V01

- เปลี่ยนช่วงตัดสินจาก 2-sigma เป็น **3-sigma uncertainty interval** ตาม measurement-noise model ที่ generator ประกาศไว้ สำหรับ depth, current, visibility, distance, speed, water depth และ friction
- ถ้าช่วง uncertainty ทับซ้อน threshold ให้ตอบ UNKNOWN; จะยืนยัน hazard เมื่อมีช่องสัญญาณอย่างน้อยหนึ่งช่องเกินขอบเขตอย่างชัดเจน และจะยืนยัน clear เมื่อทุกช่องที่จำเป็นอยู่ฝั่ง clear อย่างชัดเจน
- M01: ประเมินได้ 7,422/12,000 (61.85%), disagreement 0
- V01: ประเมินได้ 7,607/12,000 (63.39%), disagreement 0
- ยอมลด coverage บางส่วนเพื่อหลีกเลี่ยงความมั่นใจเกินหลักฐาน ผลนี้เป็น synthetic consistency เท่านั้น ไม่ใช่ confidence calibration หรือผลความปลอดภัยในโลกจริง

**Artifact:** [pui89-q1-full-fast-track-52775311816.zip](https://github.com/Pui89/PUI89-Research/actions/runs/52775311816/artifacts/18251695569) — 167 files, 68,784,391 bytes, SHA-256 `375763bf1fcd6de1e402322fe10288c5781d0a0c24cb49e81160a97a429105eb`, หมดอายุ 29 มกราคม 2027

**ขอบเขตหลักฐาน:** ยังไม่มี independent physical reference ครบทั้ง 12 หัวข้อ; physical/real-world validation ยัง NOT PERFORMED; ยังไม่ได้ฝึก Deep Learning หรือ fit classical baseline; novelty, rights, locked-test statistics, independent physical GT และ Q1 readiness ยังคง BLOCKED ผล disagreement ศูนย์บนข้อมูลสังเคราะห์ไม่ใช่หลักฐาน physical accuracy, simulator fidelity, product safety หรือการรับตีพิมพ์
