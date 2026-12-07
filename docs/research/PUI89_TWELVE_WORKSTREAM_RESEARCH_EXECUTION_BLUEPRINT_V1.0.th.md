# PUI89 Research Execution Blueprint — แผนดำเนินงานวิจัย 12 หัวข้อ
**เวอร์ชัน:** 1.0 | **วันที่:** 2026-12-08 | **สถานะ:** ข้อเสนอการออกแบบวิจัย — ยังไม่ใช่ผลการทดลอง

## วัตถุประสงค์และกติกา
เปลี่ยนแนวทางวิจัยทั้ง 12 หัวข้อให้เป็นแผนศึกษาที่มีสมมติฐานตรวจสอบได้และมุ่งมาตรฐานงานวิจัยระดับ Q1 ต้องทบทวนวรรณกรรมปัจจุบันก่อนอ้างความใหม่ การตีพิมพ์ Q1 เป็นเป้าหมาย ไม่ใช่การรับประกัน ห้ามใช้ dataset, model, code, image, video หรือ tool ก่อนตรวจสิทธิ์ Commercial Use, provenance และ origin/control ผ่านเกณฑ์ PUI89 ห้ามใช้ Kaggle และทรัพยากรที่มีต้นกำเนิดหรือถูกควบคุมจากจีน

ทุกงานต้องบันทึกแหล่งข้อมูล/ใบอนุญาต จำนวนตัวอย่าง สภาพการเก็บข้อมูล วิธีแบ่ง train/validation/test การป้องกัน data leakage ความสอดคล้องของผู้ติดป้ายกำกับ baseline รุ่นที่ใช้ hardware/runtime, random seed, uncertainty calibration, confidence intervals, failure cases และ limitations ห้ามสร้างผลหรือเอกสารอ้างอิงขึ้นเอง

## แผนวิจัยรายหัวข้อ

### P01 — ประเมินความสุกมะพร้าว 4 ระยะ
- **คำถาม/สมมติฐาน:** การผสานหลักฐานภาพผล ทะลาย เรือนยอด และบริบทตามเวลา ช่วยแยกความสุก 4 ระยะในสภาพสวนที่หลากหลายได้ดีกว่าการดูภาพเดี่ยวหรือไม่ และระบบสามารถงดตัดสินเมื่อหลักฐานไม่พอได้หรือไม่
- **ป้ายกำกับ:** Young Green / Mature Green / Yellow / Brown ต้องกำหนดเกณฑ์เกษตรโดยผู้เชี่ยวชาญ ไม่ใช้สีอย่างเดียว และแยก maturity ออกจาก harvest readiness และคุณภาพเนื้อภายใน
- **ข้อมูลที่ต้องมี:** ภาพ/วิดีโอ RGB ในสวน ภาพทั้งผลและทะลาย ระยะ/ความสูง พันธุ์ ฤดูกาล แสง ป้ายกำกับผู้เชี่ยวชาญและความเห็นต่าง ภาพ DOA 2361 เป็นข้อมูลหลังเก็บเกี่ยวคนละโดเมน ไม่ใช่ข้อมูลสวนแทนกันได้
- **แนวทางวิธี:** การดึงหลักฐานจากภาพร่วมกับ visual classifier เปรียบเทียบ early/late fusion และ uncertainty/abstention head โดยเลือกโมเดลจริงหลังตรวจใบอนุญาตและวรรณกรรม
- **Baseline:** ความสอดคล้องผู้เชี่ยวชาญ, image-only classifier, conventional visual features/classifier และ baseline งานตีพิมพ์ที่สิทธิ์ผ่าน
- **Metrics:** Macro-F1, balanced accuracy, recall รายคลาส, confusion matrix, calibration error, Brier score, selective risk/coverage และผลแยกตามพันธุ์/แสง/ระยะ
- **Ablation:** ตัด context, grounding, uncertainty, temporal cues และปรับ granularity ของ label
- **งานถัดไป:** คู่มือ label และทะเบียนสิทธิ์/แหล่งภาพสวน เริ่มตรวจ DOA 2359/2361 ในฐานะเบาะแส ไม่ใช่ dataset ที่อนุมัติแล้ว

### P02 — ตรวจจับ/นับผลหลายผลและระบุตำแหน่งเก็บเกี่ยว 3D
- **คำถาม/สมมติฐาน:** การรวม instance detection กับ depth/geometry และ camera calibration ช่วยนับผลและประมาณตำแหน่งเป้าหมายที่แขนกลเอื้อมถึงได้ดีกว่า detector อย่างเดียวหรือไม่
- **ข้อมูล:** RGB/RGB-D หรือ stereo/LiDAR ในสวน, instance ID รายผล, ความสัมพันธ์กับทะลาย, camera pose/calibration, ระยะ/ความสูงอ้างอิง, occlusion และ safe-reach envelope
- **วิธี:** instance segmentation/detection, multi-view association และ geometric localisation พร้อม uncertainty propagation
- **Baseline:** image-only detector count, detector+depth centroid, geometric multi-view baseline และ baseline ที่สิทธิ์ผ่าน
- **Metrics:** AP แยกขนาด/occlusion, count MAE, identity switches, 3D position error, reachability precision/recall และ uncertainty coverage
- **Ablation:** single/multi-view, RGB/RGB-D, calibration และ bunch association
- **งานถัดไป:** data schema และ 3D ground-truth protocol; เริ่มจาก mock target ที่ไม่มีการเคลื่อนแขนกลเสี่ยงอันตราย

### P03 — การรับรู้อันตรายในอาคารโดยรักษาความเป็นส่วนตัว
- **คำถาม/สมมติฐาน:** ใช้ feature ที่ไม่ระบุตัวบุคคลตรวจจับอันตรายได้โดยลดการเก็บข้อมูลระบุตัวบุคคล โดยไม่ลด hazard recall เกินเกณฑ์หรือไม่
- **ขอบเขต:** เฉพาะพื้นที่ส่วนกลางคอนโด ไม่มี face recognition, identity tracking, resident scoring, enforcement หรือ remote camera activation
- **ข้อมูล:** ฉากโถง/ล็อบบี้/ประตูที่ได้รับความยินยอม ป้ายกำกับอันตราย privacy masks, sensor metadata และนโยบาย retention/access
- **วิธี:** hazard representation บนอุปกรณ์ พร้อม suppression ของข้อมูลใบหน้า/รูปลักษณ์ หรือใช้ ephemeral features; เปรียบเทียบ raw-frame กับ privacy-transformed pipeline
- **Baseline:** hazard detector บนภาพดิบ, detector หลัง privacy transform และ sensor non-visual ตามความเหมาะสม
- **Metrics:** hazard macro-F1/recall, false alarms, privacy leakage audit, re-identification attack success เมื่อชอบด้วยกฎหมาย, latency และ retention footprint
- **Ablation:** รูปแบบ masking, modality, resolution และ temporal window
- **งานถัดไป:** privacy impact assessment, hazard ontology และ protocol เก็บข้อมูลโดยได้รับความยินยอม

### P04 — Human-aware navigation และ safe-hold
- **คำถาม/สมมติฐาน:** navigation ที่คำนึงถึงความเสี่ยงและ uncertainty ของการเคลื่อนไหวมนุษย์ ลด near-miss proxy และการกระทำไม่ปลอดภัยเมื่อเทียบกับ static obstacle avoidance ได้หรือไม่
- **ข้อมูล:** trajectory ในอาคารแบบ staged และได้รับความยินยอม, human occupancy/motion แบบไม่ระบุตัว, robot pose/velocity, obstacle maps, intervention และ safe-stop labels
- **วิธี:** แยก human occupancy/motion estimation จาก planner; ใช้ risk envelope และ uncertainty threshold เพื่อ trigger safe-hold; ผู้ควบคุมมนุษย์ยังมีอำนาจ
- **Baseline:** static obstacle avoidance, deterministic social navigation และ uncertainty-aware planner
- **Metrics:** collision/near-miss proxy, minimum separation, intervention rate, task completion, time-to-safe-stop, false safe-holds และ calibration
- **Ablation:** ตัด uncertainty trigger, motion prediction และปรับ risk threshold/modality
- **งานถัดไป:** hazard analysis และ simulation-only scenario suite ก่อนทดลองกับคนจริง

### P05 — การรับรู้พื้นผิว/สิ่งกีดขวาง/การลื่นสำหรับหุ่นยนต์สี่ขา
- **คำถาม/สมมติฐาน:** การผสาน terrain cues ภายนอกกับ proprioception ทำนาย slip/traversability ได้ดีกว่า vision-only หรือไม่
- **ข้อมูล:** sensor logs ที่สิทธิ์ผ่าน RGB/depth/LiDAR, IMU/joint state, foot-contact/slip labels, ชนิดพื้นผิว/ความชัน/ความชื้น และ robot configuration
- **วิธี:** terrain segmentation + temporal slip-risk estimator + traversability map ที่มี uncertainty; ไม่ให้ learned policy ควบคุม actuator โดยตรง
- **Baseline:** vision-only terrain classifier, geometric slope/roughness heuristic, proprioception-only slip detector และ baseline ที่เข้ากันได้
- **Metrics:** terrain macro-F1, slip AUROC/AUPRC, warning lead time, false warning rate, traversability calibration และ safe-route agreement
- **Ablation:** sensor modality, temporal window, terrain context และ uncertainty module
- **งานถัดไป:** sensor/label schema และ rights audit; เริ่มจาก offline logs/simulation

### P06 — Dynamic stability และการประเมินการฟื้นตัว
- **คำถาม/สมมติฐาน:** temporal dynamics และ uncertainty คาดการณ์การเสียสมดุลได้เร็วพอสำหรับ safe-stop/recovery ดีกว่าการใช้ threshold อย่างเดียวหรือไม่
- **ข้อมูล:** IMU, joint state, foot contact, body pose, command และเหตุการณ์ perturbation/recovery ที่ซิงโครไนซ์และมีสิทธิ์ใช้
- **วิธี:** temporal state estimator, event prediction, calibrated time-to-instability และ recovery-state classifier; ประเมิน offline ก่อนทดสอบพลังงานต่ำที่ควบคุมได้
- **Baseline:** fixed thresholds, classical state estimator และ temporal classifier/regressor
- **Metrics:** event AUROC/AUPRC, lead time, false alarm rate, time-to-instability error, recovery-state F1 และ calibration
- **Ablation:** sensor subsets, temporal horizon, dynamics features และ uncertainty calibration
- **งานถัดไป:** event taxonomy และ offline evaluation; ห้ามทดสอบทำให้เสียสมดุลโดยไม่มี safety case อนุมัติ

### P07 — Free-space และ traversability สำหรับหุ่นยนต์สี่ล้อขนาดเล็ก
- **คำถาม/สมมติฐาน:** geometry ร่วมกับ footprint/clearance ของแพลตฟอร์มช่วยทำนายการผ่านธรณีประตู ทางลาด และพื้นที่รกได้ดีกว่าหรือไม่
- **ข้อมูล:** RGB-D/LiDAR, camera/robot pose, wheel odometry, footprint/clearance ที่วัดจริง, geometry พื้น/ธรณีประตู/ทางลาด และ pass/fail labels
- **วิธี:** free-space segmentation, local elevation/geometry map และ footprint-aware traversability score
- **Baseline:** 2D occupancy grid, geometric slope/step heuristic และ generic traversability classifier
- **Metrics:** free-space IoU, obstacle recall, passability precision/recall, clearance error, simulation route success และ calibration
- **Ablation:** footprint model, depth/LiDAR, local map size และ surface/context features
- **งานถัดไป:** NOMAD geometry/clearance specification และ simulation scenarios ที่มี label

### P08 — Wheel–terrain interaction และการคาดการณ์ mobility failure
- **คำถาม/สมมติฐาน:** การคาดการณ์ wheel-ground interaction แบบมี action conditioning ตรวจจับ slip/immobilisation ได้เร็วกว่า reactive thresholds หรือไม่
- **ข้อมูล:** wheel speed/torque/current, IMU, odometry, action commands, terrain/moisture/slope, slip/stuck labels และ log ความเร็วต่ำที่ปลอดภัย
- **วิธี:** hybrid model ผสาน simplified wheel/vehicle dynamics กับ learned residual พร้อม failure probability และ safe-stop advisory
- **Baseline:** wheel-speed discrepancy threshold, classical traction/slip estimator และ data-only temporal predictor
- **Metrics:** slip/stuck AUROC/AUPRC, prediction lead time, state prediction error, false alarm rate, calibration และ recovery success ใน simulation
- **Ablation:** physics prior, action conditioning, terrain input และ uncertainty head
- **งานถัดไป:** กู้คืนชื่อบทความต้นฉบับก่อนตรึงตัวแปรและ protocol ห้ามแต่งชื่อขึ้นเอง

### P09 — Temporal world model สำหรับคาดการณ์อันตรายบนถนน
- **คำถาม/สมมติฐาน:** temporal multimodal fusion ที่อิงหลักฐานคาดการณ์สถานะ/วิวัฒนาการอันตรายได้แม่นและเชื่อถือได้กว่า frame-wise perception หรือ fusion ที่ไม่อิงหลักฐานหรือไม่
- **ข้อมูล:** forward-facing road video และ sensor streams ที่สิทธิ์ผ่าน timestamps, weather/lighting, road geometry, hazard evolution, privacy controls และ event labels
- **วิธี:** temporal multimodal state model ที่อ้างอิงหลักฐาน มี uncertainty decomposition และ explicit unknown state
- **Baseline:** frame-wise detector, temporal video model, sensor-fusion model และ baseline ที่สิทธิ์ผ่าน
- **Metrics:** hazard detection/forecast AP, time-to-event error, Brier score, calibration, selective risk/coverage และผลแยกสภาพอากาศ/กลางคืน/น้ำท่วม
- **Ablation:** ตัด evidence grounding, temporal memory, modalities และ uncertainty decomposition
- **งานถัดไป:** road-hazard ontology และ shortlist ข้อมูลที่สิทธิ์ผ่าน; ห้ามทดสอบฟังก์ชันควบคุมบนถนนสาธารณะ

### P10 — ECHO-Safe: Evidence-Conditioned Self-Challenging Intelligence
- **คำถาม/สมมติฐาน:** การสร้าง challenge/counterexample อย่างเป็นระบบช่วยตรวจพบข้อสรุปอันตรายที่ไม่มีหลักฐานและเพิ่ม evidence consistency ได้ดีกว่า pipeline inference คงที่หรือไม่
- **ข้อมูล:** hazard cases ที่สิทธิ์ผ่าน พร้อม evidence spans/regions, expert judgement, uncertainty และ counterexamples; ห้ามใช้ข้อมูลสังเคราะห์เป็น validation เพียงอย่างเดียว
- **วิธี:** สร้าง challenge แบบจำกัดขอบเขต เช่น หลักฐานหาย sensor ขัดแย้ง occlusion temporal inconsistency และ distribution shift แล้วบังคับให้ตอบด้วยหลักฐานหรือ abstain
- **Baseline:** standard multimodal inference, confidence thresholding และ conventional consistency checks
- **Metrics:** unsupported-claim rate, challenge detection recall, evidence attribution precision, selective accuracy, calibration, compute overhead และ robustness
- **Ablation:** ชนิด challenge, evidence constraints, abstention และ independent verifier
- **งานถัดไป:** formal method, threat model และ annotation rubric; ต้องพิสูจน์ novelty จากวรรณกรรมก่อนอ้างว่าเป็น paradigm ใหม่

### P11 — การรับรู้น้ำท่วมและประเมินความลึกน้ำสำหรับ Scooter
- **คำถาม/สมมติฐาน:** multimodal road/water cues ประเมินช่วงความลึกน้ำแบบ conservative และตรวจ flood scenes นอก distribution ได้ดีกว่าการจำแนกภาพเดี่ยวหรือไม่
- **ข้อมูล:** motorcycle/road POV ที่สิทธิ์ผ่าน, ground truth ความลึกน้ำจากพื้นที่ควบคุมปลอดภัย, road geometry, rainfall/visibility, vehicle pose/speed และ hazard labels
- **วิธี:** waterline/scene geometry + temporal sensor fusion, prediction intervals และ OOD detector; output เป็นคำแนะนำเท่านั้น
- **Baseline:** visual flood classifier, geometric waterline estimate และ temporal multimodal estimator
- **Metrics:** depth MAE/RMSE, interval coverage/width, hazard recall, false-safe rate, OOD detection และ calibration แยกสภาพแสง/ฝน
- **Ablation:** camera geometry, temporal cues, auxiliary sensors, uncertainty และ OOD modules
- **งานถัดไป:** safe water-depth ground-truth protocol และ rights inventory ห้ามทดสอบให้ผู้ขับขี่เผชิญน้ำอันตราย

### P12 — Action-conditioned hybrid world model สำหรับรถสองล้อ
- **คำถาม/สมมติฐาน:** hybrid physical/data-driven model ที่รับ rider action และ vehicle state ทำนายพลวัตและความเสี่ยงระยะใกล้ได้ดีกว่า reactive หรือ learned-only model หรือไม่
- **ข้อมูล:** vehicle state, speed, acceleration, yaw, wheel speed, braking/drive state, road surface/weather และ action inputs ที่ซิงโครไนซ์และมีสิทธิ์ใช้ หลีกเลี่ยงข้อมูลระบุตัวผู้ขับขี่หากไม่จำเป็น
- **วิธี:** physics-constrained state transition + learned residual, multi-horizon prediction, uncertainty และ conservative advisory output; ไม่มี autonomous steering/braking/throttle
- **Baseline:** kinematic bicycle/two-wheeler model ตามความเหมาะสม, autoregressive temporal model และ reactive rule baseline
- **Metrics:** multi-horizon state RMSE/MAE, risk-event recall, calibration, prediction interval coverage, false warning rate และ robustness แยกพื้นผิว
- **Ablation:** physics prior, action conditioning, sensor fusion, horizon และ uncertainty head
- **งานถัดไป:** state/action schema และ safe simulation benchmark; ระบุขอบเขตการใช้กับ scooter geometry และ mild-hybrid configuration

## Checklist มาตรฐานคุณภาพการตีพิมพ์
1. ระบุ research gap หลังทบทวนวรรณกรรมอย่างเป็นระบบ แยก gap จริงจากเพียงการรวมเทคนิค
2. กำหนด primary/secondary hypotheses, metrics, statistical tests และ stopping criteria ก่อนประเมินขั้นสุดท้าย
3. แบ่งข้อมูลตามกลุ่ม/เวลา/สถานที่เมื่อเหมาะสม ป้องกัน leakage ระหว่างสวน บุคคล เส้นทาง รถ และฉาก
4. มี baseline แข็งแรง ablation, calibration, subgroup analysis, failure analysis และ confidence intervals
5. บันทึกเวอร์ชัน dataset/model/tool และหลักฐานใบอนุญาต ตรวจสอบ provenance และ consent ได้
6. เปิดเผย limitations, negative results และ reproducibility package เท่าที่สิทธิ์อนุญาต
7. ห้ามอ้าง Q1 acceptance, product readiness หรือ field validation จาก blueprint นี้

## งานถัดไปแบบคู่ขนาน
- P01/P02: ตรวจแหล่งข้อมูล/สิทธิ์ และกำหนด label/ground truth มะพร้าว
- P03/P04: privacy impact assessment และ staged indoor scenario
- P05/P06: sensor schema, terrain/stability labels และ offline evaluation
- P07/P08: NOMAD footprint/clearance specification และกู้คืนชื่อ P08 จากต้นฉบับ
- P09/P10: road-hazard ontology, temporal benchmark และ formalise ECHO-Safe
- P11/P12: safe water-depth ground truth และ two-wheeler state/action schema
