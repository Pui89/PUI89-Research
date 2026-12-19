# AI HOME — Home Deterioration Monitoring Scope Review

**Date:** 2026-12-19  
**Topic authority:** Canonical registry dated 2026-12-19 on base branch  
**Current canonical topic:** H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Review type:** Preliminary web-based prior-art and scope screen  
**Decision:** PROPOSED ALTERNATIVE SCOPE / G1 HOLD — NOT A NOVELTY PASS  
**Q1 status:** HOLD / NOT STARTED

## 1. Requested direction

The product-level direction requested for AI HOME is to monitor residential deterioration, with particular attention to:

- cracks in walls, ceilings, floors and visible structural elements;
- dampness, moisture ingress and conditions associated with mould;
- vibration patterns that may provide context for changes in the building;
- longitudinal tracking, evidence quality and early warning.

This is a proposed product/research direction. It does not establish that PUI89 has implemented a system, acquired data, trained a model, tested a device or validated building-safety performance.

## 2. Important distinction: product scope versus research novelty

The broad idea of combining crack monitoring with temperature, humidity and vibration is already disclosed in close prior art. CN120521655A describes monitoring crack-width changes together with temperature, humidity and vibration, and calculating a combined crack-risk index. Therefore, simply combining these sensors or displaying a home deterioration dashboard cannot be claimed as novel.

Mould prediction from indoor temperature/humidity time series is also directly covered by WO2025131586A1. US20260022853A1 describes temperature/humidity-based mould-growth prediction and notification, with optional VOC sensing. A general AI HOME feature for predicting mould risk from humidity and temperature is consequently not a defensible novelty claim by itself.

## 3. Preliminary closest prior art

### Crack + environmental + vibration monitoring

**CN120521655A — Multi-mode IoT monitoring and early warning system for cracks in old building structures**  
https://patents.google.com/patent/CN120521655A/en

The disclosure and claims combine crack-width change with temperature, humidity and vibration data, use edge processing and calculate a comprehensive crack-risk index. This is a very close collision for a generic crack/environment/vibration fusion concept.

### Mould prediction from environmental time series

**WO2025131586A1 — Method for predicting mould growth and for determining its cause**  
https://patents.google.com/patent/WO2025131586A1/en

The claims describe temperature and relative-humidity time series, temporal/correlation features, duration above humidity thresholds, probability of visible mould growth and cause assessment. Generic time-series mould prediction from temperature and humidity is already disclosed.

**US20260022853A1 — System for predicting and detecting mold growth**  
https://patents.google.com/patent/US20260022853A1/en

The claims describe temperature/humidity sensing, mould-growth prediction algorithms, time-to-growth and risk notifications, with optional VOC sensing and multiple sensor units.

### General building/home health and multi-hazard monitoring

**US11414859B2 — Method and apparatus for monitoring a building**  
https://patents.google.com/patent/US11414859B2/en

Describes monitoring and evaluating building conditions including vibration, movement, deflection, settlement and other structural/environmental parameters.

**WO2025014883A1 — Accuracy enhancement with home monitoring and maintenance sensor systems**  
https://patents.google.com/patent/WO2025014883A1/en

Describes dwelling sensor nodes covering water, electrical, HVAC, temperature/humidity, indoor air quality, noise, vibration and tilt, with potential issue detection including mould growth and leaks.

**US12079880B2 — Systems and methods for monitoring building health**  
https://patents.google.com/patent/US12079880B2/en

Describes embedded building/home sensors including water, moisture, temperature and vibration sensors for detecting unexpected conditions and alerting occupants.

**CN122245049A — Building structure health monitoring and early warning system based on IoT**  
https://eureka.patsnap.com/patent/CN122245049A

Describes multiple building sensors including wall and air temperature/humidity and acceleration signals, with time-dependent degradation risk analysis.

**CN116011816B — Multi-disaster monitoring and early warning method and device for building structures**  
https://eureka.patsnap.com/patent/CN116011816B

Describes combined structural measurements including tilt, crack width, stress/strain and strong vibration, with cross-checking and early warning.

**KR103009220B1 — Integrated condensation and mold occurrence detection device and structural integrity diagnosis system**  
https://patents.google.com/patent/KR103009220B1/en

Describes indoor air temperature/humidity and surface temperature time series to diagnose condensation or mould occurrence, with a structural integrity management context.

## 4. Literature context

A 2026 review of building structural-health monitoring reports that AI crack recognition is a mature and active area, while vibration-based monitoring and other physical methods remain important for internal defects and safety-critical assessment. It emphasizes that AI should complement, not replace, physical inspection and engineering assessment.

Source: *Exploring Structural Health Monitoring of Buildings: State of the Art on Techniques and Future Directions*  
https://www.mdpi.com/2075-5309/16/1/154

A 2026 systematic review of sensor–AI integration in building structural-health monitoring describes image, vibration and other sensor-based defect detection, and stresses the need for physical interpretation, uncertainty management and independent validation.

Source: *A Systematic Review of Sensor–AI Integration in Structural Health Monitoring of Civil Buildings*  
https://www.mdpi.com/2075-5309/16/12/2299

These reviews reinforce that generic crack detection, vibration anomaly detection and sensor fusion are not sufficient novelty positions.

## 5. Candidate research reframing for further screening

**Provisional candidate title (not canonical):**  
**Longitudinal Residential Surface-Deterioration Tracking under Environmental and Vibration Confounders**

Potential research question:

> Can a system track spatially registered changes in visible building-surface defects over time, while separating apparent crack/mould-like changes caused by lighting, viewpoint, condensation, surface moisture, temperature cycles and vibration from persistent physical changes, and explicitly abstaining when evidence is insufficient?

Potentially testable subproblems:

1. **Change tracking:** distinguish a persistent change in a registered crack geometry from image-acquisition changes (lighting, camera pose, scale, occlusion and surface appearance).
2. **Environmental confounding:** quantify how temperature, humidity, surface moisture and condensation affect the observed appearance and measured crack geometry.
3. **Vibration context:** use vibration as contextual evidence, not as proof that a crack is active or structurally dangerous.
4. **Mould evidence boundary:** separate visible mould-like appearance from environmental mould-growth risk. Do not claim fungal species identification or confirmed mould presence without suitable physical/laboratory ground truth.
5. **Evidence-aware abstention:** output SUPPORTED CHANGE, NO SUPPORTED CHANGE or UNKNOWN, with missing-sensor and disagreement tests.
6. **Spatial/temporal reproducibility:** evaluate on held-out simulated buildings, surface materials, viewpoints, environmental cycles and defect trajectories.

This candidate is only a research question for additional screening. Its novelty is not established. Similar longitudinal inspection, sensor fusion, change detection and multi-hazard claims may exist in additional patents and papers not yet retrieved.

## 6. Ground-truth and zero-human-annotation feasibility

A synthetic-first experiment may generate deterministic ground truth for:

- crack geometry, width, length, position and controlled propagation in rendered scenes;
- camera pose, scale, lighting, occlusion and surface-material changes;
- simulated temperature/humidity cycles and surface-condensation states;
- prescribed vibration input and simulated structural response, if the physical model and assumptions are explicitly documented;
- sensor faults, timestamp offsets, dropout, bias and noise.

Important limitations:

- Synthetic mould texture or simulated environmental suitability is not ground truth that real fungal growth exists.
- A humidity-based risk estimate must not be labelled as confirmed mould.
- Synthetic crack progression is not evidence that the method detects real structural damage.
- Structural safety, load-bearing capacity and repair urgency require qualified engineering inspection and appropriate physical evidence.

No human annotation, manual correction or AI-generated pseudo-labels are permitted under the current PUI89 labelling policy. Unsupported or unobservable states must be labelled UNKNOWN. Keep synthetic ground truth separate from any future physical ground truth.

## 7. Preliminary collision assessment

| Element | Preliminary assessment | Reason |
|---|---|---|
| Image-based crack detection | HIGH COLLISION | Mature literature and patent landscape |
| Crack width + temperature + humidity + vibration fusion | VERY HIGH COLLISION | Directly disclosed in CN120521655A |
| Mould risk from temperature/humidity time series | VERY HIGH COLLISION | Directly disclosed in WO2025131586A1 and US20260022853A1 |
| Generic home sensor network for mould/leak/vibration | HIGH COLLISION | WO2025014883A1 and US12079880B2 |
| Multi-hazard crack/vibration monitoring | HIGH COLLISION | CN116011816B and other structural monitoring disclosures |
| Spatially registered longitudinal change tracking robust to environmental/acquisition confounders, with explicit evidence abstention | UNRESOLVED | Candidate differentiation only; requires claim-level search and full-text comparison |
| Synthetic benchmark with deterministic geometry, environmental confounders and fault/UNKNOWN evaluation | UNRESOLVED | Possible experimental contribution, but not yet established as novel |

## 8. Required work before a novelty decision

1. Retrieve and review the full claims, description, drawings, family members, priority dates and legal status for the closest patent records.
2. Build claim charts for CN120521655A, WO2025131586A1, US20260022853A1, WO2025014883A1, US12079880B2, US11414859B2, CN116011816B and KR103009220B1.
3. Search additional patent families and academic work on longitudinal crack-width measurement, image registration, crack progression, mould/condensation detection, surface moisture, vibration context and uncertainty-aware change detection.
4. Compare exact task, input modalities, spatial registration, temporal model, ground truth, confounders, abstention logic and evaluation splits.
5. Define a falsifiable hypothesis and baselines only after the closest-work comparison.
6. Obtain legal review before making any patentability or freedom-to-operate claim.

## 9. Governance decision

- Existing canonical H02 title and scope: **UNCHANGED**.
- Proposed home-deterioration direction: **DOCUMENTED / PROPOSED**.
- Preliminary collision level for broad integrated concept: **HIGH / HOLD**.
- Candidate reframing: **NOT YET SCREENED TO COMPLETION**.
- Novelty claim allowed: **NO**.
- Q1 paper: **HOLD / NOT STARTED**.
- Implementation, training, testing, independent validation and physical validation: **NOT STARTED / NOT EVIDENCED**.
- This review is not a systematic review, legal opinion, patentability opinion or freedom-to-operate assessment.

## 10. Decision rule

Do not replace H02 in the canonical registry and do not start a Q1 manuscript unless the candidate reframing survives a documented claim-level and literature-level novelty review. If it does not, reject or redesign the candidate rather than proceeding with a weak novelty claim.
