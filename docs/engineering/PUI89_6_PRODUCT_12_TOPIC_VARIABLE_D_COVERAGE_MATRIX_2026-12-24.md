# PUI89 — Six Products × Twelve Topics × Variable-Dimension Coverage Matrix

**Date:** 24 December 2026  
**Authority:** [Canonical 12-Topic Registry](../q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)  
**Framework:** [Variable-Dimensional Engineering Standard v2](PUI89_VARIABLE_DIMENSIONAL_ENGINEERING_STANDARD_V2_2026-12-24.md)  
**Status:** DOCUMENTED / planning matrix only. P/S/C/— are applicability recommendations, not evidence of implementation.

Legend: **P** = primary; **S** = supporting; **C** = conditional; **—** = not a default requirement. The D registry is extensible; this matrix uses the current D01–D19 baseline. For conditional/not-applicable domains, record a reason and revisit if requirements change.

| Canonical topic | D01 | D02 | D03 | D04 | D05 | D06 | D07 | D08 | D09 | D10 | D11 | D12 | D13 | D14 | D15 | D16 | D17 | D18 | D19 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C01 Coconut appearance-group classification | S | C | P | S | — | C | — | P | P | C | S | C | P | C | C | C | C | C | S |
| C02 Occlusion-aware 3D coconut localization | P | S | P | S | C | — | C | P | S | C | S | C | P | C | C | C | C | C | S |
| S01 Robot-conditioned terrain traversability | P | C | P | P | P | C | S | P | P | C | P | S | S | S | P | P | C | P | S |
| S02 Terrain-induced vibration vs robot anomalies | C | S | C | P | P | C | P | P | P | C | P | S | P | C | P | P | C | C | S |
| H01 Privacy-preserving identity-free occupancy | C | C | S | P | — | — | P | P | P | C | P | S | P | P | S | P | C | P | S |
| H02 Sensor-fault-aware multimodal home hazards | C | S | C | P | S | P | P | P | P | C | P | S | P | S | P | P | C | P | S |
| N01 Luggage handling-event reconstruction | S | C | P | P | P | C | P | P | S | C | P | P | P | S | P | P | C | C | S |
| N02 Thermal residual cooling degradation and energy-aware control | S | S | P | P | P | P | P | P | S | C | P | P | P | C | P | P | C | C | P |
| V01 Vehicle-centric road/water hazard perception | P | S | P | P | C | C | S | P | P | C | P | S | P | S | C | P | C | P | S |
| V02 Asynchronous multimodal vehicle risk with fault-aware abstention | C | S | C | P | S | C | P | P | P | C | P | P | P | S | P | P | C | P | S |
| M01 Rider-view floodwater depth and two-wheel hazard | P | S | P | P | C | C | S | P | P | C | P | S | P | S | C | P | C | P | S |
| M02 Physics-guided two-wheel stability anomaly under sensor faults | S | S | P | P | P | C | P | P | P | C | P | S | P | S | P | P | C | P | S |

## Product engineering tracks

| Product | Canonical topics | Product-level emphasis |
|---|---|---|
| Coconut Harvest AI | C01, C02 | Geometry, visual data, reach/manipulation boundaries, environment, human safety, manufacturing |
| Sentinel All-Terrain Inspection Robot Dog | S01, S02 | Terrain/dynamics, locomotion, sensors, power, reliability, supervised operation, service |
| AI HOME | H01, H02 | Identity-free sensing, hazard evidence, privacy, electrical safety, UX, cybersecurity |
| AI NOMAD (existing luggage assistant) | N01, N02 | Handling dynamics, thermal/power, cooling, battery safety, portability, service |
| PUI89 AI Global SUV (advisory only) | V01, V02 | Road/water perception, asynchronous sensors, driver UX, fail-silent advisory boundary |
| AI Step-Through Scooter (mild-hybrid petrol-primary + electric assist) | M01, M02 | Two-wheel dynamics, rider-view water geometry, powertrain, fuel/battery safety, rider UX |

## Required topic-level execution contract

For each of the 12 topics, independently:
1. Preserve canonical title, product mapping, research question, scope and exclusions from the canonical registry.
2. Record D applicability and justification; do not force irrelevant simulation.
3. Define automatic GT only from the registry's approved simulator/geometry/physics/measurement sources.
4. Separate simulator oracle state from model input and run a leakage audit.
5. Build deterministic synthetic vertical slices, then semantic/integrity checks.
6. Run deterministic/classical baselines before considering any neural candidate.
7. Use group-disjoint splits, sealed test membership, OOD/fault/robustness cases and UNKNOWN/abstention.
8. Report metrics, uncertainty, negative results, resource consumption and exact run provenance.
9. Keep topic evidence separate; no cross-topic mixing without a separately approved experiment.

## Required product-level execution contract

For each of six products, independently:
1. Freeze product requirements, operating envelope, users, interfaces and exclusions.
2. Create a requirements-to-D-domain traceability matrix.
3. Develop editable CAD/assembly and controlled interface/electronics definitions where applicable.
4. Create only justified dynamic/physics/environment simulations with assumptions and sensitivity reports.
5. Integrate AI outputs as advisory/controlled functions within explicit authority and fail-safe boundaries.
6. Complete safety, security, human factors, reliability, compliance, manufacturing, lifecycle and cost reviews.
7. Produce a versioned BOM, drawings, assembly/inspection plan, maintenance and factory-handoff package.
8. Keep physical verification and certification blocked until actual instrumented evidence exists.

## Execution priority and parallelism

Parallelize 18 tracks (6 products + 12 topics) only where independent. Shared infrastructure tasks (tool admission, schemas, evidence registry and test harness) are common dependencies. CPU worker limits must be budgeted globally; do not run 72 concurrent heavy simulations on the available laptop. Use small CPU smoke tests first, then expand by priority and available memory/disk.

## Current evidence status

This file is a coverage plan. It does not execute CAD, simulation, AI training, physical tests or product integration. All such outcomes remain NOT VERIFIED until supported by run artifacts and review.
