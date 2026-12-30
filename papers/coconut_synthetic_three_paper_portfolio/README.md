# PUI89 Coconut Synthetic-Only Research Portfolio

**Public research workspace | Work in progress | 2026-12-30**

This folder separates three coconut research studies built around synthetic orchard environments and simulator-grounded automatic reference data.

## Paper 01 — Coconut external appearance classification
- Thai: การจำแนกลักษณะปรากฏภายนอกของผลมะพร้าวด้วยภาพสังเคราะห์และการสร้างข้อมูลอ้างอิงความจริงจากแบบจำลองอย่างเป็นระบบ
- English: Synthetic-Image-Based Classification of Coconut External Appearance with Deterministic Simulator-Grounded Labels
- [Manuscript draft](paper-01-external-appearance/MANUSCRIPT_DRAFT.md)

## Paper 02 — Coconut-bunch 3D localization and reachability
- Thai: การสร้างข้อมูลอ้างอิงสามมิติสำหรับการระบุตำแหน่งทะลายมะพร้าวและการประเมินความสามารถในการเข้าถึงของหุ่นยนต์เก็บเกี่ยว
- English: Deterministic 3D Ground-Truth Generation for Coconut-Bunch Localization and Robotic Harvest Reachability Assessment
- [Manuscript draft](paper-02-3d-localization-reachability/MANUSCRIPT_DRAFT.md)

## Paper 03 — Safety-aware robotic harvesting and fault recovery
- Thai: การวางแผนการเก็บเกี่ยวมะพร้าวด้วยหุ่นยนต์โดยคำนึงถึงความปลอดภัยและการฟื้นคืนการทำงานในสวนมะพร้าวจำลอง
- English: Safety-Aware Robotic Coconut Harvest Planning and Fault Recovery in Synthetic Orchard Environments
- [Manuscript draft](paper-03-safety-fault-recovery/MANUSCRIPT_DRAFT.md)

## Shared research-integrity rules
- Synthetic-only experimental core. Every generated image must be linked to a documented scene state and rendering configuration.
- Ground truth must come from simulator state, known geometry, coordinate transforms, deterministic physics/rules, and traceable metadata—not visual appearance alone.
- No human annotation, manual label correction, or pseudo-labeling in the proposed core method.
- Record stable sample/scene IDs, generator version, random seed, coordinate frame, label-generation version, and SHA-256 digests.
- Split data by scene/tree/orchard configuration or generation seed to prevent near-duplicate leakage.
- Review licenses, provenance, and origin of every software, model, asset, and dependency. PUI89 excludes China-origin models, weights, compute/cloud, hardware, sensors, and platform dependencies.
- No field trial, physical robot validation, completed benchmark, statistically supported result, journal submission, acceptance, or publication is claimed.

## Status and next gates
These are public manuscript drafts, not submission-ready full papers. Literature appraisal, implementation, controlled experiments, statistical analysis, independent validation, authorship/affiliation permissions, and final author review remain required before journal submission. Results must not be fabricated or selectively omitted.
