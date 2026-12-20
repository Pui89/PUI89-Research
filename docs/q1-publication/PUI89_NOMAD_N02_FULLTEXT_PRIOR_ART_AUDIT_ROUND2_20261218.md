# PUI89 AI NOMAD N02 — Full-Text Prior-Art Audit Round 2 (2026-12-18)

**Canonical topic:** N02 — Privacy-Preserving Context-Aware Travel Environment Perception  
**Audit status:** PARTIAL FULL-TEXT AUDIT — NOT A SYSTEMATIC REVIEW  
**Novelty gate:** HOLD — NO NOVEL CONTRIBUTION ESTABLISHED  
**Decision:** Do not claim Q1 novelty or freeze the current proposed method as novel. Continue only with a sharply differentiated research question after completing the remaining primary-paper audit.

## 1. Executive finding

The current N02 protocol combines several established ideas: wearable/backpack proximity warning, omnidirectional wearable hazard perception, privacy-preserving multimodal risk analysis, degradation-aware sensor fusion, sensor-validity assessment, uncertainty calibration, evidence sufficiency, and conservative deferral.

The most important direct overlaps found in this round are:

1. A 2026 peer-reviewed study on a wearable 360-degree camera for personalized proximity warning at construction sites. Its abstract describes omnidirectional wearable hazard monitoring, object detection, depth estimation, personalized warnings, and field tests. This directly challenges any novelty claim based only on wearable 360-degree perception or wearer-relative proximity warning. Full text was not available in the retrieved source during this audit.
2. A 2022 peer-reviewed backpack-based wearable proximity detection system using an IR proximity sensor, LED warning and vibration notification for objects/people approaching from behind. It directly establishes backpack-form-factor proximity warning and directional tactile/visual notification as prior art.
3. A 2026 full-text hazard-detection study that evaluates learned audio-visual fusion under physically captured sensor degradation, including noise, low light and occlusion, with embedded deployment. This directly overlaps degradation-aware multimodal hazard detection and physical degradation evaluation.
4. A 2026 full-text autonomous sensing paper that explicitly combines sensor faults, evidence sufficiency, calibrated risk, counterfactual sensor restoration, and accept/request/handoff safety gating. This strongly overlaps the proposed N02 evidence-validity and abstention concept, although its evaluated tasks are activity recognition and wind-turbine monitoring rather than wearer-relative spatial hazard perception.
5. A 2026 PRISMA systematic review of 65 primary studies covering sensor health, uncertainty-aware fusion, graceful degradation and common-cause failures. It explicitly states that sensor health, task confidence and residual observability are distinct, and recommends dependency analysis across shared power, clocks, mounts, compute and environment. These concepts cannot be claimed as novel in N02.

Therefore, the broad novelty propositions in the N02 v0.1 protocol are not defensible as written. A narrower spatial/coverage contribution may remain researchable, but it is only a hypothesis and has not passed the novelty gate.

## 2. Primary-paper evidence matrix

### P1 — Wearable 360-degree proximity warning (2026)

**Yoo, Hwang, Seo and Choi, “Feasibility of a Wearable 360° Camera for Personalized Proximity Warning on Construction Sites,” Journal of Construction Engineering and Management, 2026.** DOI: https://doi.org/10.1061/JCEMD4.COENG-17958

- Evidence retrieved: publisher/institutional research record and abstract; full text not retrieved.
- Problem: struck-by hazards and limited situational awareness at construction sites.
- Form factor: neckband-style wearable 360-degree camera.
- Inputs/method: 360-degree camera, motion-blur detection, distortion correction, object detection and depth estimation.
- Output: personalized proximity warnings for hazardous equipment.
- Evaluation: field tests at actual construction sites; abstract reports F1 = 0.81.
- Direct overlap: wearable omnidirectional environmental perception, object proximity/hazard detection and wearer-specific warning.
- Not established from available abstract: privacy shutter/camera-off mode, per-sector evidence sufficiency, sensor health states, correlated sensor failures, UNKNOWN semantics, luggage-specific events.
- Audit limitation: full methods, dataset, baselines, metrics, failure analysis and limitations still require full-text review.

**Implication:** “360-degree wearable camera + object/depth detection + personalized hazard warning” is not a novel N02 claim.

### P2 — Backpack-based wearable proximity detection (2022)

**Shin et al., “Development of a Backpack-Based Wearable Proximity Detection System,” Fashion & Textile Research Journal, 24(5), 647–654 (2022).** DOI: https://doi.org/10.5805/SFTI.2022.24.5.647

- Evidence retrieved: accessible article record and indexed article/PDF text.
- Problem: alerting a wearer to people or objects approaching from behind.
- Form factor: backpack.
- Inputs/method: IR proximity sensor, microcontroller, distance filtering and thresholding.
- Outputs: LEDs and vibration motors; the article describes a 45 cm trigger threshold.
- Direct overlap: backpack proximity detection, rear-approach detection, wearer notification through visual and tactile outputs.
- Not established in this work: learned multimodal perception, 360-degree coverage, sensor-health-conditioned risk, correlated faults, privacy camera modes, or calibrated abstention.

**Implication:** Backpack form factor, rear-approach detection, proximity thresholds, LED alerts and vibration alerts cannot be claimed as novel.

### P3 — Multi-sensor backpack obstacle assistance (2023)

**“Visible Light Communications-Based Assistance System for the Blind and Visually Impaired: Design, Implementation, and Intensive Experimental Evaluation in a Real-Life Situation,” Sensors, 2023.** https://www.mdpi.com/1424-8220/23/23/9406

- Evidence retrieved: indexed full-text passages from the publisher page.
- Form factor: smart backpack.
- Inputs: four obstacle-detection modules distributed on the backpack, each combining PIR and ultrasonic sensing.
- Geometry: four 60-degree modules, reported combined coverage of 240 degrees, with 90 cm range.
- Outputs: four vibration motors mapped to directional obstacle sensors; vibration patterns vary with distance.
- Direct overlap: multi-direction backpack sensing, sector-to-haptic mapping, proximity bands and wearer-facing directional feedback.
- Not established in retrieved passages: 360-degree coverage, privacy-preserving AI, correlated sensor-health estimation or evidence sufficiency.

**Implication:** Sector-based backpack sensing and directional haptic feedback are already established. N02 must not present sectorization alone as a contribution.

### P4 — Degradation-aware multimodal hazard detection (2026)

**Heng, Teo and Kok, “IoT-Based Hazard Detection Utilizing Degradation-Aware Learned Multimodal Fusion,” Sensors 26(23), 7472 (26 November 2026).** DOI: https://doi.org/10.3390/s26237472

- Evidence retrieved: publisher full text, including methods, benchmark, results, discussion and data availability.
- Problem: hazard detection under degraded sensing on low-cost embedded hardware.
- Inputs: camera imagery and microphone audio; two modality-specific branches and learned fusion.
- Synthetic and physical evaluation: software corruptions followed by a physically captured benchmark with real noise, low light and occlusion.
- Hardware: Zynq-7020 ARM processor and USB camera/microphone.
- Evaluation: 640 physical trials in eight conditions; compared visual-only, audio-only, fixed late fusion and learned fusion; reports missed hazards and embedded latency.
- Results include substantial condition-dependent behavior; the authors explicitly caution that the work is a laboratory proof of concept, not safety validation.
- Data availability: audio benchmark, per-trial results, trained models and evaluation code are linked by the article; camera frames are withheld for third-party copyright reasons and some audio trials are excluded due unclear source licensing.
- Direct overlap: multimodal hazard fusion, degraded modalities, physical degradation tests, embedded deployment and robustness evaluation.
- Not established in this study: wearer-relative spatial sectors, backpack form factor, camera hardware privacy shutter, per-sector coverage sufficiency or the N02-specific output semantics.

**Implication:** Generic degradation-aware multimodal hazard fusion and physical degradation benchmarking are not novel. The article also reinforces the need to audit data rights at the file/source level rather than assume every benchmark component is reusable.

### P5 — Uncertainty-guided sensor selection and safety-gated recognition (2026)

**Guo et al., “Uncertainty-Guided Counterfactual Sensor Selection and Safety-Gated Recognition for Autonomous Sensing Agents in IoT Systems,” arXiv:2610.35344 (26 October 2026), listed in the retrieved PDF as an IEEE Internet of Things Journal publication.** https://borowiecki.dev/pdf/2610.35344

- Evidence retrieved: accessible 771-line full-text PDF.
- Problem: multichannel evidence becomes incomplete or unreliable under sensor faults and communication loss.
- Method: Physics-Guided Invariant-Kinematic Fusion; calibrated risk; counterfactual evaluation of sensor restoration; cost-sensitive action selection.
- Output/action: accept a recognition result, request/reacquire a sensor, or hand off/withhold automated output.
- Evaluation: Logistic Activity Recognition Challenge and an auxiliary wind-turbine study; includes predefined degradation conditions and held-out subjects.
- Direct overlap: sensor faults, evidence sufficiency, calibrated uncertainty, conservative deferral/handoff and explicit sensor-validity-related decision logic.
- Not established in this study: wearer-relative spatial sectors, backpack sensing, camera privacy shutter, spatial coverage maps or 360-degree environmental hazard estimation.

**Implication:** Evidence sufficiency, calibrated risk and abstention/handoff under sensor degradation cannot be claimed as novel by themselves. A distinct spatial task and a clearly new method would be required.

### P6 — Privacy-preserving distributed multimodal risk detection (2026)

**Zhu et al., “A Privacy-Preserving Artificial Intelligence-Driven Sensing System for Distributed Multimodal Risk Detection,” Sensors 26(9), 2864 (3 May 2026).** DOI: https://doi.org/10.3390/s26092864

- Evidence retrieved: publisher full text and abstract/method overview.
- Method: federated multimodal security perception, Non-IID adaptive fusion and LLM-driven semantic enhancement.
- Inputs described: user behavior, device state, environmental context and transaction behavior.
- Direct overlap at the broad level: privacy-preserving multimodal risk perception and semantic risk reasoning.
- Important limitation: the application is distributed security/behavioral risk analysis, not a wearable spatial hazard system. The article's data are available on request, not as an immediately reusable open dataset.
- Data/model use is not approved by this audit. Literature may be cited as prior art, but China-origin/control exclusions for models, weights, compute, hardware, platforms and infrastructure remain in force.

**Implication:** Broad phrases such as “privacy-preserving multimodal risk detection” or “AI-based contextual risk reasoning” are too generic to establish N02 novelty.

### P7 — Sensor architecture and graceful-degradation systematic review (2026)

**Patrik, “From Modality Performance to Graceful Degradation: A PRISMA 2020 Systematic Review of Sensor Architectures for Autonomous Vehicles,” PubMed Central full text (2026).** https://pmc.ncbi.nlm.nih.gov/articles/PMC13517109/

- Evidence retrieved: accessible full text. The review reports 65 peer-reviewed primary studies from 2,143 identified records, with 273 full texts assessed.
- Core distinctions: sensor health, task confidence and residual observability are different quantities.
- Failure coverage: partial and full blockage, timing, calibration, environmental degradation, correlated faults and common-cause dependencies.
- System dependencies: shared power, compute, clock, network, mount, calibration and environment can defeat apparent sensor redundancy.
- Direct overlap: independent sensor-health assessment, uncertainty preservation, common-cause failure analysis and graceful degradation.
- Limitation: it is a review/synthesis and proposed architecture, not a validation of every recommended architecture.

**Implication:** N02 cannot claim the general distinction between sensor health and task confidence, common-cause fault awareness, or graceful degradation as new. A novel, quantitatively evaluated spatial formulation would have to be shown.

## 3. Claim-to-prior-art matrix

| Proposed N02 claim | Closest evidence | Audit result |
|---|---|---|
| Wearable 360-degree hazard perception | P1 | DIRECT OVERLAP; full text pending |
| Backpack proximity warning | P2 | DIRECT OVERLAP |
| Directional/sector sensing and haptic alerts | P2, P3 | DIRECT OVERLAP |
| Multimodal hazard fusion | P4 | DIRECT OVERLAP |
| Robustness under physical sensor degradation | P4 | DIRECT OVERLAP |
| Sensor-health-aware fusion | P4, P5, P7 | DIRECT / STRONG OVERLAP |
| Evidence sufficiency and conservative deferral | P5, P7 | STRONG OVERLAP |
| Common-cause sensor failures | P7 | ESTABLISHED REVIEWED CONCEPT |
| Privacy-preserving multimodal risk analysis | P6 | BROAD OVERLAP; different domain |
| Camera hardware-off/privacy-shutter operation with quantified residual spatial coverage | No direct equivalent established in this limited search | POSSIBLE GAP — UNVERIFIED |
| Wearer-relative sector-level observability maps with deterministic geometry-derived coverage truth during physical camera-off operation | P1/P3 are adjacent; no direct equivalent established in this limited search | POSSIBLE GAP — UNVERIFIED |

## 4. Novelty decision

**G1 — NOVELTY: HOLD. No PASS.**

The current N02 v0.1 contribution is not sufficiently distinct as written. The combination of sector-level outputs, sensor validity, evidence sufficiency, UNKNOWN/abstention, camera-off mode and correlated faults is not automatically novel merely because it is assembled for a smart backpack.

The two possible gaps in the final rows of the matrix are research hypotheses only. The search was bounded, and P1 full text remains unaudited. Absence of a direct match in this search is not proof of novelty.

### Recommended scope revision for investigation (not yet approved)

Investigate a narrower question:

> How should a wearable travel device quantify direction-specific residual spatial observability and uncertainty when a physical camera privacy shutter is engaged, using only independently characterized non-camera sensing channels?

Potential research contribution, only if prior art permits:
- a formal sector-wise observability/coverage representation, distinct from object detection confidence;
- deterministic geometry-derived ground truth for sensor field-of-view, blind sectors, occlusion and camera-off state;
- an explicit relationship between residual coverage, sensor validity and whether a sector can support a hazard/no-hazard decision;
- evaluation of the observability map itself (coverage error, blind-sector detection, false observability claims, recovery after camera restoration), not only downstream classification accuracy.

This is not yet a new method. It may still be an obvious engineering combination or already covered by work not yet retrieved. A further full-text audit is mandatory.

## 5. Required next audit actions

1. Obtain and inspect the full text of P1 (2026 wearable 360-degree camera proximity warning).
2. Inspect full text and references of P3 and search for later work citing it.
3. Search primary papers specifically for camera privacy shutters, physical camera-off sensing, spatial observability maps, sensor field-of-view coverage estimation and camera-free wearable environmental perception.
4. Trace the closest references cited by P1, P4, P5 and P7; inspect primary papers rather than relying on reviews.
5. Build a complete claim-to-equation/algorithm comparison before revising the research question.
6. If no defensible distinction remains, reject or redirect N02's proposed first-paper direction rather than manufacture novelty.

## 6. Evidence and implementation status

- Literature records and full texts inspected: **PARTIAL ROUND-2 AUDIT**.
- P1 full text: **NOT YET INSPECTED**.
- Systematic search protocol, databases, query logs and inclusion/exclusion flow: **NOT COMPLETED**.
- N02 novelty: **HOLD / NOT ESTABLISHED**.
- N02 algorithm: **NOT IMPLEMENTED**.
- Dataset rights approval/acquisition: **NOT APPROVED / NOT ACQUIRED**.
- Simulator and experiments: **NOT IMPLEMENTED / NOT RUN**.
- Q1 readiness: **NOT READY**.

This document records literature evidence and a conservative decision. It does not claim a systematic review, exhaustive prior-art search, implementation, experiment, or validated novelty.
