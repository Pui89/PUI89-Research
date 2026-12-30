# PUI89 Independent-Reference Coverage Register — 2026-12-30

**Implementation status:** 12/12 analytical reference candidates implemented; 12/12 reference suites passed CI.  
**Physical reference status:** 0/12 available.  
**Physical validation:** Not performed.  
**Q1 readiness:** Blocked for all 12 topics.

## Coverage map

| Topic | Independent analytical candidate | Principal limiting-case test |
|---|---|---|
| C01 | Four-bin observable appearance score recomputation | Exact bin boundaries and UNKNOWN boundary band |
| C02 | Calibrated multi-view pinhole-ray least-squares triangulation | Exact two-view reconstruction and degenerate baseline |
| S01 | Robot-envelope thresholds plus convex support-polygon margin | COM inside/outside support polygon |
| S02 | Least-squares gait-harmonic removal and contact-conditioned residual attribution | Pure nominal gait yields near-zero residual |
| H01 | Identity-free room-polygon point-in-region occupancy oracle | Anonymous in-room/out-of-room point count |
| H02 | Independent modality thresholds with sensor fault, freshness and minimum-evidence gate | Fresh sufficient evidence vs insufficient evidence |
| N01 | Contact-force event segmentation and trapezoidal impulse integration | Constant-force impulse integral |
| N02 | Exact first-order lumped thermal RC response | Closed-form step response and steady state |
| V01 | Constant-relative-velocity time-to-collision plus water-depth gate | Analytic TTC |
| V02 | Asynchronous nearest-timestamp alignment, freshness, health and contradiction abstention | Aligned agreement vs contradictory channels |
| M01 | Calibrated ray intersection with road/water planes | Horizontal-plane depth and parallel-ray UNKNOWN |
| M02 | Steady-state two-wheel lean and friction utilization | Straight-line zero-lean limit and sensor-fault UNKNOWN |

## Separation and limitations

All implementations live in `src/pui89_core/independent_references.py`; they do not import `topic_generators.py`, generator helpers, model predictions or synthetic target functions. Their public function map is recorded in `config/independent_reference_gaps.v1.json`. Unit tests are in `tests/test_independent_reference_coverage.py`.

These are independently coded analytical/computational candidates, not independent physical ground truth. Some are simplified models with declared assumptions: aligned pinhole camera axes for C02; declared robot envelope for S01; signal decomposition candidate for S02; simulator scene polygon for H01; fixed sensor thresholds for H02; force telemetry for N01; single-node RC for N02; constant velocity for V01; scalar risk streams for V02; co-registered planar surfaces for M01; steady-state point-mass dynamics for M02.

Passing software tests can demonstrate implementation consistency and analytic limiting-case behavior only. It cannot establish simulator fidelity, calibration, sensor accuracy, physical safety, real-world performance, rights clearance, novelty, or publication readiness.

## Required next gates

1. Run the complete test suite and reference-specific tests in CI; retain immutable logs and commit identity.
2. Independently review each equation, coordinate convention, units, numerical conditioning and uncertainty propagation.
3. Validate C02/M01 geometry with traceable calibration targets; validate S01/M02 on instrumented fixtures; validate N01 with calibrated force/motion references; validate N02 with calibrated temperature probes, power and fan telemetry; validate S02 with synchronized IMU/joint/force measurements; validate H01/H02 with privacy-safe instrumented and controlled safe-test references; validate V01/V02 with surveyed road/water and timestamped vehicle sensor references; validate C01 with calibrated colour/texture targets and lawful object-family samples.
4. Freeze independent protocols, splits, acceptance thresholds, uncertainty budgets and rights/provenance before confirmatory experiments.

No topic is promoted to physically validated or Q1-ready by this implementation.
