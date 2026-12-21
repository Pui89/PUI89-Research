# PUI89 Section 1 — New Signal Intake & 12-Topic Impact Assessment

**Date:** 21 December 2026  
**Branch:** `research/section1-signal-intake-impact-review-20261221`  
**Base:** `main` at `d96c2809602bb07d96d2ed24b2d48e723727af69`  
**Status:** IMPLEMENTED — intake assessment only; all proposed modality changes remain PROPOSED / HOLD pending experiments and Founder approval.  
**Scope:** Assess whether candidate signal families previously explored in Section 2 should be evaluated inside the existing Section 1 portfolio of 12 topics across six products.  
**Non-goal:** This document does not rename, move, merge, add, or approve any canonical topic; does not authorize hardware purchases; and does not claim novelty, sensor feasibility, Q1 readiness, or physical validation.

## 1. Executive decision

Section 1 should remain **6 products × 12 topics** during this review. New modalities are candidates to test against the existing research questions, not automatic additions to every product.

### Intake disposition

| Candidate signal family | Intake decision | Rationale |
|---|---|---|
| FMCW / mmWave radar | PRIORITY EVALUATION | Strong potential for range, obstacle and water-surface observations; radar-related synthetic scalar channels already appear in V01 and V02 profiles, but are not calibrated radar measurements. |
| UWB ranging / channel impulse response | EVALUATE SELECTIVELY | Potential for independent ranging or instrumented-tag localization; use only where the topic's estimand genuinely requires it. |
| Wi-Fi CSI | PRIORITY EVALUATION for H01 | Directly relevant to identity-free occupancy research; privacy leakage, room/layout shift and multipath confounding must be tested. |
| BLE Channel Sounding | DEFER / COMPARATOR | Ranging candidate, but likely overlaps the H01/UWB question; retain only if it provides a measurable distinct advantage. |
| RFID / NFC | EVALUATE SELECTIVELY for N01 | Supports events involving explicitly tagged luggage/items; does not detect arbitrary untagged contents or establish handling impact by itself. |
| Capacitive sensing | PRIORITY EVALUATION for H02 | Plausible direct water-presence/level response; needs controlled geometry, material and moisture confound tests. |
| Inductive / eddy-current | CONDITIONAL EVALUATION for S02 | Could provide an independent metallic-component condition channel; it does not directly measure terrain-induced vibration or robot stability. |
| Microwave dielectric sensing | CONDITIONAL EVALUATION for H02 | May measure dielectric/moisture response; requires a tightly defined measurand and independent reference instrument. Not a substitute for N02 thermal sensing. |
| THz spectroscopy | DEFER — SPECIALIST RESEARCH | High system cost/complexity and no sufficiently defined Section 1 measurand at this stage. |
| GPR | DEFER — SPECIALIST RESEARCH | Subsurface interface/depth is a different task from surface traversability; do not silently expand S01 into subsurface mapping. |

**Important correction:** a different sensor name does not establish a new scientific contribution. Each accepted modality must demonstrate a measurable benefit against a strong baseline and a defensible independent ground-truth route.

## 2. Existing repository sensor-profile inspection

The current `main` includes a topic-specific synthetic sensor profile implementation in `src/pui89_core/multimodal_synthetic.py`. The profiles are explicitly synthetic and uncalibrated.

Observed current channels include:

- **C01:** RGB mean, surface hue, surface reflectance.
- **C02:** left/right camera coordinates, depth, disparity.
- **S01:** IMU vertical acceleration, foot-contact count, terrain slope.
- **S02:** IMU acceleration, foot contacts, terrain slope, chassis acceleration, motor current.
- **H01:** PIR motion, thermal-presence proxy, door contact.
- **H02:** water-leak state, smoke proxy, temperature, current, humidity.
- **N01:** IMU acceleration, angular speed, contact impulse.
- **N02:** temperature, fan RPM, fan power, battery state.
- **V01:** camera range, radar range, wheel speed, water depth.
- **V02:** camera risk, radar risk, IMU yaw, wheel speed, timestamp age.
- **M01:** water depth, water current, visibility, edge clearance.
- **M02:** IMU yaw, wheel speed, steering, friction estimate.

The presence of `radar_range` / `radar_risk` in V01/V02 is a **synthetic channel declaration only**. It does not prove that an FMCW/mmWave waveform, antenna, range-Doppler processing, clutter, multipath, interference, calibration, or physical radar has been implemented or tested.

The current synthetic generator's stated evidence boundary remains: procedural artifacts only; sensor profiles are deterministic equation proxies; calibration NOT PERFORMED; training NOT PERFORMED; physical validation NOT PERFORMED; simulator fidelity NOT VALIDATED. Do not upgrade these statuses.

## 3. Twelve-topic impact matrix

Decision vocabulary:
- **EVALUATE:** a controlled experiment is justified; no adoption approval implied.
- **CONDITIONAL:** investigate only after the measurand and independent GT are made precise.
- **HOLD / NO INTAKE:** current research question does not justify the modality.
- **KEEP:** preserve current topic scope unless evidence demonstrates a necessary revision.

| Topic | Existing research question | New signal(s) to intake-test | Proposed experiment / baseline | Independent automatic GT | Preliminary disposition |
|---|---|---|---|---|---|
| C01 | Four observable coconut external-appearance groups under visual variation | Microwave dielectric / THz only as separate material-study candidates | Test whether a measurable dielectric/spectroscopic property adds information beyond visual appearance; do not relabel appearance groups as biological maturity | Known synthetic material parameters; for physical checks, independently measured specimen property and traceable reference | KEEP visual scope; HOLD new signals. No internal quality, cultivar or maturity inference. |
| C02 | Occlusion-aware 3D coconut localization and geometric reconstruction | FMCW/mmWave radar as optional range comparator; UWB only if a separately instrumented target is in scope | Compare camera geometry/RGB-D against radar range under occlusion, range and multipath; evaluate complementarity and failure cases | Known 3D target pose/mesh and surveyed reference coordinates; independent range reference for physical test | EVALUATE radar comparator; UWB HOLD. Do not claim radar resolves optical occlusion without evidence. |
| S01 | Robot-conditioned terrain traversability with uncertainty | FMCW/mmWave radar; GPR as a separate subsurface candidate | Radar: obstacle/terrain-surface range under dust, rain and low visibility; compare geometry/height-map baseline. GPR: first prove a distinct subsurface estimand before considering scope change | Procedural terrain geometry and simulator state; surveyed physical terrain profile for physical evaluation. GPR requires independently surveyed layer/interface depth | EVALUATE radar; DEFER GPR. No universal safe-terrain claim. |
| S02 | Separate terrain-induced vibration from robot/system anomalies | Inductive/eddy-current component-state sensing | Inject known metallic-component state/fault changes; compare current/dynamics-only baseline with independent inductive channel; test confounding from gap, alignment, temperature and material | Known simulator fault state; independently inspected component state / traceable bench reference | CONDITIONAL. Does not replace vibration/dynamics signals or prove fault diagnosis. |
| H01 | Identity-free, privacy-preserving occupancy estimation | Wi-Fi CSI; UWB ranging; BLE Channel Sounding; radar as comparator | Compare modality-specific occupancy/ranging baselines across room layouts, occupancy density, furniture changes, multipath, device placement and unseen rooms; run privacy leakage tests | Simulator agent presence/position and room geometry; physical evaluation with scripted consenting participants or instrumented occupancy reference, without identity labels | PRIORITY EVALUATION: Wi-Fi CSI and UWB. BLE/radar comparators only if distinct. No identity or demographic inference. |
| H02 | Fault-aware home hazard detection and evidence assessment | Capacitive water sensing; microwave dielectric moisture sensing | Controlled water-presence/level and moisture experiments; compare threshold/rule baseline; inject sensor faults, surface/material changes and temperature drift | Deterministic water geometry/state; independent calibrated mass/level/moisture reference | PRIORITY EVALUATION: capacitive. CONDITIONAL: microwave dielectric. Preserve hazard / no-hazard / UNKNOWN states. |
| N01 | Luggage handling-event reconstruction and impact exposure | UWB; RFID/NFC | Test tagged-object presence/location and event timing against IMU/contact handling reconstruction; measure whether tags add information beyond the existing event task | Rigid-body simulator pose/contact impulses; known tag identity/location only for instrumented tag experiments; independent surveyed position reference | CONDITIONAL EVALUATION. Tag presence is not arbitrary-content detection and does not prove impact or damage. |
| N02 | Thermal-model residual detection of cooling degradation and energy-aware control | Microwave dielectric / THz | No direct intake into current thermal topic. Only consider if a precise material property is shown to explain thermal-interface degradation and is not a proxy for the existing temperature/fan signals | Existing thermal-network simulator states and injected cooling faults; any new material property requires independent calibrated reference | KEEP thermal scope; HOLD new modalities. Do not turn N02 into material spectroscopy. Novelty remains HOLD. |
| V01 | Vehicle-centric road and water-hazard perception under adverse conditions | FMCW/mmWave automotive radar | Compare camera/range geometry and radar under optical degradation, spray, rain and water-surface ambiguity; report false-safe and range uncertainty | Road profile, obstacle coordinates and water-surface geometry from deterministic simulation; surveyed road/water reference for physical test | PRIORITY EVALUATION. Existing radar channel is synthetic only. No wading/safe-crossing claim. |
| V02 | Asynchronous multimodal vehicle-risk estimation with fault-aware abstention | FMCW/mmWave radar; UWB only if a justified localization source is needed | Test event-time fusion, stale radar data, dropout, clock offsets and contradictions; compare arrival-time and event-time baselines; UWB only with an explicit vehicle-localization estimand | Simulator world/vehicle state, true timestamps and injected faults; independent calibrated reference for physical measurements | EVALUATE radar. UWB HOLD pending a distinct risk variable. Preserve abstention and no actuator authority. |
| M01 | Rider-view floodwater depth and two-wheel mobility hazard assessment | FMCW/mmWave radar | Test water-surface range against surveyed road plane under rain, ripple, specular reflection and changing sensor pitch; compare camera geometry baseline | Surveyed road elevation and independently measured water level/surface | EVALUATE radar comparator. Radar range alone is not water depth; depth requires a valid road reference. |
| M02 | Physics-guided two-wheel stability anomaly detection under sensor faults | Inductive/eddy-current | Only test if measuring a specific wheel/motor component condition that can be independently linked to the stability-anomaly question | Simulator vehicle/rider/contact state; independently inspected component state | HOLD. No direct justification to add inductive sensing to the present stability estimand. |

## 4. Cross-topic signal ownership and duplication controls

1. Radar may be evaluated in C02, S01, V01, V02 and M01 only for different declared estimands. Reusing a generic radar score across topics is prohibited.
2. H01 is the primary candidate home for Wi-Fi CSI / UWB / BLE occupancy or ranging comparisons. Do not spread identical occupancy experiments across products merely to fill a sensor matrix.
3. H02 is the primary candidate home for capacitive and microwave water/moisture measurements.
4. N01 may test UWB or RFID only for explicitly instrumented luggage/tag events. It must not claim detection of arbitrary hidden contents.
5. Inductive/eddy-current is conditional for S02; M02 remains HOLD unless a component-state variable is defined and independently validated.
6. THz and GPR remain specialist research candidates outside the active 12-topic scope until a specific product-relevant estimand, affordable zero-cost research route, and independent GT are documented.
7. Do not introduce any sensor as a safety-critical actuator input on the strength of synthetic-only results.

## 5. Required test and evaluation protocol

### Stage A — zero-cost desk and code intake
- Identify the exact physical measurand, transduction mechanism, operating frequency/band, range, field of view, power, sampling rate, environmental limits and calibration method.
- Inspect current source profiles and tests; label each channel as a synthetic proxy, not a physical sensor.
- Screen lawful commercial and AI-training rights for any real data; no Kaggle, paid APIs, paid cloud/GPU or purchases.
- Record hardware origin and supply-chain exclusions before any future component selection.
- No device procurement is authorized by this document.

### Stage B — deterministic synthetic signal models
For each candidate that passes Stage A:
- Add a separate versioned signal model; do not silently replace existing channels.
- Declare equations, units, parameters, assumptions, noise, quantization, sampling, timestamp behavior, missingness, saturation and known failure modes.
- Generate labels only from simulator state, deterministic geometry/physics or independently defined metadata.
- Keep synthetic GT separate from sensor inputs to prevent target leakage.
- Mark unsupported or unobservable cases UNKNOWN.
- Validate physical plausibility against published specifications or traceable reference data; equation consistency alone is not physical validation.

### Stage C — controlled comparisons
- Baseline A: existing Section 1 modality/profile.
- Baseline B: candidate signal alone.
- Baseline C: existing + candidate, only where fusion is scientifically justified.
- Ablations: remove each modality; vary noise, drift, calibration, placement, range, occlusion, multipath, interference and environmental conditions.
- OOD: unseen scenes, sites, layouts, materials, weather, payloads and sensor configurations as relevant.
- Metrics: primary task metric, false-safe / false-alarm rate where applicable, range/depth error, calibration, risk-coverage, UNKNOWN coverage, latency, energy and resource use.
- Split by independent object, scene, episode, site or route; never split adjacent frames across train/test.

### Stage D — decision gates
- **PASS TO PROTOCOL REVISION:** distinct measurable benefit, defensible GT, valid rights, reproducible result, and no fatal novelty collision.
- **HOLD:** incomplete measurand, GT, rights, physical model, novelty or reproducibility evidence.
- **REJECT:** no distinct contribution, unacceptable leakage/confounding, unsupported safety inference, or no feasible independent GT.
- No topic advances to TRAINED / TESTED / VALIDATED from this document alone.

## 6. Mandatory checks before editing the canonical registry

- Complete claim-level literature and patent-family review for every proposed topic-level change.
- Compare old and proposed research question, estimand, assumptions, GT, baselines, metrics and novelty claims.
- Review sensor-specific dataset availability and commercial/AI-training rights.
- Define independent physical reference instruments and calibration traceability.
- Recalculate zero-cost feasibility; expensive specialist systems are not assumed available.
- Update the canonical registry, topic protocols, synthetic generator, schema, tests, evidence matrix and all cross-references together only after explicit Founder approval.
- Preserve exactly 12 active topic IDs unless the Founder separately approves a portfolio restructuring.

## 7. Current decisions and status

| Work item | Status |
|---|---|
| Repository intake / existing profile inspection | DISCOVERED |
| 12-topic impact matrix | IMPLEMENTED / DOCUMENTED |
| Radar, Wi-Fi CSI, UWB, capacitive candidate selection | PROPOSED FOR EVALUATION |
| BLE, RFID/NFC, inductive, microwave dielectric | CONDITIONAL / HOLD |
| THz and GPR | DEFERRED SPECIALIST CANDIDATES |
| Literature / patent claim-level novelty clearance | NOT YET VERIFIED |
| Dataset rights and provenance | NOT YET VERIFIED |
| New signal simulation implementation | NOT IMPLEMENTED BY THIS CHANGE |
| Automated tests executed for this change | NOT RUN |
| Hardware / physical sensor testing | NOT PERFORMED |
| Canonical registry changes | NOT AUTHORIZED / NOT MADE |
| Training / physical validation / Q1 clearance | NOT PERFORMED / NOT CLEARED |

**Bottom line:** Intake is implemented as a controlled assessment on a feature branch. The strongest candidates for actual next experiments are H01 (Wi-Fi CSI and UWB), H02 (capacitive), V01/V02/M01 (radar comparisons), and C02/S01 (radar comparators). No modality is yet approved for canonical adoption.


## 8. Six-product technology intake mapping

This section translates the topic-level intake into product-level candidate evaluation. It is **not a product hardware specification or approval to install sensors**. Product relevance is conditional on the corresponding topic experiment passing its evidence gates. No sensor is required on every product.

| Product | Relevant Section 1 topic(s) | Candidate technologies to evaluate | Potential product-level capability | Decision / boundary |
|---|---|---|---|---|
| Coconut Harvest AI | C01, C02 | FMCW/mmWave radar for target range/obstacle comparison in C02; UWB only for explicitly instrumented positioning trials. Microwave/THz remain outside current C01 appearance scope. | Improve target range/position awareness and obstacle awareness around the ground-based harvesting arm. | Radar comparator EVALUATE. UWB CONDITIONAL. No harvest-readiness, internal coconut-quality or cultivar inference. Must preserve operator confirmation and mechanical safety interlocks. |
| PUI89 Sentinel | S01, S02 | FMCW/mmWave radar for terrain/obstacle range in S01; inductive/eddy-current only for a defined metallic component condition in S02. GPR deferred. | Complement surface-terrain perception in poor visibility; optionally monitor a specific metallic component state. | Radar EVALUATE. Inductive CONDITIONAL. GPR DEFERRED because subsurface mapping is not yet the S01 estimand. No autonomous safe-traversal claim from radar alone. |
| AI HOME | H01, H02 | Wi-Fi CSI and UWB as primary occupancy/ranging candidates; BLE and radar as comparators only if distinct; capacitive water sensing; microwave dielectric moisture sensing conditional. | Identity-free room/zone occupancy and water-leak/presence alerts, with local privacy-preserving processing. | Wi-Fi CSI/UWB PRIORITY EVALUATION; capacitive PRIORITY EVALUATION; BLE/radar/microwave CONDITIONAL. No identity, emotion, demographic or covert monitoring inference. Preserve privacy pause/control. |
| AI NOMAD | N01, N02 | UWB only as a range/trajectory-support comparator for N01; RFID/NFC deferred because tagged-item presence is outside the canonical handling-event estimand. | Consented luggage location and tagged-item presence/event support; complement existing handling-event and impact evidence. | UWB CONDITIONAL EVALUATION for trajectory support only. RFID/NFC DEFERRED. No hidden-content detection, no identity tracking, and no automatic expansion of N02 thermal research into material spectroscopy. |
| PUI89 AI Global SUV | V01, V02 | Automotive FMCW/mmWave radar for obstacle/range and adverse-weather comparisons; UWB only if a distinct localization variable is justified; inductive/eddy-current only for a defined metallic component-health study. | Complement road-obstacle and water-hazard perception; support timestamp-aware risk estimation and optional component inspection. | Radar PRIORITY EVALUATION; UWB/inductive CONDITIONAL. No radar-only water-depth or wading-safety guarantee; no direct safety-critical actuator authority. |
| AI Step-Through Scooter | M01, M02 | FMCW/mmWave radar for water-surface range compared with surveyed road plane in M01; no new inductive candidate for M02 unless a stability-relevant estimand is established. | Improve water-surface/road-reference estimation and potentially monitor a defined metallic component. | Radar EVALUATE for M01. M02 baseline-only; inductive HOLD because it does not directly measure the stability-anomaly estimand. Radar range alone is not flood depth; no autonomous crossing or braking claim. |

### 8.1 Product-level intake priority

1. **AI HOME:** Wi-Fi CSI + UWB occupancy/ranging comparison, plus capacitive water sensing. This has the clearest distinct product use cases, provided privacy and independent GT are addressed.
2. **PUI89 AI Global SUV:** FMCW/mmWave radar evaluation for V01/V02, with separate estimands and event-time fault tests.
3. **AI Step-Through Scooter:** radar water-surface range experiment for M01, explicitly referenced to a surveyed road plane.
4. **PUI89 Sentinel:** radar comparison for S01; keep GPR deferred until a separate subsurface research question is justified.
5. **Coconut Harvest AI:** radar comparison for C02 target range/occlusion; do not confuse target ranging with coconut appearance classification.
6. **AI NOMAD:** UWB/RFID only for consented location or explicitly tagged-item presence; no hidden-content inference.

### 8.2 Product implementation boundary

- A candidate listed for a product is not an approved BOM item, procurement request, product feature, or safety function.
- No product-level integration may be claimed until its topic-level model, calibration, independent reference, environmental robustness, failure detection, privacy/security and system tests pass.
- Prototype results must not be presented as production readiness. Safety-related outputs remain advisory until independently validated under an appropriate safety process.
- Shared AI Core may eventually host reusable software abstractions only after evidence and explicit Founder approval; research datasets, models and pipelines remain governed by their topic's provenance and independence requirements.
- Section 2's prior separation policy must be revised only through explicit Founder-approved architecture change. This intake document does not silently authorize cross-section asset reuse.
- Product-level status remains **PROPOSED / NOT IMPLEMENTED / NOT PHYSICALLY TESTED** for every candidate in this table.

