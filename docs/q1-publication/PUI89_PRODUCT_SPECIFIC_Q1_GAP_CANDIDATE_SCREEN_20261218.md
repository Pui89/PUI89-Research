# PUI89 product-specific Q1 gap candidate screen — 2026-12-18

**Decision:** NO NOVELTY PASS. Three bounded directions merit deeper primary-source review; none is an approved first paper. Two other directions are presently too crowded.

## 1. Candidate lead A — NOMAD handling-event observability (priority for discovery)

**Question to test:** Can a non-identifying, low-cost sensor set (IMU + wheel rotation + pressure/load + latch state) distinguish luggage handling events across hand carry, rolling, conveyor, vehicle trunk, stairs, and unattended movement, while explicitly abstaining when event causes are observationally indistinguishable?

**Why worth screening:** Current search surfaced smart-suitcase tracking/lift alarms and airport baggage-security systems, but did not yet identify a directly matching peer-reviewed benchmark for multi-context inertial event reconstruction with explicit observability/abstention. Search absence is not evidence of novelty.

**Required collision audit:** smart luggage, baggage tracking, IMU activity recognition, parcel/drop detection, baggage handling automation, conveyor event recognition, theft/tamper detection, mobile-device inertial event segmentation, transport logistics sensor fusion.

**Feasible GT hypothesis:** simulator-generated motion/contact states and deterministic sensor equations; independently logged event state; no human labels/pseudo-labels. Must demonstrate event identifiability and UNKNOWN cases; simulator-only results cannot prove real luggage robustness.

**Status:** DISCOVERY LEAD ONLY; no Novelty PASS.

## 2. Candidate lead B — Scooter-specific transient wet-road / shallow-water stability observability

**Question to test:** Can a two-wheel vehicle estimator distinguish transient loss of tire-road friction from rider manoeuvre, road geometry, and water-induced disturbance using declared IMU/wheel-speed/steering/brake measurements, and abstain when friction is not observable?

**Why worth screening:** Generic motorcycle road hazard maps and flood depth are crowded. However, motorcycle friction-potential estimation is identified by TU Wien as less explored than passenger-car estimation; 2026 flood stability research identifies unsteady floodfront/accelerating flow as a distinct physical loading condition. This is not yet a scooter-specific novelty claim.

**Required collision audit:** motorcycle friction estimation, two-wheel stability control, hydroplaning, wet-road tire dynamics, flood hydrodynamics, transient flow loading, rider-in-the-loop state estimation, motorcycle ABS/traction control, scooter-specific dynamics.

**Feasible GT hypothesis:** open physics models / numerical simulation with independently computed tire forces, friction state, water depth/velocity, and vehicle dynamics; held-out tire/vehicle/rider parameters and transient flow profiles. Must not claim real-world safety without physical validation.

**Status:** DISCOVERY LEAD ONLY; feasibility and Q1 novelty unproven.

## 3. Candidate lead C — SUV transient floodfront stability and passability

**Question to test:** Does a vehicle-centric risk estimator that accounts for time-varying water depth/velocity and vehicle-specific geometry identify transient destabilization earlier or more reliably than steady-state depth/velocity thresholds?

**Prior art:** A 2026 semi-empirical model already combines hydraulic mechanisms and vehicle-specific critical stability curves; a 2026 study shows unsteady floodfront/accelerating flow can raise hydrodynamic drag by 40–50% relative to steady flow. Therefore generic physics-based flood instability is not new.

**Residual question:** whether uncertainty-aware detection of transient floodfront onset and vehicle-specific risk under sparse vehicle sensors adds a measurable contribution. Needs close comparison against the two 2026 studies and earlier flood stability models.

**Status:** HOLD; high collision risk.

## 4. Directions not prioritized

- AI HOME generic cross-home sensor fault diagnosis / benchmark leakage: Sensors 2026, 26(16), 5025 already performs a benchmark-validity audit on CASAS/HomeC/UMass Smart* and a counterfactual calibration layer. Do not reproduce the paper's proxy labels; they are not acceptable as PUI89 ground truth. A distinct physical-state / common-dependency identifiability question may remain but needs a separate review.
- Sentinel generic foothold, slip, traction and contact detection: 2026 work covers pre-contact slip/traction prediction, proprioceptive terrain recognition, force-based SlipSense, contact-reliability-aware state estimation, and hazardous foothold selection. Do not create another generic slip or traversability topic.

## 5. Current ranking for further review (not final topic ranking)

1. NOMAD multi-context handling-event observability — best search lead; least directly saturated in this quick search, but evidence is incomplete.
2. Scooter transient friction / shallow-water stability identifiability — technically meaningful and potentially physics-grounded; many motorcycle dynamics collisions to clear.
3. SUV transient floodfront risk under sparse sensing — real physical issue, but direct 2026 flood-instability papers make novelty difficult.
4. HOME correlated sensor faults — crowded and benchmark-label validity is a serious risk.
5. Sentinel contact/terrain detection — highly saturated.

## 6. Publication gate

No candidate can receive Novelty PASS until closest primary papers are compared at full text for question, method, ground truth, datasets, baselines, metrics, limitations, and publication status. Must demonstrate a distinct research contribution, independently generated ground truth, no human annotation/pseudo-labels, lawful commercial + AI-training data rights, free compute, and a reproducible held-out protocol. Q1 journal fit and acceptance cannot be guaranteed by a gap screen.

No data downloaded, no code run, no simulator installed/executed, no training, no experiments, no validation, and no physical testing.
