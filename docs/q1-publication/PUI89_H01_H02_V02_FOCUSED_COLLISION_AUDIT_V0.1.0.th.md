> **ประกาศแทนที่ขอบเขต H01 (19 ธันวาคม 2026):** ส่วน H01 ในเอกสารตรวจความใกล้เคียงฉบับนี้อ้างถึงหัวข้อเดิมด้านการประเมินการมีอยู่โดยไม่ระบุตัวตน ซึ่งไม่ใช่ขอบเขตวิจัยปัจจุบันแล้ว ห้ามใช้ส่วน H01 เดิมเป็นขอบเขตหรือหลักฐาน Novelty ของหัวข้อปัจจุบัน ให้ใช้ `Adaptive Household Activity and Appliance-State Estimation` ตามทะเบียน Canonical 11 หัวข้อและบันทึกเปลี่ยนขอบเขต H01 ฉบับใหม่แทน การตรวจ Novelty สำหรับขอบเขตใหม่ยัง HOLD / NOT YET SCREENED.

# การตรวจงานใกล้เคียงเชิงลึก: H01 / H02 / V02

วันที่ 18 ธันวาคม 2026 | Version 0.1.0

**สถานะ:** ตรวจสอบแหล่งวิชาการและหน้าสำนักพิมพ์เพิ่มเติมแล้ว แต่ยังไม่ใช่ Systematic Review และยังไม่ยืนยัน Novelty

## H01 — Privacy-Preserving, Identity-Free Perception

### งานที่ต้องนำมาเทียบเพิ่ม

1. Wang, Campbell & Heydarian (2023), *Building performance simulations can inform IoT privacy leaks in buildings*, Scientific Reports 13, 7602. [DOI](https://doi.org/10.1038/s41598-023-34450-y). งานนี้ชี้ว่าเซนเซอร์สภาพแวดล้อมในอาคารอาจเปิดเผยการมีอยู่และข้อมูลอ่อนไหว รวมถึงรูปแบบที่อาจอนุมานตัวตนได้
2. Zou et al. (2023), *IoTBeholder: A Privacy Snooping Attack on User Habitual Behaviors from Smart Home Wi-Fi Traffic*, PACM IMWUT 7(1), Article 43. [DOI](https://doi.org/10.1145/3580890). ใช้ testbed อุปกรณ์ IoT 23 ชิ้น และแสดงความเสี่ยงการอนุมานกิจกรรมและพฤติกรรมประจำบ้านจาก Wi-Fi traffic
3. *An investigation of the private-attribute leakage in WiFi sensing* (2024), High-Confidence Computing 4(4), 100209. [DOI](https://doi.org/10.1016/j.hcc.2024.100209). รายงานความเสี่ยงอนุมานคุณลักษณะส่วนบุคคลจากข้อมูล Wi-Fi sensing
4. *PRASH: A Framework for Privacy Risk Analysis of Smart Homes* (2021), Sensors 21(19), 6399. [Publisher](https://www.mdpi.com/1424-8220/21/19/6399). มีการกำหนด Threat Model, Attack Paths และความเสี่ยงการทำ profiling ผู้อยู่อาศัย
5. Jeong & Park (2025), Privacy-preserving ToF occupancy counting. [DOI](https://doi.org/10.4218/etrij.2025-0022).

### ผลต่อการออกแบบงานวิจัย

การไม่ใช้ Face Recognition, ไม่เก็บวิดีโอ หรือใช้เซนเซอร์ที่ไม่สร้างภาพ ไม่ได้พิสูจน์ว่าไม่มีการรั่วไหล เพราะข้อมูลแวดล้อมและรูปแบบการใช้งานอาจถูกนำไปอนุมานพฤติกรรมได้

**สิ่งที่ H01 ต้องกำหนด**
- Protected assets: ตัวตน การเชื่อมโยงกลับไปยังบุคคล การมี/ไม่มีคน ตารางการเข้าออก รูปแบบกิจกรรม และข้อมูลอ่อนไหว
- Threat model: ผู้สังเกตการณ์ในพื้นที่ ผู้เข้าถึงอุปกรณ์ ผู้สังเกตเครือข่าย ข้อมูล telemetry ที่เก็บไว้ และการเชื่อมโยงข้อมูลหลายช่วงเวลา
- วัด Privacy Leakage แยกจาก Utility เช่น AUC/F1 ของการโจมตีที่เกี่ยวข้อง อัตราการเชื่อมโยงซ้ำ และ Privacy–Utility Trade-off
- ใช้ข้อมูลสังเคราะห์หรือข้อมูลที่มีสิทธิ์ชัดเจน ไม่เก็บข้อมูลบ้านจริงโดยไม่มีฐานกฎหมายและมาตรการคุ้มครอง
- ประเมิน Data Minimization, Local Processing และ Retention เป็นคุณสมบัติระบบ ไม่ใช่สิ่งทดแทนการทดสอบการโจมตี

**Novelty ที่อาจพัฒนาได้ (ยังเป็นสมมติฐาน):** Protocol ประเมินการรั่วไหลของข้อมูลในระบบ Residential Sensing ที่ลดการระบุตัวตน โดยวัดทั้งประโยชน์ด้าน Occupancy และการอนุมาน/เชื่อมโยงตัวบุคคลภายใต้ Threat Model ที่ระบุชัด

**คำตัดสิน: HOLD** จนกว่าจะพิสูจน์ความแตกต่างจาก PRASH, IoTBeholder, งาน Sensor Leakage และระบบ ToF ได้

## H02 — Human-Aware Navigation and Safe-Hold

### งานที่ต้องนำมาเทียบเพิ่ม

1. *Bridging Requirements, Planning, and Evaluation: A Review of Social Robot Navigation* (2024). [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11086376/). ทบทวนความปลอดภัยทางกายภาพ ความรู้สึกปลอดภัย ความเป็นธรรมชาติ และ Social Norms รวมถึงวิธีวางแผนและ Benchmark; การเข้าถึง Full-text โดยตรงถูกจำกัดในรอบตรวจนี้
2. Akhtyamov et al. (2025), *Social robot navigation through constrained optimization: A comprehensive study of uncertainty-based objectives and constraints in the simulated and real world*, Robotics and Autonomous Systems 183, 104830. [DOI](https://doi.org/10.1016/j.robot.2024.104830). ตรวจหน้าสำนักพิมพ์และ Abstract พบว่าศึกษา uncertainty-aware objectives/constraints ใน MPC โดยทดสอบทั้ง Simulation และ Real-world
3. *Quantitative Metrics for Benchmarking Human-Aware Robot Navigation* (2023), IEEE Access. [DOI](https://doi.org/10.1109/ACCESS.2023.3299178). มี Benchmark สำหรับทั้ง Task Performance และ Social Metrics พร้อมคำนึงถึงความไม่สมบูรณ์ของ Human Tracking
4. *Safe Planning in Dynamic Environments Using Conformal Prediction* (2023), IEEE RA-L. [DOI](https://doi.org/10.1109/LRA.2023.3292071). ใช้ Conformal Prediction สร้าง Prediction Regions เพื่อสนับสนุน Safety ใน MPC ภายใต้สภาพแวดล้อมที่มีการเคลื่อนไหว

### ผลต่อการออกแบบงานวิจัย

Uncertainty-aware Social Navigation, Adaptive Constraints, Human-aware Metrics และ Conformal Safe Planning มีงานก่อนหน้าแล้ว คำว่า “หยุดเมื่อไม่มั่นใจ” กว้างเกินไปที่จะเป็น Novelty โดยลำพัง

**สิ่งที่ H02 ต้องกำหนด**
- Safe-hold ต้องมีเงื่อนไขเข้า/คงอยู่/ออกจากสถานะ และการยกระดับเมื่อหลักฐานยังไม่เพียงพอ
- แยก Perception, Human-motion, Localization Uncertainty, Sensor Dropout, Stale Evidence และ Modality Conflict
- ใช้ Ground Truth จาก Trajectory และ Geometry ที่กำหนดใน Simulator อย่างอิสระ
- Primary Metrics: False-safe-go, Collision/Near-collision, Unnecessary-hold, Time-to-safe-stop, Release Latency และ Task Completion
- เปรียบเทียบกับ Deterministic Collision Avoidance, Uncertainty-aware MPC/Adaptive Constraints และ Conformal Baseline
- ทำ Counterfactual Matched Scenarios เช่น เปลี่ยน Human Motion, Occlusion, Sensor Dropout และ Stale Track
- ไม่อ้าง Human Comfort หรือ Social Acceptability จาก Simulation เพียงอย่างเดียว

**Novelty ที่อาจพัฒนาได้ (ยังเป็นสมมติฐาน):** Evidence-state Transition Protocol ที่แบ่งสถานะ Proceed / Hold-for-Evidence / Degraded-Stop พร้อมกฎตรวจสอบความสด ความสอดคล้อง และความครอบคลุมของหลักฐาน

**คำตัดสิน: HOLD** ต้องพิสูจน์ว่ากติกาตัดสินใจนี้แตกต่างจาก MPC และ Conformal Safe Planning ที่มีอยู่จริง

## V02 — ECHO-Safe Evidence-Conditioned Warning

### งานที่ต้องนำมาเทียบเพิ่ม

1. *Safe Planning in Dynamic Environments Using Conformal Prediction* (2023), IEEE RA-L. [DOI](https://doi.org/10.1109/LRA.2023.3292071).
2. Seo, Nakamura & Bajcsy (2025), *Uncertainty-aware Latent Safety Filters for Avoiding Out-of-Distribution Failures*, CoRL, PMLR 305, 4442–4472. [PMLR](https://proceedings.mlr.press/v305/seo25a.html). ใช้ Epistemic Uncertainty, Conformal Calibration และ Reachability เพื่อรับมือ OOD Failures ทั้งใน Simulation และ Hardware Experiments
3. Araújo et al. (2024), *The Road to Safety: A Review of Uncertainty and Applications to Autonomous Driving Perception*. [DOI](https://doi.org/10.3390/e26080634).
4. *Uncertainty-Aware LiDAR-Camera Autonomy via Conformal Prediction and Principled Abstention* (IEEE COINS 2025). [IEEE](https://ieeexplore.ieee.org/abstract/document/11125785).
5. Mao et al. (2024), *How safe am I given what I see? Calibrated prediction of safety chances for image-controlled autonomy*. [PMLR](https://proceedings.mlr.press/v242/mao24c.html).

### ผลต่อการออกแบบงานวิจัย

Calibration, OOD Detection, Conformal Prediction, Abstention และ Uncertainty-aware Safety Filters มีงานเดิมแล้ว V02 ไม่ควรอ้างว่าสิ่งเหล่านี้เป็น Novelty ใหม่

**สิ่งที่ V02 ต้องกำหนด**
- นิยาม Warning Object และ Evidence Contract: cue ใดรองรับคำเตือนใด ในช่วงเวลาเท่าใด และต้องสด/ครอบคลุมเพียงใด
- แยก Model Uncertainty จาก Evidence Insufficiency เช่น Sensor Missing/Stale, Sensor Disagreement, พื้นที่สำคัญที่ไม่ถูกสังเกต และ Temporal Contradiction
- สร้าง Counterfactual Generator ที่เปลี่ยนความพร้อม/ความสอดคล้องของหลักฐาน แต่คง Hazard State เดิม
- กำหนดผลลัพธ์ Issue / Downgrade / Request More Evidence / Abstain และตรึง Threshold ก่อนทดสอบชุดสุดท้าย
- Metrics: Unsupported-warning Rate, Missed-hazard Rate, Warning Lead Time, Calibration/Coverage, Abstention Rate และ Worst-condition Performance
- เปรียบเทียบ Calibrated Classifier, Conformal Abstention, OOD Detector และ Safety-filter Baseline
- Ground Truth ต้องมาจาก Physics/Geometry/Independent Sensor ไม่ใช่โมเดลเดียวกับที่กำลังประเมิน

**Novelty ที่อาจพัฒนาได้ (ยังเป็นสมมติฐาน):** Claim-to-Evidence Verification Protocol สำหรับคำเตือนอันตรายบนถนน ทดสอบความสด ความสอดคล้องระหว่างเซนเซอร์ Spatial Coverage และ Temporal Consistency ด้วย Counterfactual Cases

**คำตัดสิน: HOLD** เพราะมีงาน OOD-aware Safety Filter และ Conformal Abstention ใกล้เคียงมากแล้ว

## ข้อสรุปและสถานะ

| Topic | สถานะ | เหตุผล |
|---|---|---|
| H01 | HOLD | เซนเซอร์ในบ้านอาจรั่วไหลรูปแบบชีวิตและคุณลักษณะส่วนบุคคล ต้องมี Threat Model และ Leakage Metrics |
| H02 | HOLD | มีงาน Uncertainty-aware Social MPC, Adaptive Constraints, Benchmark และ Conformal Safe Planning |
| V02 | HOLD | มีงาน Conformal Abstention และ OOD-aware Safety Filter แล้ว |

### ข้อจำกัดการตรวจรอบนี้

- ตรวจ Publisher Page/Abstract/ส่วนเนื้อหาที่เข้าถึงได้ของ Akhtyamov et al. 2025
- ตรวจข้อความที่ระบบค้นคืนได้ของบทความ Review ด้าน Social Navigation แต่เข้าถึง Full-text โดยตรงไม่ได้
- ตรวจ Abstract/Metadata ของงาน Smart-home Privacy และ Wi-Fi Sensing
- ตรวจหน้า PMLR ของ Seo et al. 2025 และ Publisher Record ของ IEEE Conformal Planning
- ยังไม่ได้อ่าน Full-text และ Supplementary Material ของงานทุกชิ้นอย่างครบถ้วน
- ยังไม่ได้ทดลอง เก็บข้อมูลบ้านจริง ใช้ผู้เข้าร่วม หรือทดสอบบนถนนจริง
- ไม่มีการฝึกโมเดล ตรวจสิทธิ์ Dataset หรือยืนยัน Quartile/ค่าธรรมเนียมวารสาร

### Gate ถัดไป

1. อ่าน Full-text และตรวจ References/Citing Papers ของงานใกล้เคียง 5–10 เรื่องต่อ Topic
2. ทำ Claim-by-Claim Matrix: งานเดิม / ข้ออ้าง PUI89 / ความต่างด้านวิธี / Ground Truth / Evaluation / Falsification Test
3. ตัด Novelty ที่ต่างเพียงชื่อผลิตภัณฑ์ การเปลี่ยนเซนเซอร์ การเพิ่ม Uncertainty หรือการใช้ Synthetic Data
4. ล็อก Primary Endpoint และ Independent Ground Truth
5. ทดลองเมื่อผ่าน Rights, Provenance, Compute และ Data Gates เท่านั้น

ไม่มีการอ้างว่าพิสูจน์ Novelty หรือผ่านการทดลองแล้ว
