# Wave 45A — Primary-Source Rights Verification Sprint

**Date:** 9 December 2026  
**Parent:** Wave 45 / Draft PR #40  
**Status:** Source-level desk review only. No dataset download, licence acceptance, ingestion or training.

## Executive result

This sprint checked canonical publisher pages and licence text for selected high-priority leads. It improves the evidence record but does **not** approve any data for PUI89 training. All candidates remain HOLD until PUI89's asset-level, commercial-use, non-China provenance/control, privacy and intended-use gates are satisfied.

| Candidate | Primary-source evidence found | PUI89 disposition now | Why it remains blocked |
|---|---|---|---|
| NVIDIA PhysicalAI Autonomous Vehicles | Official Hugging Face dataset card describes 1,700 hours, 25 countries, 2,500+ cities and camera/LiDAR/radar coverage. The dataset is gated and requires acceptance of NVIDIA's AV Dataset License Agreement. | HOLD — conditional SUV research lead only | Agreement limits use to internal development of autonomous vehicles/automated driving assistance systems using NVIDIA technology; prohibits surveillance/public-authority traffic enforcement and identification/profiling/biometric use; includes confidentiality restrictions. PUI89 must not accept terms or download until the Founder reviews whether the restrictions fit the intended research/product architecture. Geography is broad but individual capture-origin/control still needs evidence. |
| Zenseact Open Dataset (ZOD) | Official licence page says the dataset is owned by Zenseact AB and licensed CC BY-SA; notice must accompany public use/distribution/display; the dataset is not intended for military use. Official dataset page describes 100k curated frames, 1,473 sequences and 29 drives across 14 European countries. | HOLD — strongest current SUV/Shared AI Core rights lead, not yet approved | CC BY-SA obligations need legal/product-distribution review; confirm the exact downloaded release, dataset subset and country/provenance metadata; privacy and use restrictions remain applicable. |
| Motorcycle Helmet Use Dataset (Mendeley Data, DOI 10.17632/bmy35m25pw.1) | Publisher record describes 32 motorcycle-driver videos captured at the Autonomous University of Zacatecas in Mexico and displays CC BY 4.0. | HOLD — high-priority Scooter candidate | Verify downloadable archive contents, creator authority/releases for participants and any incidental third-party rights; confirm the licence covers all included video/annotations and commercial ML use. |
| BDRS2025 Road Surface Image and Video Dataset (Mendeley Data, DOI 10.17632/n6cvjnx3b6.1) | Publisher record describes 2,685 smartphone images and 147 supplementary videos from Bangladesh, with pothole/crack/speed-breaker/zebra-crossing/manhole categories; displays CC BY 4.0. | HOLD — high-priority SUV/Scooter candidate | Verify actual archive and annotation files, contributor authority, all video/image rights and whether the licence covers every component; perform privacy review and verify exact source/version. |
| Open X-Embodiment | Official repository states software is Apache 2.0 and all other repository materials CC BY 4.0; it links a spreadsheet listing component datasets and metadata. | HOLD — component-by-component only | The top-level repository notice does not eliminate the need to inspect each contributed dataset's source, licence, origin/control, privacy and intended-use constraints. No blanket training approval. |
| RawRipe | Public repository reports 1,630 real fruit images, including 72 raw and 78 ripe coconut images; its repository has a CC BY 4.0 licence and points to the IEEE paper as the original dataset source. The README warns the repository contains structure/scripts and the original dataset must be obtained through the original source. | HOLD — limited Coconut pipeline candidate | Confirm the original IEEE dataset access/rights, not just the GitHub scripts licence. Sample count and labels do not cover PUI89's four orchard bunch maturity classes; not suitable as sole training/validation data. |
| DROID | Secondary institutional dataset catalogue reports 76k trajectories/~350 hours and CC BY 4.0. | HOLD — not promoted to PASS | Obtain the canonical dataset owner's exact release/licence and data provenance statement. A secondary catalogue is not sufficient to clear rights or origin/control. |

## Fast-track action queue

1. **Priority 1 — ZOD:** capture and review exact CC BY-SA 4.0 obligations and official access requirements. If compliant, request/obtain the smallest lawful sample only after Founder approval.
2. **Priority 2 — BDRS2025:** review the Mendeley record and archive file list; prepare a manifest and privacy/rights checklist. Do not download until approved.
3. **Priority 3 — Motorcycle Helmet Use:** same process; prioritise Scooter road-user safety and video annotation feasibility.
4. **Priority 4 — Open X-Embodiment:** use the official spreadsheet to split the aggregate into individual contributed datasets and screen each one independently.
5. **Priority 5 — RawRipe:** establish whether the original image archive is actually available under the stated licence; keep it limited to pipeline smoke tests unless orchard-domain suitability is demonstrated.
6. **Priority 6 — NVIDIA PhysicalAI:** Founder/legal review of the dataset agreement before any acceptance or download. Do not use for HOME, NOMAD, Sentinel or non-AV product work unless the licence expressly permits it.

## Download / training decision

**No download is authorised by this sprint.** This is deliberate: Mendeley download buttons and public GitHub repositories do not substitute for Founder approval and PUI89's provenance/privacy review. NVIDIA is gated by a legal agreement and must not be accepted on the user's behalf.

No training, test, validation or evaluation run occurred. No GitHub Actions, paid service, cloud GPU, purchase, outreach, merge or deployment was performed. Main branch remains unchanged.

## Source evidence

- NVIDIA dataset card: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- NVIDIA AV Dataset License Agreement: https://assets.ngc.nvidia.com/products/api-catalog/legal/NVIDIA_Autonomous_Vehicle_Dataset_License_Agreement.pdf
- ZOD licence: https://zod.zenseact.com/license/
- ZOD dataset overview: https://zod.zenseact.com/
- Motorcycle helmet dataset: https://data.mendeley.com/datasets/bmy35m25pw/1
- BDRS2025 dataset: https://data.mendeley.com/datasets/n6cvjnx3b6/1
- Open X-Embodiment: https://github.com/google-deepmind/open_x_embodiment
- RawRipe: https://github.com/ai-agriculture-circuits-and-systems/RawRipe
- DROID institutional catalogue (secondary evidence only): https://docs.rcac.purdue.edu/datasets/ai/droid/

---
PUI89 — source verification, not training approval.
