# End-to-End Research Execution Plans — All Six PUI89 Projects

**Snapshot date:** 25 November 2026  
**Status:** Research protocols and execution plans; not evidence of completed data collection, experiments, validation, product readiness or publication.

This directory turns the six study blueprints into project-specific, end-to-end research workflows. Each plan follows the same traceable lifecycle:

1. Define the scientific problem, intended contribution and boundaries.
2. Review literature and verify the gap before claiming novelty.
3. Obtain lecturer/domain-expert feedback and approve the protocol.
4. Discover global datasets and real images; verify source, licence, privacy and permitted use asset by asset.
5. Curate, annotate, adjudicate and freeze dataset versions.
6. Create group-aware train/validation/test splits and an untouched external test where feasible.
7. Establish reproducible baselines and resource-aware candidate models.
8. Run pre-registered experiments, ablations, robustness and failure analysis.
9. Evaluate statistics, uncertainty, domain shift and deployment constraints.
10. Produce evidence records, model cards, reproducibility package and a manuscript.
11. Conduct independent review, verify the target journal's current quartile and submit only when evidence supports it.
12. Maintain monthly and annual status, with dated evidence and explicit blockers.

## Project plans

| Project | End-to-end plan | Central research question |
|---|---|---|
| Coconut Harvest AI | [01 — Coconut](01-coconut-harvest-ai.md) | Can coconut maturity be classified reliably across orchards, trees, seasons and cameras? |
| PUI89 Sentinel | [02 — Sentinel](02-pui89-sentinel.md) | Can permitted facility-event monitoring preserve evidence provenance and handle uncertainty better than score-only methods? |
| AI HOME | [03 — HOME](03-ai-home.md) | Can a compact indoor assistant navigate and assist reliably around people and changing layouts? |
| AI NOMAD | [04 — NOMAD](04-ai-nomad.md) | Can a compact outdoor robot estimate traversability and hazards across terrain and weather? |
| AI Robot Car | [05 — Robot Car](05-ai-robot-car.md) | Can road-hazard warnings remain timely and calibrated across routes and adverse conditions? |
| EasyRide AI Step-Through Scooter | [06 — Scooter](06-easyride-scooter.md) | How does rider-view perception affect hazard-warning reliability for two-wheel mobility? |

## Shared controls

- **Shared AI Core:** all research adapters use version-pinned Observation, WorldState, ActionProposal, FailureReport and Evidence Passport contracts. Research integration is advisory; no direct actuation is authorised by these plans.
- **PUI89 model ownership:** a model is called PUI89-owned only when ownership, training contribution, data rights, code, weights, lineage, licence and evaluation evidence are documented. Registry inclusion is gated; reference or wrapper use is not ownership.
- **Thai-language delivery:** provide Thai explanations, protocols, annotation guides, consent/privacy notices and lectures. For language-capable models, test Thai separately and report Thai metrics independently. Translation alone is not model validation.
- **Global data:** “global” is a coverage objective, not a claim. Report actual countries, sites, seasons, conditions, camera viewpoints and missing strata. Do not scrape or redistribute images without rights.
- **No fabricated results:** planned/not recorded is not zero, complete or failed. No performance, Q1 acceptance, novelty or field-safety claim without reproducible evidence.
- **Resource constraints:** prefer open-source, non-Chinese-origin, provenance-clear and lightweight tools; CPU-first baselines. Do not incur paid API, cloud GPU, subscription or metered costs. Do not download/install tools or models without explicit approval.
- **Safety:** simulations, offline datasets and physical tests are separate evidence classes. Physical trials require risk assessment, supervision and applicable permissions.

## Research gates

| Gate | Exit evidence |
|---|---|
| G0 Scope | Approved research question, intended use, exclusions and risk boundary |
| G1 Literature | Search strategy, dated evidence map, gap statement and novelty uncertainty |
| G2 Protocol | Lecturer/domain review, hypotheses, endpoints, power/precision plan and analysis plan |
| G3 Data rights | Asset manifest, licence/permission, privacy/ethics and permitted-use decisions |
| G4 Dataset | Versioned annotations, quality review, group IDs and frozen split manifests |
| G5 Baseline | Reproducible baseline, pinned environment and experiment record |
| G6 Evaluation | Locked test, uncertainty intervals, subgroup/shift analysis and failure cases |
| G7 Core/model | Model card, provenance, weights hash, Thai/target-domain evaluation and conformance evidence |
| G8 Manuscript | Complete paper, evidence-linked claims, independent technical/statistical review |
| G9 Submission | Journal scope and current quartile verified on submission date; all authors approve |

No gate is considered passed because a document exists; the required evidence must be attached and reviewed.

## Monthly dashboard fields

For every project record: reporting month; gate; research question version; literature references screened/included; lecturer feedback; data sources and countries verified; images/assets with rights status; annotations and agreement; dataset version; split manifest hashes; experiments completed; model revision; primary metric with confidence interval; robustness/failure results; compute/hardware; Thai evaluation; blockers; next actions; evidence links; reviewer and review date.

## Current portfolio-wide status (2026-11-25)

These plans have been authored as research specifications. Project-specific approved protocols, rights-cleared image inventories, completed annotations, frozen splits, measured experiments, validated PUI89-owned weights and accepted manuscripts are **not established by this planning change**. Populate status only from project records and reproducible evidence.


---

## ฉบับภาษาไทย (Thai Edition)

**วันที่ snapshot:** 25 พฤศจิกายน 2026  
**สถานะ:** เอกสารแผนวิจัยและ workflow เท่านั้น ไม่ใช่หลักฐานว่าดำเนินการเก็บข้อมูล ทดลอง ตรวจสอบผลิตภัณฑ์ หรือเผยแพร่แล้ว

โฟลเดอร์นี้รวบรวมแผนวิจัยแบบ end-to-end ของโครงการทั้งหก โดยใช้วงจรที่ตรวจสอบย้อนกลับได้:

1. กำหนดปัญหาทางวิทยาศาสตร์ ผลงานที่คาดหวัง และขอบเขต
2. ทบทวนวรรณกรรมและตรวจสอบ research gap ก่อนกล่าวอ้าง novelty
3. ขอความเห็นผู้เชี่ยวชาญ/อาจารย์และอนุมัติ protocol
4. ค้นหา dataset และภาพจริงจากทั่วโลก พร้อมตรวจ source, license, privacy และสิทธิ์เป็นราย asset
5. คัดกรองและจัดการข้อมูลตามนโยบาย Ground Truth และ freeze dataset version
6. แบ่ง train/validation/test โดยคำนึงถึงกลุ่มข้อมูล และกัน external test ไว้เมื่อทำได้
7. สร้าง baseline ที่ทำซ้ำได้และเลือกโมเดลตามข้อจำกัดทรัพยากร
8. ทดลองตามแผน รวม ablation, robustness และ failure analysis
9. ประเมินสถิติ uncertainty, domain shift และข้อจำกัด deployment
10. จัดทำ evidence records, model cards, reproducibility package และ manuscript
11. ทบทวนโดยอิสระ ตรวจ quartile ของวารสาร ณ วันที่ยื่น และส่งเมื่อหลักฐานรองรับ
12. อัปเดตสถานะรายเดือน/รายปี พร้อมวันที่ หลักฐาน และ blockers

### แผนรายโครงการ

| โครงการในเอกสารชุดนี้ | แผน | ขอบเขตคำถาม |
|---|---|---|
| Coconut Harvest AI | [01 — Coconut](01-coconut-harvest-ai.md) | แผนเดิมเรื่อง maturity ถูก supersede; C01 ปัจจุบันจำแนกกลุ่มลักษณะภายนอกที่สังเกตได้เท่านั้น |
| PUI89 Sentinel | [02 — Sentinel](02-pui89-sentinel.md) | การตรวจจับเหตุการณ์/ความผิดปกติในสถานที่โดยรักษาที่มาหลักฐานและ uncertainty |
| AI HOME | [03 — HOME](03-ai-home.md) | ความน่าเชื่อถือของ perception และ navigation ในพื้นที่ภายในอาคารที่มีคนและ layout เปลี่ยนแปลง |
| AI NOMAD | [04 — NOMAD](04-ai-nomad.md) | N01 การสร้างเหตุการณ์การจัดการสัมภาระ และ N02 การรับรู้สภาพแวดล้อมการเดินทางแบบคุ้มครอง privacy |
| AI Robot Car (เอกสารแผน SUV/รถยนต์) | [05 — Robot Car](05-ai-robot-car.md) | การรับรู้ road hazards และการแจ้งเตือนผู้ขับขี่ภายใต้สภาพอากาศ/ถนนที่ยาก |
| EasyRide AI Step-Through Scooter | [06 — Scooter](06-easyride-scooter.md) | การรับรู้ road hazards จากมุมมองผู้ขับขี่รถสองล้อ |

ชื่อ “AI Robot Car” และ “EasyRide” เป็นชื่อในเอกสารแผนเดิม ให้เชื่อมโยงกับผลิตภัณฑ์ปัจจุบัน PUI89 AI Global SUV และ AI Step-Through Scooter ตาม registry ล่าสุด ไม่ถือเป็นผลิตภัณฑ์เพิ่ม

### การควบคุมร่วม

- **Shared AI Core:** ทุก adapter ใช้สัญญา Observation, WorldState, ActionProposal, FailureReport และ Evidence Passport ที่ระบุเวอร์ชัน การเชื่อมต่อเพื่อวิจัยเป็นแบบ advisory และแผนนี้ไม่อนุญาต direct actuation
- **ความเป็นเจ้าของโมเดล PUI89:** เรียกว่า PUI89-owned ได้เมื่อมีหลักฐาน ownership, training contribution, data rights, code, weights, lineage, license และ evaluation ครบ การมีชื่อใน registry ไม่ได้แปลว่าเป็นเจ้าของ
- **ภาษาไทย:** จัดทำคำอธิบาย protocol คู่มือและเอกสารผู้เข้าร่วมภาษาไทย หากโมเดลรองรับภาษา ให้ทดสอบภาษาไทยแยกและรายงาน metrics แยก การแปลเอกสารไม่ใช่การ validate โมเดล
- **ข้อมูลทั่วโลก:** global เป็นเป้าหมายด้าน coverage ไม่ใช่ข้อกล่าวอ้าง ต้องรายงานประเทศ สถานที่ ฤดูกาล สภาพแวดล้อม มุมกล้อง และ strata ที่ขาดจริง ห้าม scrape หรือเผยแพร่ภาพโดยไม่มีสิทธิ์
- **ห้ามสร้างผลลัพธ์:** planned/not recorded ไม่เท่ากับศูนย์ สำเร็จ หรือไม่ผ่าน ห้ามกล่าวอ้าง performance, Q1 acceptance, novelty หรือ field safety หากไม่มีหลักฐานทำซ้ำได้
- **ทรัพยากร:** ให้ความสำคัญกับเครื่องมือ open-source ที่ตรวจ provenance ได้ ไม่ใช่แหล่งกำเนิด/ควบคุมจากจีน และมีน้ำหนักเบา; เริ่ม CPU-first ห้ามใช้ paid API/cloud GPU/subscription หรือค่าใช้จ่ายตามการใช้งาน และห้ามดาวน์โหลด/ติดตั้งเครื่องมือหรือโมเดลโดยไม่มีการอนุมัติ
- **ความปลอดภัย:** simulation, offline dataset และ physical test เป็นหลักฐานคนละประเภท การทดสอบจริงต้องมี risk assessment, supervision และ permission ที่เกี่ยวข้อง

### Research Gates

| Gate | หลักฐานที่ต้องมีเพื่อผ่าน |
|---|---|
| G0 Scope | คำถามวิจัย วัตถุประสงค์ ข้อยกเว้น และขอบเขตความเสี่ยงที่อนุมัติ |
| G1 Literature | กลยุทธ์ค้นหา evidence map ที่ลงวันที่ gap statement และความไม่แน่นอนด้าน novelty |
| G2 Protocol | การทบทวนโดยผู้เชี่ยวชาญ สมมติฐาน endpoints แผน power/precision และ analysis |
| G3 Data rights | asset manifest, license/permission, privacy/ethics และ permitted-use decision |
| G4 Dataset | dataset version, quality review, group IDs และ frozen split manifests |
| G5 Baseline | baseline ที่ทำซ้ำได้ environment ที่ pin version และ experiment record |
| G6 Evaluation | locked test, uncertainty intervals, subgroup/shift analysis และ failure cases |
| G7 Core/model | model card, provenance, weights hash, Thai/target-domain evaluation และ conformance |
| G8 Manuscript | paper สมบูรณ์ claims เชื่อม evidence และผ่าน independent technical/statistical review |
| G9 Submission | ตรวจ scope และ quartile ปัจจุบัน ณ วันส่ง พร้อมการอนุมัติจากผู้เขียนทุกคน |

การมีเอกสารไม่ทำให้ gate ผ่าน ต้องแนบและทบทวนหลักฐานที่กำหนดจริง

### Dashboard รายเดือน

บันทึก reporting month, gate, research question version, literature ที่คัดกรอง/รวม, lecturer feedback, data sources และประเทศที่ตรวจแล้ว, asset rights, annotation/quality, dataset version, split hashes, experiments, model revision, primary metric พร้อม confidence interval, robustness/failure, compute/hardware, Thai evaluation, blockers, next actions, evidence links, reviewer และวันที่ review

### สถานะพอร์ตโฟลิโอ (25 พฤศจิกายน 2026)

เอกสารเหล่านี้เป็น research specifications เท่านั้น การอนุมัติ protocol รายโครงการ, inventory ภาพที่ผ่านสิทธิ์, annotation ที่เสร็จ, frozen splits, measured experiments, validated PUI89-owned weights และ accepted manuscripts ยังไม่ได้รับการยืนยันจากการเปลี่ยนแปลงเอกสารนี้ ต้องอัปเดตจาก project records และหลักฐานที่ทำซ้ำได้เท่านั้น

### หมายเหตุการใช้ร่วมกับนโยบายล่าสุด

ข้อกำหนดเดิมในแผนบางไฟล์ที่ให้มนุษย์ทำ annotation, adjudication หรือ manual correction ไม่สอดคล้องกับนโยบาย PUI89 ปัจจุบันที่ห้าม human annotation และ pseudo-labels ให้ยึด Automatic Ground Truth จาก geometry, simulator states, physics, sensor measurements, metadata และ deterministic rules; สิ่งที่ไม่มีหลักฐานให้เป็น UNKNOWN แยก Synthetic GT ออกจาก Physical GT เสมอ รายละเอียด C01 รุ่นปัจจุบันต้องยึด Canonical Registry และ Automatic GT Standard ไม่ใช้ legacy maturity workflow
