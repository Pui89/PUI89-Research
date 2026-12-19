# AI NOMAD Cool Silk Experimental Protocol v1 — 2026-12-19

**Status:** DOCUMENTED / PROPOSED EXPERIMENTAL PROTOCOL  
**Implementation status:** No material prototype, sensor rig, AI model, or physical test is claimed as implemented.  
**Product scope:** AI NOMAD interior lining and thermal-management subsystem.  
**Research registry:** This protocol does not create, rename, or approve an AI NOMAD research topic. N01 remains the sole active canonical AI NOMAD research topic unless the canonical registry is formally changed.

## 1. Objective

Evaluate whether a lightweight, breathable, cool-touch textile lining can be used in a smart-luggage interior, and define an evidence-based AI subsystem that monitors thermal and humidity conditions and detects abnormal patterns.

Separate material performance from AI performance. A cool-touch fabric is a material property; AI can estimate conditions and control permitted hardware but cannot create that material property.

## 2. Candidate material groups

Screen, do not assume equivalence:

- M1: Thai silk fabric, composition and finishing fully disclosed.
- M2: Silk blended with a disclosed moisture-management or cooling fibre.
- M3: Commercial cool-touch technical textile as a comparator.

For every candidate record fibre composition, yarn and weave construction where available, areal mass (g/m²), thickness, finishing chemistry, care instructions, supplier, country of origin, batch identifier, price only if already available at no cost, and evidence for commercial-use rights. Do not purchase materials under the zero-cost constraint. Do not infer that natural silk is inherently cool-touch, moisture-wicking, or flame-retardant.

## 3. Test questions and measurable outcomes

| Question | Measurement | Interpretation |
|---|---|---|
| Does the surface feel cooler under controlled contact conditions? | Surface temperature over time and a defined contact-temperature protocol | Report measured temperature response; do not equate it automatically with perceived comfort |
| Does the textile manage moisture? | Moisture uptake, drying curve, and relative-humidity response under a repeatable protocol | Compare candidates under identical conditions |
| Does it breathe? | Air permeability using a documented method or qualified external result | Do not infer from weave appearance alone |
| Is it lightweight? | Areal mass and total lining mass | Report both textile and assembly mass |
| Is it durable? | Abrasion, seam, flex, and cleaning-cycle observations using repeatable methods | No durability claim without recorded trials |
| Is it safe near electronics? | Thermal behaviour, electrical compatibility where relevant, and applicable flammability testing | No flame-resistant or non-flammable claim without a suitable standard-based test |

Record ambient temperature, ambient relative humidity, airflow, sample dimensions, conditioning time, sensor calibration, instrument uncertainty, test operator, protocol version, and raw-data hashes. Use the same boundary conditions for all material comparisons.

## 4. Proposed measurement layout

Use independently identified channels:

- T_ambient: ambient air temperature.
- RH_ambient: ambient relative humidity.
- T_lining: lining surface temperature.
- T_electronics: temperature at the protected electronics zone.
- T_payload: payload-zone temperature where a separate channel is justified.
- RH_interior: internal relative humidity.
- Fan_state and fan_command: commanded and observed fan state, if a fan is installed.
- Power_V, current_A, and energy_Wh: measured electrical quantities if instrumentation is available.

Sensor locations must be photographed or diagrammed in the experiment record. Record sensor model, calibration status, sampling rate, timestamp source, clock offset estimate, missing samples, and fault flags. Do not substitute a sensor's reading for a different physical quantity.

## 5. AI functions and boundaries

| Function | Inputs | Output | Safety boundary |
|---|---|---|---|
| Thermal trend estimation | Time-stamped temperature channels | Trend and uncertainty | Not a fire detector |
| Humidity trend estimation | RH channels and temperature context | Trend and uncertainty | Not a mould or dryness guarantee |
| Anomaly detection | Validated time-series features | Anomaly score and evidence window | Alert is not diagnosis |
| Sensor-fault detection | Range, rate, consistency, missingness, self-test metadata | Fault / suspect / unknown | Faulty channels must not be treated as normal |
| Cooling decision support | Temperatures, uncertainty, fan state, measured power | Request fan / maintain / reduce load / abstain | Independent hard thermal limits and hardware protection override AI |
| Material comparison analysis | Controlled material-test measurements | Comparative statistics | AI output does not replace material testing |

The system must output **UNKNOWN** when required channels are missing, stale, contradictory, outside calibrated conditions, or too uncertain. It must not display a green/safe state merely because no anomaly was detected.

## 6. Zero-human-annotation data policy

No human annotation and no pseudo-labels.

Permitted ground-truth sources for synthetic development:
- deterministic simulator state and geometry;
- known applied thermal or humidity boundary conditions;
- physics-generated source terms;
- deterministic fault injection and event metadata;
- measured sensor values as measurements, not automatically as truth about an unobserved cause.

AI predictions must never be recycled as ground truth. Unsupported causes are labelled UNKNOWN. Keep synthetic labels and physical measurement records separate. Synthetic results cannot establish physical product performance.

## 7. Experimental sequence

1. **Protocol freeze:** assign protocol version, sample IDs, and channel definitions before collecting data.
2. **Material intake:** document composition, provenance, rights, finishing chemistry, and batch.
3. **Conditioning:** bring all samples to the same recorded ambient conditions for the same declared period.
4. **Baseline:** record empty-rig and reference-material behaviour before candidate comparisons.
5. **Controlled material tests:** test surface-temperature response, humidity response, airflow, mass, and durability separately.
6. **Luggage thermal tests:** compare empty enclosure, representative inert payload, and electronics-zone thermal load only under safe, supervised conditions and applicable limits.
7. **Synthetic AI benchmark:** generate deterministic profiles for ambient changes, internal heat, fan operation, sensor lag, clock offset, drift, dropout, stuck-at faults, and conflicting channels.
8. **AI evaluation:** report detection precision/recall, false-alarm rate, detection delay, calibration/uncertainty, UNKNOWN/abstention rate, and performance under held-out scenarios.
9. **Energy evaluation:** measure actual voltage, current, and time-integrated energy. Sample count is not an energy measurement.
10. **Independent review:** check raw data, calibration, scripts, hashes, exclusions, and claims before any PASS decision.

## 8. Minimum benchmark scenarios

- Ambient temperature step and ramp with no internal heat source.
- Internal payload heat pulse with stable ambient conditions.
- Simultaneous external and internal thermal disturbances.
- Humidity increase with stable temperature.
- Fan command issued but fan fails to start.
- Temperature sensor lag and clock offset.
- Sensor drift, dropout, stuck-at, and contradictory channels.
- Out-of-distribution conditions and missing calibration.
- Model mismatch between simulated and test-rig thermal response.

Use scenario-level train/validation/test separation. Do not split adjacent time windows from the same simulated episode across partitions. Preserve seeds and simulator configuration.

## 9. Evidence and acceptance gates

| Gate | Minimum evidence | Status at protocol creation |
|---|---|---|
| G0 — Rights and provenance | Material composition, supplier provenance, commercial-use terms, finishing disclosure | NOT YET VERIFIED |
| G1 — Material repeatability | Repeated controlled measurements with uncertainty | NOT YET TESTED |
| G2 — Safety | Applicable flammability and thermal safety evidence | NOT YET TESTED |
| G3 — Sensor integrity | Calibration, placement, timestamp and fault records | NOT YET TESTED |
| G4 — AI benchmark | Reproducible baseline comparison on held-out episodes | NOT YET IMPLEMENTED |
| G5 — Energy | Direct electrical energy measurements under comparable workloads | NOT YET TESTED |
| G6 — Product validation | Integrated luggage prototype and independent validation | NOT YET BUILT |

No gate is PASS by virtue of this document. Do not claim flame resistance, non-flammability, cooling performance, moisture-wicking performance, electronics protection, energy savings, or product readiness without the corresponding evidence.

## 10. Required reporting format

For every run preserve:
- protocol and code version;
- sample and batch IDs;
- raw data and SHA-256 hashes;
- calibration and uncertainty records;
- environmental conditions and test setup;
- exclusions and failure events;
- analysis script and exact command;
- measured results with units;
- limitations and UNKNOWN cases;
- reviewer and approval state.

Use status labels precisely: PROPOSED, DOCUMENTED, IMPLEMENTED, TESTED, VALIDATED. A local synthetic test is not a physical test. A successful model benchmark is not product validation.

## 11. Current decision

**Decision: PROPOSED — READY FOR ZERO-COST DESK REVIEW; NOT READY FOR MATERIAL OR PRODUCT PASS.**

The immediate zero-cost next action is to create a synthetic benchmark specification and deterministic simulator for thermal/humidity profiles and sensor faults. Physical material claims remain blocked until lawful samples, calibrated instruments, and safe test facilities are available.
