# PUI89 Coconut Synthetic-Only Research Portfolio

**Public research workspace | Expanded manuscript protocols | 30 December 2026**

This workstream contains three coordinated manuscripts under the Founder-approved scope amendment. It preserves the canonical six-product / twelve-topic portfolio: C01 anchors Paper 01; C02 anchors Paper 02 and subordinate C02-R reachability and C02-S safety/recovery studies. C02-R and C02-S are work packages, not additional topic IDs.

## Founder-approved scope and governance
- [Scope amendment and boundaries](FOUNDER_APPROVED_SCOPE_AMENDMENT_20261230.md)
- [Canonical 12-topic registry](../../../docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)
- [Canonical research protocols](../../../docs/q1-publication/PUI89_12_TOPIC_RESEARCH_PROTOCOLS_20261216.md)

## Three manuscripts

### Paper 01 — Coconut external appearance classification (C01)
- Thai: การจำแนกลักษณะปรากฏภายนอกของผลมะพร้าวด้วยภาพสังเคราะห์และการสร้างข้อมูลอ้างอิงความจริงจากแบบจำลองอย่างเป็นระบบ
- English: Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels
- [Expanded manuscript](paper-01-external-appearance/MANUSCRIPT_DRAFT.md)

### Paper 02 — Coconut-bunch 3D localization and robotic reachability (C02 + C02-R)
- Thai: การสร้างข้อมูลอ้างอิงสามมิติสำหรับการระบุตำแหน่งทะลายมะพร้าวและการประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว
- English: Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment
- [Expanded manuscript](paper-02-3d-localization-reachability/MANUSCRIPT_DRAFT.md)

### Paper 03 — Safety-aware robotic harvesting and fault recovery (C02-S)
- Thai: การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสวนมะพร้าวจำลอง
- English: Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments
- [Expanded manuscript](paper-03-safety-fault-recovery/MANUSCRIPT_DRAFT.md)

## Shared research-integrity rules
- Synthetic-only experimental core. Every generated sample must link to scene state and rendering configuration.
- Ground truth comes from deterministic geometry, transforms, physics/rules and traceable metadata—not image appearance alone.
- No human annotation, manual label correction or pseudo-labeling in the proposed core method.
- Record stable IDs, generator/simulator versions, seeds, coordinate frames, label/rule versions, configuration hashes and SHA-256.
- Split by independent scene/tree/orchard configuration or generation seed to prevent near-duplicate leakage.
- Review rights and provenance for every asset and dependency. Exclude China-origin models, weights, compute/cloud, hardware, sensors and platform dependencies.
- Never invent equipment/software usage, literature citations, experimental results, figures or statistical outcomes.

## Current evidence status
All three files are expanded manuscript protocols/drafts. Literature reviews, novelty clearance, generator/robot/safety implementation, controlled experiments, statistical analysis, independent validation, author declarations and journal-specific formatting remain open. The Results sections are intentionally marked NOT RUN / NOT AVAILABLE. No field trial, physical validation, safety certification, journal submission, acceptance or publication is claimed.
