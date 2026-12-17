# 04 — AI NOMAD: Canonical N01/N02 Research Plan

**Product identity:** Upright smart-suitcase AI travel assistant with four integrated wheels and user-directed handling. NOMAD is not a quadruped robot.  
**Status:** Proposed research plan. No luggage-event model, travel-perception model, physical mobility performance or field validation is claimed.

> **Scope correction (17 December 2026):** This file supersedes the earlier wheel–terrain/slip and outdoor traversability N01/N02 plan. Active topic definitions are controlled by the [Canonical 12-Topic Registry](../PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md), [Research Alignment Matrix](../PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md) and [Automatic GT Standard](../PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md).

## N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data

### Research question

Can synchronized inertial, contact and luggage-state observations reconstruct handling-event type and timing, and quantify impact exposure under varying payload and handling conditions, with calibrated uncertainty and explicit UNKNOWN states?

### Scope and exclusions

- Reconstruct events such as lift, set-down, tilt, roll, collision/contact and abnormal handling where these events are operationally defined.
- Estimate event timing, orientation change and impact exposure only where sensor and simulator references support the quantity.
- An impact or shock measurement is not proof that luggage contents or structure are damaged.
- Do not claim damage diagnosis without an independent physical damage reference and a separately approved study.
- Do not reuse wheel slip, traction, wheel–terrain interaction or mobility-failure prediction as N01.

### Automatic ground truth

Permitted sources:
- Rigid-body simulator states and known object/load parameters.
- Deterministic contact-event timestamps and impulse/force outputs.
- Direct IMU measurements and calibrated sensor transforms.
- Deterministic event rules and traceable luggage/load metadata.

No human annotation, manual correction, expert-created event labels, VLM labels or pseudo-labels. Unsupported or ambiguous events are UNKNOWN. Keep synthetic and physical sensor evidence separate.

### Experimental design

1. Define event ontology, coordinate frames, units, sensor rates and timing tolerance before data generation.
2. Generate synthetic luggage scenes with counterfactual changes to payload, orientation, handling speed, contact surface and sensor placement.
3. Compare deterministic threshold/event baselines, signal-feature baselines and a compact temporal model only if the GT and rights gates pass.
4. Evaluate event F1, event-time error, impact-exposure MAE where physically defined, calibration, abstention coverage, fault robustness and grouped generalisation.
5. Split by luggage instance, payload configuration, simulator seed/scene and handling sequence to prevent near-duplicate leakage.
6. Inject sensor dropout, drift, timestamp jitter, clipping and contradictory signals.
7. Record negative results, UNKNOWN coverage, failure cases and exact generator/configuration hashes.

### Safety and evidence boundary

No deliberate destructive impact testing or unsafe luggage handling is required. Simulation establishes only simulator-bounded evidence. Real luggage sensor trials, if later authorised, must be non-destructive, instrumented and separately reviewed. No damage, airline-compliance or product durability claim follows from event reconstruction alone.

## N02 — Privacy-Preserving Context-Aware Travel Environment Perception

### Research question

Can a travel assistant estimate free space and dynamic obstacles from privacy-minimised visual/depth observations while reducing identity leakage and abstaining when occlusion, motion or sensor faults make the scene uncertain?

### Scope and exclusions

- Estimate free-space geometry, obstacle position/velocity, occlusion and scene-level travel context.
- Evaluate privacy leakage, identity recoverability and utility trade-offs.
- Do not perform face recognition, identity classification, persistent re-identification or continuous person tracking.
- Do not redefine N02 as four-wheel traversability or outdoor terrain-failure prediction.
- Outputs are advisory scene estimates, not autonomous mobility authority.

### Automatic ground truth

Permitted sources:
- Simulator scene geometry, camera pose and calibration.
- Known obstacle geometry, position and velocity.
- Rendered depth and deterministic free-space/occlusion rules.
- Sensor timestamps, modality health and traceable scene metadata.

AI/VLM predictions are never GT. No human annotation, manual mask correction or pseudo-labels. Unsupported geometry or object motion is UNKNOWN.

### Experimental design

1. Define privacy threat model, data minimisation target, free-space and obstacle ontology, coordinate frames and uncertainty units.
2. Generate synthetic terminal, station, hotel and public-building scenes with varied density, lighting, occlusion, dynamic obstacles and camera viewpoints.
3. Compare geometry-only and visual baselines before multimodal fusion.
4. Evaluate free-space IoU, obstacle detection/localisation, velocity error where measurable, identity-leakage rate, privacy-utility trade-off, calibration and risk-coverage.
5. Use scene/route/seed-separated splits; hold out entire layouts and environmental configurations.
6. Inject camera blur, exposure changes, depth holes, motion blur, timestamp delay, sensor dropout and adversarial occlusion.
7. Record privacy failure cases and UNKNOWN/abstention coverage, not only average perception scores.

### Safety and evidence boundary

Synthetic scenes do not establish real terminal performance, accessibility compliance or safe autonomous navigation. Any future real-scene evaluation requires lawful rights, privacy review and data minimisation. The model remains an advisory perception component; separate safety controls and user supervision remain necessary.

## Shared NOMAD implementation boundary

- N01 and N02 have separate input/output contracts, GT generators, datasets, metrics and evidence packages.
- Shared AI Core may provide common timestamp, provenance, uncertainty, sensor-health, evaluation and evidence interfaces.
- No cross-topic transfer of labels or validation status.
- No data/model is approved by this document.
- No training or field trial is claimed.
- Zero-cost/local-first constraints, model/data origin restrictions and file-level commercial AI-training rights remain mandatory.


---

## ฉบับภาษาไทย (Thai Edition — Canonical N01/N02)

**อัตลักษณ์ผลิตภัณฑ์:** AI NOMAD เป็นกระเป๋าเดินทางอัจฉริยะแบบตั้งตรง มีล้อ 4 ล้อและการจัดการโดยผู้ใช้ ไม่ใช่หุ่นยนต์สี่ขา  
**สถานะ:** Proposed research plan — ยังไม่มีการยืนยันโมเดล luggage-event, travel-perception, สมรรถนะการเคลื่อนที่จริง หรือ field validation

**การแก้ไขขอบเขต 17 ธันวาคม 2026:** ไฟล์นี้แทนที่แผน N01/N02 รุ่นเดิมที่เน้น wheel-terrain/slip และ outdoor traversability ให้ยึด [Canonical Registry](../PUI89_CANONICAL_12_TOPIC_REGISTRY_20261217.md), [Research Alignment Matrix](../PUI89_12_TOPIC_RESEARCH_ALIGNMENT_MATRIX_20261217.md) และ [Automatic GT Standard](../PUI89_AUTOMATIC_LABEL_GENERATION_STANDARD_12_TOPICS_V1.0.md)

### N01 — การสร้างเหตุการณ์การจัดการสัมภาระกลับคืนจากข้อมูลเซนเซอร์หลายรูปแบบ

**คำถามวิจัย:** ข้อมูล inertial, contact และ luggage-state ที่ซิงโครไนซ์กัน สามารถใช้สร้างชนิดและเวลาของเหตุการณ์การจัดการสัมภาระกลับคืน และประเมิน impact exposure ภายใต้ payload/handling conditions ต่างกัน พร้อม uncertainty ที่ calibrated และสถานะ UNKNOWN ได้หรือไม่

**ขอบเขต:** เหตุการณ์ lift, set-down, tilt, roll, collision/contact และ abnormal handling ที่นิยามเชิงปฏิบัติการได้ ประเมิน event timing, orientation change และ impact exposure เฉพาะเมื่อ sensor/simulator reference รองรับ การวัดแรงกระแทกไม่ใช่หลักฐานว่าสัมภาระหรือโครงสร้างเสียหาย ห้ามอ้าง damage diagnosis หากไม่มี independent physical damage reference และการศึกษาแยกต่างหาก ห้ามนำ wheel slip, traction, wheel-terrain interaction หรือ mobility-failure prediction กลับมาเป็น N01

**แหล่ง Automatic GT ที่อนุญาต:**
- rigid-body simulator states และ known object/load parameters
- deterministic contact-event timestamps และ impulse/force outputs
- direct IMU measurements และ calibrated sensor transforms
- deterministic event rules และ traceable luggage/load metadata

ห้าม human annotation, manual correction, expert-created event labels, VLM labels และ pseudo-labels เหตุการณ์ที่กำกวมหรือไม่มีหลักฐานให้ UNKNOWN แยก synthetic กับ physical sensor evidence

**การทดลอง:** กำหนด event ontology, coordinate frames, units, sensor rates และ timing tolerance ก่อนสร้างข้อมูล; สร้าง synthetic luggage scenes โดยเปลี่ยน payload, orientation, handling speed, contact surface และ sensor placement แบบ counterfactual; เปรียบเทียบ deterministic threshold/event, signal-feature baseline และ temporal model ขนาดเล็กเมื่อ GT/rights ผ่าน; ประเมิน event F1, event-time error, impact-exposure MAE เมื่อมีนิยามทางฟิสิกส์, calibration, abstention coverage, fault robustness และ grouped generalisation; split ตาม luggage instance, payload configuration, simulator seed/scene และ handling sequence; inject sensor dropout, drift, timestamp jitter, clipping และ contradictory signals; บันทึก negative results, UNKNOWN coverage และ generator/config hashes

**ความปลอดภัยและหลักฐาน:** ไม่จำเป็นต้องทดสอบกระแทกแบบทำลายหรือจัดการสัมภาระอย่างไม่ปลอดภัย Simulation ให้หลักฐานเฉพาะขอบเขต simulator เท่านั้น หากอนุมัติ real sensor trials ภายหลัง ต้องเป็น non-destructive, instrumented และผ่าน review แยกต่างหาก ห้ามอนุมานความเสียหาย airline compliance หรือ durability จาก event reconstruction เพียงอย่างเดียว

### N02 — การรับรู้สภาพแวดล้อมการเดินทางตามบริบทโดยคุ้มครองความเป็นส่วนตัว

**คำถามวิจัย:** ระบบช่วยเดินทางสามารถประมาณ free space และ dynamic obstacles จาก visual/depth observations ที่ลดข้อมูลส่วนบุคคลได้หรือไม่ พร้อมลด identity leakage และ abstain เมื่อ occlusion, motion หรือ sensor faults ทำให้ฉากไม่แน่นอน

**ขอบเขต:** ประมาณ free-space geometry, obstacle position/velocity, occlusion และ travel context ระดับฉาก ประเมิน privacy leakage และ trade-off ระหว่าง privacy กับ utility ห้าม face recognition, identity classification, persistent re-identification หรือ continuous person tracking ห้ามเปลี่ยน N02 เป็น four-wheel traversability หรือ outdoor terrain-failure prediction ผลลัพธ์เป็นคำแนะนำ perception ไม่ใช่อำนาจควบคุมการเคลื่อนที่อัตโนมัติ

**แหล่ง Automatic GT ที่อนุญาต:** simulator scene geometry, camera pose/calibration, obstacle geometry/position/velocity, rendered depth, deterministic free-space/occlusion rules, sensor timestamps, modality health และ traceable scene metadata AI/VLM predictions ไม่ใช่ GT ห้าม human annotation, manual mask correction และ pseudo-labels geometry หรือ motion ที่ไม่รองรับให้ UNKNOWN

**การทดลอง:** กำหนด privacy threat model, data minimisation, free-space/obstacle ontology, coordinate frames และ uncertainty units; สร้าง synthetic terminal/station/hotel/public-building scenes ที่มี density, lighting, occlusion, dynamic obstacles และ viewpoints หลากหลาย; เปรียบเทียบ geometry-only กับ visual baselines ก่อน fusion; ประเมิน free-space IoU, obstacle detection/localisation, velocity error เมื่อวัดได้, identity-leakage rate, privacy-utility trade-off, calibration และ risk-coverage; split ตาม scene/route/seed และ hold out layouts; inject blur, exposure change, depth holes, motion blur, timestamp delay, dropout และ adversarial occlusion; บันทึก privacy failures และ UNKNOWN/abstention coverage

**ความปลอดภัยและหลักฐาน:** synthetic scenes ไม่พิสูจน์ performance ใน terminal จริง การเข้าถึงสำหรับผู้พิการ หรือ safe autonomous navigation การประเมิน real scenes ต้องมีสิทธิ์และ privacy review พร้อม data minimisation โมเดลเป็น advisory perception; ต้องมี safety controls แยกและผู้ใช้กำกับดูแล

### ขอบเขต implementation ร่วมของ NOMAD

N01 และ N02 ต้องมี input/output contracts, GT generators, datasets, metrics และ evidence packages แยกกัน Shared AI Core ใช้ร่วมได้เฉพาะ interfaces เช่น timestamp, provenance, uncertainty, sensor health, evaluation และ evidence ห้ามถ่ายโอน labels หรือ validation status ข้าม topic เอกสารนี้ไม่อนุมัติ data/model และไม่ได้อ้างว่ามี training หรือ field trial แล้ว ข้อกำหนด zero-cost/local-first, origin restrictions และ file-level commercial AI-training rights ยังคงบังคับใช้
