# การประเมินวรรณกรรมฉบับเต็ม PUI89 — ชุดที่ 1 (C01, C02, S01, S02)

**เวอร์ชัน:** 0.1.0  
**วันที่ทบทวน:** 18 ธันวาคม 2026  
**สถานะ:** ประเมินบทความฉบับเต็มที่เปิดให้อ่านได้แบบเจาะจง ไม่ใช่ systematic review และยังไม่ยืนยันความใหม่  
**ขอบเขต:** Coconut Harvest AI (C01, C02) และ PUI89 Sentinel (S01, S02)

## 1. วิธีทบทวนและขอบเขตหลักฐาน

ชุดนี้อ่านเนื้อหาฉบับเต็มจากหน้าผู้จัดพิมพ์ของบทความ Open Access ที่เข้าถึงได้ โดยพิจารณาบทนำ งานที่เกี่ยวข้อง วิธีวิจัย การสร้างข้อมูล/ground truth การประเมินผล และข้อจำกัดเท่าที่หน้าเผยแพร่เปิดให้ตรวจสอบ นอกจากนี้บันทึกบทความที่เข้าถึงได้เพียงบทคัดย่อ ข้อมูลบรรณานุกรม หรือระเบียนสถาบันอย่างชัดเจน จะไม่เรียกบทความที่อ่านได้เพียง abstract ว่าอ่านฉบับเต็มแล้ว

การทบทวนเริ่มจากข้ออ้างของแต่ละหัวข้อ PUI89 เปรียบเทียบกับงานใกล้เคียงที่สุด แล้วปรับให้เป็นข้อเสนอที่ทดสอบและหักล้างได้ เอกสารนี้เป็น focused collision audit ไม่ใช่ PRISMA systematic review จึงไม่ได้อ้างว่าค้นฐานข้อมูลครบถ้วน คัดกรองโดยผู้ประเมินอิสระสองคน หรือทำ citation snowballing ครบทุกเส้นทาง

### ข้อกำหนด PUI89 ที่ใช้

- ห้าม human annotation, manual correction และ pseudo-labels
- Ground truth ที่อนุญาต ได้แก่ synthetic scene geometry, simulator state, physics, direct sensor measurements, calibrated geometry, deterministic versioned rules และ traceable metadata
- ห้ามใช้ผลทำนายของ AI เป็น ground truth หากหลักฐานไม่พอให้เป็น UNKNOWN / ABSTAIN
- แยกผล Synthetic, Simulation และ Physical ออกจากกัน
- ห้ามใช้โมเดล/weights/hardware/sensors/compute/cloud/platform ที่มีต้นกำเนิดหรือการควบคุมจากจีน บทความวิชาการใช้ศึกษาเป็นวรรณกรรมได้ แต่ไม่ได้อนุมัติ dataset, software, hardware หรือ model artifacts ของบทความนั้นให้ PUI89 นำมาใช้
- ใช้เฉพาะแหล่งและการดำเนินงานที่ไม่มีค่าใช้จ่าย ไม่ใช้บริการแบบเสียเงิน ไม่ขอสิทธิ์เป็นกรณีพิเศษ ไม่เรียก GitHub Actions ไม่ merge และไม่ deploy
- สิทธิ์ commercial use และ AI training, provenance, privacy และ SHA-256 ต้องตรวจในระดับไฟล์/asset ก่อนใช้งาน

## 2. ผลสรุป

| หัวข้อ | งานใกล้เคียงที่พบ | สถานะเบื้องต้น | สิ่งที่ต้องปรับเพื่อปกป้องข้อเสนอวิจัย |
|---|---|---|---|
| C01 — Automatic Coconut Appearance-Stage Classification | มีงานจำแนกระยะ maturity ของมะพร้าวแล้ว แต่ appearance group ไม่ใช่ biological maturity | **HOLD / จำกัดขอบเขต** | จำกัดเป็น 4 กลุ่มลักษณะภายนอกที่นิยามเชิงปฏิบัติการ ใช้ป้ายกำกับจาก synthetic geometry/appearance ที่ทำซ้ำได้ และทดสอบความทนทานต่อ renderer/domain ห้ามอ้าง maturity หรือ harvest readiness |
| C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization | มีงานตรวจจับช่อมะพร้าวที่ถูกใบบัง และงานระบุตำแหน่งผลไม้ 3 มิติแล้ว | **HOLD / จำกัดขอบเขต** | ต้องไปไกลกว่าการ detect โดยประเมิน uncertainty ของตำแหน่ง ความสอดคล้องของ sensor/geometry การ abstain เมื่อถูกบัง และความเสี่ยงชน/ระยะเอื้อมของเครื่องเก็บเกี่ยวแบบแขนกลจากพื้น |
| S01 — Terrain Perception and Uncertainty-Aware Traversability Assessment for a Quadruped Inspection Robot | มีงานสร้าง synthetic ground truth สำหรับ traversability, self-supervision, domain adaptation และ quadruped terrain intelligence แล้ว | **HOLD / มีงานชนใกล้มาก** | ห้ามอ้าง synthetic automatic labels หรือ traversability prediction เพียงอย่างเดียวเป็น novelty ต้องเน้น physical feasibility เฉพาะ quadruped, uncertainty calibration และการตัดสินใจแบบ conservative ภายใต้ sensor degradation และ terrain shift |
| S02 — Balance-Loss Prediction and Recovery-State Assessment for a Quadruped Inspection Robot | มีงาน balance control, fall prediction, fall control และ recovery ของ quadruped แล้ว | **HOLD / มีงานชนใกล้มาก** | หลีกเลี่ยงข้ออ้างทั่วไปเรื่องทำนายการล้ม/ฟื้นตัว กำหนด state ก่อนล้มที่วัดได้จาก sensor/physics และประเมิน lead time, false alarm, recovery outcome และ residual stability ภายใต้ disturbance ที่ควบคุมได้ |

ยังไม่มีหัวข้อใดได้รับการยืนยันว่ามีความใหม่ การตัดสินใจนี้เป็นการประเมินความเสี่ยงจากวรรณกรรม ไม่ใช่การทำนายผลการตีพิมพ์

## 3. C01 — Automatic Coconut Appearance-Stage Classification

### 3.1 งานเดิมที่ใกล้เคียงที่สุด

**Parvathi & Tamil Selvi (2021), “Detection of maturity stages of coconuts in complex background using Faster R-CNN model,” Biosystems Engineering 202, 119–132.** DOI: https://doi.org/10.1016/j.biosystemseng.2020.12.002

ระเบียน/ข้อมูลจากผู้จัดพิมพ์ระบุการตรวจจับมะพร้าว 2 ระยะ (tender และ mature bunches) ใช้ภาพจากสวนจริง การเพิ่มข้อมูล และ Faster R-CNN/ResNet-50 โดยระเบียนที่เข้าถึงได้รายงาน detection score 99% แต่ไม่สามารถอ่านเนื้อหาฉบับเต็มจากผู้จัดพิมพ์ได้ในการทบทวนนี้ รายละเอียดการแบ่งชุดข้อมูล วิธีสร้าง label นิยามคะแนน และช่วงความไม่แน่นอนจึงเป็น **ยังไม่ได้ตรวจฉบับเต็ม**

**Divyanth et al. (2022), “Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting,” Foods 11(23), 3903.** DOI: https://doi.org/10.3390/foods11233903

เข้าถึงและอ่านเนื้อหาฉบับเต็มจากผู้จัดพิมพ์ได้ งานกำหนด 2 class ตามสภาพการถูกบัง ได้แก่ non-occluded และ leaf-occluded ใช้ภาพจากสวนเชิงพาณิชย์และกรอบ bounding box ที่มนุษย์ทำ annotation จำนวนภาพที่รายงานคือ 900 ภาพที่ถ่ายและเพิ่มข้อมูลด้วย attention-guided Faster R-CNN รายงาน test mAP 0.886 และ weighted mIoU 0.827 พร้อมค่า AP ราย class งานนี้ยืนยันว่าการตรวจจับ/จำแนกช่อมะพร้าวและการจำแนกตาม occlusion มีอยู่แล้ว แม้วิธี manual bounding-box annotation จะไม่สอดคล้องกับนโยบาย PUI89 แต่ยังถือเป็น prior art ที่ต้องเปรียบเทียบ

**Shi et al. (2025), “Advances in Object Detection and Localization Techniques for Fruit Harvesting Robots,” Agronomy 15(1), 145.** DOI: https://doi.org/10.3390/agronomy15010145

เข้าถึงบทความ review ฉบับเต็มได้ ทบทวนงานประมาณ 120 ชิ้นด้าน fruit detection และ 3-D localization กล่าวถึง RGB/RGB-D/LiDAR, dataset scarcity, occlusion, lighting, generalization, localization error และ real-time constraints พร้อมอ้างถึงงาน coconut maturity ปี 2021 และ coconut cluster occlusion ปี 2022 เป็น review ภาพรวม ไม่ใช่ benchmark ใหม่เฉพาะมะพร้าว

### 3.2 สิ่งที่วงการทราบอยู่แล้ว

- การตรวจจับ maturity stage ของมะพร้าวไม่ใช่โจทย์ใหม่
- การตรวจจับช่อมะพร้าวที่ถูกใบบังไม่ใช่โจทย์ใหม่
- Detection, segmentation และ 3-D localization ของผลไม้ด้วย RGB-D/LiDAR เป็นแนวทางที่มีอยู่แล้ว
- การเปลี่ยน detector, backbone, attention block หรือจำนวน class ไม่เพียงพอที่จะเป็น novelty
- ห้ามตีความ appearance class เป็น biological maturity หรือ harvest readiness หากไม่มีข้อมูลชีววิทยาอิสระรองรับ

### 3.3 ขอบเขต PUI89 ที่พอปกป้องได้

คงชื่อที่อนุมัติ: **Automatic Coconut Appearance-Stage Classification** กำหนด 4 กลุ่มเป็น appearance band ที่สังเกตได้จากภาพ ไม่ใช่ maturity class ระบุคุณลักษณะที่วัดได้ เช่น การกระจายสี รูปร่าง/เรขาคณิต และพื้นผิว พร้อมกฎ deterministic/synthetic ที่ใช้กำหนด class หากหลักฐานไม่พอให้เป็น UNKNOWN

ข้อเสนอที่อาจทดสอบได้ แต่ยังไม่ถือว่าพิสูจน์แล้ว:

1. taxonomy ของ appearance 4 กลุ่มที่นิยามแบบ deterministic และ versioned จากพารามิเตอร์ฉากสังเคราะห์
2. pipeline สร้าง synthetic ground truth และตรวจคุณภาพที่แยก appearance label ออกจาก biological maturity
3. การทดสอบ robustness ต่อแสง มุมกล้อง occlusion สภาพ rendering และพื้นหลัง
4. การประเมิน calibration/abstention ในกรณีภาพกำกวมหรืออยู่นอก distribution

### 3.4 การทดสอบเพื่อหักล้างข้อเสนอ

- เปรียบเทียบ taxonomy 4 กลุ่มกับ threshold สี/geometry แบบง่ายและ baseline image classification มาตรฐาน
- เปลี่ยนแสง white balance, exposure, viewpoint, background, occlusion และ material parameters แยกจากกัน
- ตรวจว่าพารามิเตอร์ appearance ทางกายภาพเดียวกันให้ label คงที่ข้าม renderer seeds และ scene configurations
- วัด class-wise precision/recall/F1, macro-F1, balanced accuracy, calibration error, selective risk/coverage และ UNKNOWN rate
- ใช้ leave-one-render-condition-out และ leave-one-scene-family-out ห้ามนำภาพ render ที่เกือบซ้ำไปอยู่ทั้ง train และ test
- ห้ามตีความผลเป็น biological maturity หรือ harvest readiness

### 3.5 ข้อสรุป

**HOLD.** แนวคิดกว้างเรื่อง coconut classification/maturity ซ้ำกับงานเดิม ต้องทำต่อเฉพาะ 4 กลุ่ม appearance และ deterministic synthetic ground truth ความใหม่จะต้องแสดงให้เห็นว่า protocol, evidence quality และ robustness analysis เพิ่มคุณค่าเหนือกว่างาน maturity/occlusion detection ที่มีอยู่แล้ว

## 4. C02 — Uncertainty-Aware Coconut Detection, Range Estimation and Robotic Harvest-Target Localization

### 4.1 งานเดิมที่ใกล้เคียงที่สุด

**Divyanth et al. (2022), Foods 11(23), 3903.** DOI: https://doi.org/10.3390/foods11233903

เนื้อหาฉบับเต็มยืนยันการตรวจจับช่อมะพร้าวด้วย class non-occluded/leaf-occluded และระบุแรงจูงใจด้าน robotic harvesting ผู้เขียนกล่าวว่าการตรวจจับช่วยวางแผนการเก็บเกี่ยวและตำแหน่งตัดได้ แต่การทดลองที่รายงานเป็น detection/occlusion classification ไม่ใช่ pipeline 3-D localization และ safe reachability ที่ตรวจสอบอิสระครบวงจร

**Shi et al. (2025), Agronomy 15(1), 145.** DOI: https://doi.org/10.3390/agronomy15010145

เนื้อหาฉบับเต็มทบทวน 3-D fruit localization ด้วย RGB-D, laser ranging, terrestrial laser scanning และ RGB/SLAM/LiDAR รวมถึงตัวอย่างค่าคลาดเคลื่อนระดับมิลลิเมตรในระบบผลไม้บางชนิด แต่ห้ามนำตัวเลขเหล่านั้นมาอ้างเป็นผลของมะพร้าวหรือเครื่องจักร PUI89 โดยตรง

**Parvathi & Tamil Selvi (2021), Biosystems Engineering 202, 119–132.** DOI: https://doi.org/10.1016/j.biosystemseng.2020.12.002

ระเบียนผู้จัดพิมพ์ยืนยันว่ามีงานตรวจจับ maturity ของมะพร้าวแล้ว แต่ยังไม่ได้อ่านฉบับเต็ม

### 4.2 สิ่งที่วงการทราบอยู่แล้ว

- มีงานตรวจจับช่อมะพร้าวและจำแนก occlusion แล้ว
- การระบุตำแหน่งผลไม้ 3 มิติด้วย depth camera, LiDAR และ camera-pose estimation เป็นงานที่มีอยู่แล้ว
- คำว่า uncertainty-aware localization ไม่ใช่ novelty หากไม่มี uncertainty model, independent reference, การใช้ผลเพื่อการตัดสินใจ และหลักฐานเปรียบเทียบที่ชัดเจน
- Detection accuracy ไม่ได้ยืนยัน range ที่แม่นยำ, world-coordinate localization, collision-free reachability หรือการเก็บเกี่ยวสำเร็จ

### 4.3 ขอบเขต PUI89 ที่พอปกป้องได้

จำกัด C02 เป็น **evidence-grounded target localization and safe-reach assessment สำหรับเครื่องเก็บเกี่ยวมะพร้าวแบบแขนกลจากพื้น** และแยกผลลัพธ์ดังนี้

1. image-space target detection
2. range estimate
3. world-frame target position
4. uncertainty/covariance และสถานะ sensor consistency
5. occlusion/visibility status
6. manipulator reachability และ collision-clearance status
7. action state: PROCEED / HOLD / ABSTAIN

ข้อเสนอที่อาจมีคุณค่า คือการเชื่อมจาก coconut cluster ที่ตรวจพบไปสู่การตัดสินใจว่าเป้าหมายเอื้อมถึงได้จริงหรือไม่ พร้อม uncertainty และ safe abstention ไม่ใช่การสร้าง detector ใหม่เพียงอย่างเดียว

### 4.4 Ground truth และการทดลอง

- Synthetic scene geometry และ simulator object transforms ใช้เป็น exact target position, surface geometry, occlusion และ collision clearance ได้เฉพาะการทดลอง simulation
- Calibrated camera/robot transforms และ direct range measurements ใช้ได้เมื่อผ่าน independent calibration และ sensor integrity checks
- ห้ามใช้ model prediction เป็น ground truth ของตำแหน่งเป้าหมาย
- รายงาน 3-D position error แยกแกนและระยะ, orientation error หากเกี่ยวข้อง, uncertainty calibration/coverage, ผลตามระดับ occlusion, false-safe reach decisions, abstention rate, collision/clearance violations และ end-to-end latency
- ทดสอบ viewpoint, illumination, foliage occlusion, cluster density, range, calibration drift, sensor dropout และ geometry perturbations
- แยก simulated reachability ออกจากการทดสอบแขนกลจริงในอนาคต

### 4.5 ข้อสรุป

**HOLD.** Detection และ fruit localization มีงานเดิมแล้ว แนวทาง integrated uncertainty-to-reachability อาจควรทดสอบ แต่ยังไม่ยืนยันว่าใหม่ ต้องมี baseline ที่แข็งแรงและการทดสอบหักล้างคุณค่าของ uncertainty-aware abstention และ geometric reachability checks

## 5. S01 — Terrain Perception and Uncertainty-Aware Traversability Assessment for a Quadruped Inspection Robot

### 5.1 งานเดิมที่ใกล้เคียงที่สุด — อ่านฉบับเต็มแล้ว

**Vecchio et al. (2024), “Terrain traversability prediction through self-supervised learning and unsupervised domain adaptation on synthetic data,” Autonomous Robots 48, article 4.** DOI: https://doi.org/10.1007/s10514-024-10158-4

เข้าถึงเนื้อหาฉบับเต็มจากผู้จัดพิมพ์และตรวจส่วน introduction, related work, model, synthetic data, training และ evaluation

รายละเอียดสำคัญ:
- ทำนาย traversability จาก RGB image เป็น regression ตาม vertical bands ของภาพ
- รวม synthetic supervised training, self-supervised feature learning และ unsupervised domain adaptation ไปยังภาพจริงที่ไม่มี label
- สร้างข้อมูลสังเคราะห์ด้วย MIDGARD; label จาก engine ใช้ object flags, simulated rays/collisions และ slope threshold ที่ขึ้นกับความสามารถของหุ่นยนต์
- ระบุ synthetic RGB 2,271 frames จากฉาก meadow สังเคราะห์ขนาด 3,600 ตารางเมตร
- กำหนดวัตถุ เช่น rocks, trees, branches เป็น non-traversable และใช้ slope threshold 25° ในการทดลอง
- มีทั้ง simulated และ on-field navigation evaluation และระบุว่าการประเมิน traversability สูงเกินจริงอาจทำให้ชนหรือพลิกคว่ำ

นี่เป็นงานที่ชนโดยตรงกับแนวคิด synthetic automatic ground truth และ traversability assessment ของ PUI89 จึงไม่สามารถอ้างว่า “สร้าง synthetic labels อัตโนมัติสำหรับ terrain traversability” หรือ “synthetic-to-real traversability prediction” เป็น novelty เพียงอย่างเดียวได้

**Wellhausen et al. (2021), “Rough Terrain Navigation for Legged Robots using Reachability Planning and Template Learning.”** ETH Research Collection มีระเบียน manuscript accepted ที่ระบุ open access แต่ metadata ด้านสิทธิ์ระบุ “In Copyright — Non-Commercial Use Permitted” ใช้ศึกษาเป็นวรรณกรรมได้ แต่ code/data/artifacts ไม่ได้ผ่านสิทธิ์ commercial reuse โดยอัตโนมัติ

ระเบียนกล่าวถึง reachability-based planning สำหรับ legged robots โดยใช้ reachability volumes และ body volumes แทน morphology และข้อจำกัดการสัมผัสกับสภาพแวดล้อม ยืนยันว่า geometric feasibility เฉพาะ legged robot มีงานศึกษาแล้ว

**Muhamad, Kim & Park (2024), “Robust Traversability Prediction Using Multiple Costs for Quadruped Robot in Random Terrains,” IEEE Access 12, 32507–32517.** DOI: https://doi.org/10.1109/ACCESS.2024.3371579

ระเบียนที่เข้าถึงได้บ่งชี้การทำนาย traversability แบบ multi-cost สำหรับ quadruped แต่ยังไม่ได้อ่านฉบับเต็ม จัดเป็นงานชนที่ต้องตรวจต่อเป็นลำดับต้น

### 5.2 สิ่งที่วงการทราบอยู่แล้ว

- การสร้าง synthetic scene labels ด้วย geometry, collision rays และ slope constraints มีงานทำแล้ว
- self-supervised learning และ synthetic-to-real domain adaptation สำหรับ traversability มีงานทำแล้ว
- มีการใช้ conservative loss เพื่อลงโทษการประเมิน traversability สูงเกินจริง
- reachability และ body-clearance constraints สำหรับ legged robot มีงานทำแล้ว
- มีงาน quadruped traversability prediction ด้วยหลาย terrain costs

### 5.3 ขอบเขต PUI89 ที่พอปกป้องได้

ห้ามอ้าง traversability prediction ทั่วไป, synthetic ground-truth generation, domain adaptation หรือ quadruped reachability เป็นสิ่งใหม่

ข้อเสนอที่แคบลง: **uncertainty-calibrated, quadruped-specific physical-feasibility assessment under degraded sensing** โดยแยก:
- geometric traversability
- foothold/support feasibility
- body-clearance feasibility
- slope/step/roughness constraints
- friction/contact uncertainty (ใช้ได้เมื่อมี simulator physics หรือ direct measurement ที่ถูกต้องเท่านั้น)
- unknown/unobserved terrain

การตัดสินใจของหุ่นยนต์ควรคืนค่า PROCEED / HOLD / DEGRADED / STOP พร้อมหลักฐานและ uncertainty ที่ใช้ตัดสิน ทั้งนี้ decision protocol ยังเป็นสมมติฐานจนกว่าจะเปรียบเทียบ baseline

### 5.4 การทดสอบเพื่อหักล้างข้อเสนอ

- เปรียบเทียบ geometry-only, multi-cost, reachability-only และ proposed uncertainty-aware methods
- แยกทดสอบ rocks, gravel, loose soil, vegetation, steps, slopes, narrow footholds, wet/low-friction surfaces และ man-made uneven surfaces
- จำลอง sensor dropout, depth noise, LiDAR sparsity, camera blur, calibration drift และ partial occlusion
- วัด false-safe rate, false-stop rate, traversability calibration, Brier score หรือ regression calibration ที่เหมาะสม, risk-coverage, worst-condition performance, clearance margin และ contact/support constraint violations
- ใช้ terrain family และ simulator seeds ที่กันไว้ ห้าม scene-template leakage
- ใช้ exact simulator geometry และ physics state เป็น synthetic ground truth ห้ามใช้ model estimates หรือ pseudo-labels เป็น truth
- แยกการทดลองกับหุ่นยนต์จริงในอนาคตออกจาก simulation metrics

### 5.5 ข้อสรุป

**HOLD / มีงานชนสูง** เป็น collision ที่ชัดที่สุดในชุดนี้ จะทำต่อได้เมื่อแสดงความก้าวหน้าเฉพาะ quadruped ที่ทดสอบได้และเหนือกว่างาน synthetic traversability, domain adaptation, multiple terrain costs และ reachability planning

## 6. S02 — Balance-Loss Prediction and Recovery-State Assessment for a Quadruped Inspection Robot

### 6.1 งานเดิมที่ใกล้เคียงที่สุด

**Sun et al. (2022), “Balance Control of a Quadruped Robot Based on Foot Fall Adjustment,” Applied Sciences 12(5), 2521.** DOI: https://doi.org/10.3390/app12052521

เข้าถึงและอ่านฉบับเต็มจากผู้จัดพิมพ์ วิธีใช้ trunk pitch/roll feedback ทำนายตำแหน่งเท้า ปรับ touchdown location และใช้ landing-time difference/flight rate ของขาคู่ทแยงเพื่อเพิ่ม dynamic balance ผลการตรวจสอบที่รายงานเป็น simulation-based ชนโดยตรงกับแนวคิดทั่วไปเรื่อง posture-based balance correction และ touchdown adjustment

**Sun et al. (2024), “Fall prediction, control, and recovery of quadruped robots,” ISA Transactions 151, 86–102.** DOI: https://doi.org/10.1016/j.isatra.2024.05.039

ไม่สามารถเข้าถึง full text จากผู้จัดพิมพ์ได้โดยไม่เสียค่าใช้จ่าย ระเบียนผู้จัดพิมพ์และสถาบันระบุ fall prediction, fall controller/contact-sequence generation และ reinforcement-learning-based recovery ระเบียนสถาบันรายงาน accuracy สูงสุด 95% ก่อนการล้มประมาณ 395 ms ตัวเลขนี้บันทึกจาก metadata ของผู้จัดพิมพ์/สถาบัน ไม่ได้ทำซ้ำหรืออ่านรายละเอียดฉบับเต็มในการทบทวนนี้

**Xiao et al. (2025), “Learning stable bipedal locomotion skills for quadrupedal robots on challenging terrains with automatic fall recovery,” npj Robotics 3, article 22.** DOI: https://doi.org/10.1038/s44182-025-00043-2

พบระเบียน Open Access แต่ยังไม่ได้อ่านบทความฉบับเต็มในชุดนี้ เป็นงานชนอีกชิ้นในด้าน automatic recovery และ locomotion บน terrain ที่ท้าทาย

### 6.2 สิ่งที่วงการทราบอยู่แล้ว

- posture-feedback balance control และ foot-placement adjustment มีงานทำแล้ว
- fall prediction, การสลับไป fall controller และ learned recovery มีงานตีพิมพ์แล้ว
- automatic fall recovery บน terrain ที่ท้าทายเป็นทิศทางวิจัยที่กำลังพัฒนา
- ข้ออ้าง “ทำนายว่าจะล้มและฟื้นตัว” เพียงอย่างเดียวไม่ใช่ novelty ที่ปกป้องได้

### 6.3 ขอบเขต PUI89 ที่พอปกป้องได้

จำกัด S02 เป็น **sensor/physics-grounded balance-loss state estimation and recovery-quality assessment** แทนการอ้าง fall detection หรือ recovery control แบบทั่วไป

กำหนด state ที่ตรวจสอบได้จาก simulator/robot state เช่น:
- STABLE
- DISTURBED_BUT_RECOVERABLE
- SUPPORT_MARGIN_CRITICAL
- BALANCE_LOSS_IMMINENT
- FALLING
- CONTACT/IMPACT
- RECOVERY_IN_PROGRESS
- RECOVERED
- RECOVERY_FAILED
- UNKNOWN

แต่ละ state ต้องมีกฎ deterministic ที่ versioned หรือเกณฑ์จาก physics ชัดเจน เป็น engineering states ไม่ใช่ biological labels หาก sensor/physics state ไม่เพียงพอให้ใช้ UNKNOWN

### 6.4 การทดสอบเพื่อหักล้างข้อเสนอ

- เปรียบเทียบ posture-threshold, contact/force/IMU feature, model-based stability และ learned sequence baselines
- วัด prediction lead time, event precision/recall, false alarms ต่อชั่วโมง, missed falls, state-transition delay และ UNKNOWN/abstention rate
- วัด recovery success, time-to-stable, impact/contact severity, residual body oscillation และ locomotion quality หลัง recovery
- จำลอง controlled pushes, slip events, foothold loss, slope changes, uneven support, sensor delay/dropout และ actuator saturation
- ใช้ simulator ground-truth state และ force/contact variables เป็น label และเก็บ independent held-out evaluation record
- ห้ามอ้าง physical safety หรือ real-world fall prevention จาก simulation อย่างเดียว

### 6.5 ข้อสรุป

**HOLD / มีงานชนสูง** การทำนายการล้มและ recovery แบบทั่วไปมีงานแล้ว ทำต่อได้เมื่อ PUI89 แสดง state-assessment/evaluation protocol ใหม่ หรือ early-warning advantage ที่มีหลักฐานจาก sensor/physics หรือ recovery-quality metric ที่ทำซ้ำได้และผ่านการเปรียบเทียบกับ baseline

## 7. ข้อสรุปร่วมและรายการดำเนินการ

1. **C01:** ล็อก 4 appearance groups และนิยาม deterministic ให้ชัด ตัดคำกล่าวอ้าง biological maturity/harvest readiness ออก
2. **C02:** เขียนสายโซ่ target-to-world-frame-to-reachability uncertainty; detection อย่างเดียวไม่พอ
3. **S01:** เขียน novelty hypothesis ใหม่หลังเปรียบเทียบ Vecchio et al. (2024), quadruped multi-cost traversability และ reachability planning
4. **S02:** ปรับ novelty hypothesis หลังอ่าน Sun et al. (2024) และ Xiao et al. (2025) ฉบับเต็ม หากเข้าถึงได้โดยไม่เสียเงิน ห้ามขอสิทธิ์หรือส่งข้อความหาผู้เขียน
5. ทุกหัวข้อต้องมี claim-to-source table และ falsification matrix ก่อนเลือก model
6. ใช้ dataset/software/weights ของแหล่งใดได้ต่อเมื่อผ่านการตรวจสิทธิ์รายไฟล์, origin/control, privacy, provenance และ SHA-256 แยกต่างหาก การอ่านบทความไม่ได้ให้สิทธิ์นำข้อมูลมาใช้
7. ห้ามเริ่ม training หรืออ้าง validation จนกว่า approved data และ independent evaluation references จะผ่าน PUI89 gates

## 8. บรรณานุกรมและสถานะการเข้าถึง

1. Parvathi, S. & Tamil Selvi, S. (2021). Detection of maturity stages of coconuts in complex background using Faster R-CNN model. *Biosystems Engineering*, 202, 119–132. https://doi.org/10.1016/j.biosystemseng.2020.12.002 — **อ่านเฉพาะ abstract/ระเบียน; ยังไม่ได้อ่านฉบับเต็ม**
2. Divyanth, L.G. et al. (2022). Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting. *Foods*, 11(23), 3903. https://doi.org/10.3390/foods11233903 — **อ่านฉบับเต็มจากผู้จัดพิมพ์แล้ว**
3. Shi, X. et al. (2025). Advances in Object Detection and Localization Techniques for Fruit Harvesting Robots. *Agronomy*, 15(1), 145. https://doi.org/10.3390/agronomy15010145 — **อ่าน review ฉบับเต็มจากผู้จัดพิมพ์แล้ว**
4. Vecchio, G. et al. (2024). Terrain traversability prediction through self-supervised learning and unsupervised domain adaptation on synthetic data. *Autonomous Robots*, 48, article 4. https://doi.org/10.1007/s10514-024-10158-4 — **อ่านฉบับเต็มจากผู้จัดพิมพ์แล้ว**
5. Wellhausen, L. et al. (2021). Rough Terrain Navigation for Legged Robots using Reachability Planning and Template Learning. ETH Research Collection — **ตรวจระเบียนและ abstract; ยังไม่ได้อ่าน accepted manuscript ฉบับเต็ม; rights metadata ระบุ non-commercial use permitted**
6. Muhamad, F., Kim, J.-S. & Park, J.-H. (2024). Robust Traversability Prediction Using Multiple Costs for Quadruped Robot in Random Terrains. *IEEE Access*, 12, 32507–32517. https://doi.org/10.1109/ACCESS.2024.3371579 — **ตรวจระเบียน/abstract; ยังไม่ได้อ่านฉบับเต็ม**
7. Sun, W. et al. (2022). Balance Control of a Quadruped Robot Based on Foot Fall Adjustment. *Applied Sciences*, 12(5), 2521. https://doi.org/10.3390/app12052521 — **อ่านฉบับเต็มจากผู้จัดพิมพ์แล้ว**
8. Sun, H. et al. (2024). Fall prediction, control, and recovery of quadruped robots. *ISA Transactions*, 151, 86–102. https://doi.org/10.1016/j.isatra.2024.05.039 — **ตรวจ abstract และ institutional metadata; ยังไม่ได้อ่านฉบับเต็ม**
9. Xiao, E. et al. (2025). Learning stable bipedal locomotion skills for quadrupedal robots on challenging terrains with automatic fall recovery. *npj Robotics*, 3, article 22. https://doi.org/10.1038/s44182-025-00043-2 — **พบระเบียน Open Access; ยังไม่ได้อ่านฉบับเต็มในชุดนี้**

## 9. บันทึกความครบถ้วนของการทบทวน

| รายการ | สถานะ |
|---|---|
| ตรวจขอบเขต 4 หัวข้อเทียบ prior art ใกล้เคียง | Implemented |
| อ่าน full text จากผู้จัดพิมพ์ | Divyanth 2022; Shi 2025; Vecchio 2024; Sun 2022 |
| ระบุชัดเจนว่ารายการใดอ่านได้เพียง abstract/metadata | Parvathi 2021; Sun 2024; Xiao 2025; Muhamad 2024 |
| อนุมัติสิทธิ์ dataset/software | NOT PERFORMED |
| ทำ systematic review / exhaustive search | NOT PERFORMED |
| มีผู้ประเมินอิสระคนที่สอง | NOT PERFORMED |
| ยืนยัน novelty | NO |
| ทำ experiments/training/physical validation | NOT PERFORMED |
| ตรวจ Q1 quartile / journal fit | NOT PERFORMED |

**สรุป:** ดำเนินการประเมิน collision 4 หัวข้อแล้ว พบงานชนที่ชัดเจนจากการอ่านฉบับเต็ม 2 ด้าน ได้แก่ synthetic traversability ground truth (S01) และ quadruped balance control (S02) ส่วน C01/C02 มีงานเดิมด้าน coconut maturity/occlusion detection และ 3-D fruit localization เช่นกัน ให้ทั้งสี่หัวข้อคงสถานะ HOLD จนกว่า novelty hypothesis ที่จำกัดขอบเขตจะผ่านการเปรียบเทียบวรรณกรรมและการทดลองหักล้าง


## Canonical topic registry correction — 18 December 2026

**Naming authority:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md` on branch `feat/master-gap-execution-control-20261216`. The registry, not legacy headings or older protocol drafts, controls all topic IDs, product ownership and working titles. This audit's earlier topic labels are descriptive/legacy labels only and must not override that registry.

In particular, the earlier N01/N02 wheel–terrain discussion in this initial scan is **deprecated for the current AI NOMAD topic IDs**. It must not be cited as the current N01/N02 research definition or used to define their datasets, ground truth, experiments or manuscript claims. Current AI NOMAD topics are N01 luggage handling-event reconstruction and N02 privacy-preserving travel-environment perception. The wheel–terrain literature may remain background literature only if a separately approved topic later adopts that scope.

Use the canonical titles below in all new material. Any older title in this document is a search shorthand, not a replacement for the canonical title.

| ID | Canonical working title |
|---|---|
| C01 | Automatic Coconut Appearance-Group Classification under Visual Variations |
| C02 | Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction |
| S01 | Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation |
| S02 | Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies |
| H01 | Privacy-Preserving Identity-Free Occupancy Estimation |
| H02 | Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment |
| N01 | Luggage Handling-Event Reconstruction from Multimodal Sensor Data |
| N02 | Privacy-Preserving Context-Aware Travel Environment Perception |
| V01 | Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions |
| V02 | Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention |
| M01 | Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment |
| M02 | Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults |

This correction changes taxonomy alignment only. It does not establish novelty, rights clearance, completed experiments, validation or Q1 acceptance.
