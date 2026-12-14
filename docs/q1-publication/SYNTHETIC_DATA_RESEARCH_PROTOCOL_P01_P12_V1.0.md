# Synthetic Data Research Protocol for PUI89's Twelve-Topic Portfolio
**Version:** 1.0 · **Date:** 2026-12-14  
**Status:** DOCUMENTED; executable scenario generator is maintained in PUI89-MOS.

## Research scope
This protocol applies to all twelve candidate studies across the six active products. Synthetic-only work is eligible as research when the simulator, assumptions, reference-state derivation, independent checks, statistical design and claim limits are explicit. Synthetic experiments do not prove field accuracy, product safety, physical performance or real-world readiness.

## Topic map
| Topic | Product | Synthetic reference state |
|---|---|---|
| P01 | Coconut Harvest AI | Four-stage maturity latent state and optical response model |
| P02 | Coconut Harvest AI | Known 3D target pose, camera projection and arm reachability geometry |
| P03 | AI HOME | Scene geometry, object/occupancy proxy and sensor availability |
| P04 | AI HOME | Known privacy-signal injection, transformation and retained-information state |
| P05 | PUI89 Sentinel | Injected anomaly state, terrain/contact state and sensor-fault state |
| P06 | PUI89 Sentinel | Support polygon, centre-of-mass margin, body pose and recovery state |
| P07 | AI NOMAD | Obstacle clearance, relative motion, time-to-conflict and uncertainty |
| P08 | AI NOMAD | Wheel/ground velocity, slope, payload and slip ratio |
| P09 | PUI89 AI Global SUV | Ego/actor trajectories, closing speed and time-to-collision |
| P10 | PUI89 AI Global SUV | Evidence ledger with supported, contradicted, missing and corrupted channels |
| P11 | AI Step-Through Scooter | Road/flood geometry, water surface and independently known water depth |
| P12 | AI Step-Through Scooter | Explicit two-wheel state-transition equations and action-conditioned future state |

## Label integrity
- No human annotation.
- No AI prediction may be used as ground truth.
- Reference labels must be generated from simulator latent state, analytical equations, known geometry, physical constraints or explicit sensor-generation state.
- Each sample must retain scenario ID/group, generator version, seed, parameters, label derivation and data hash.
- Insufficient evidence is UNKNOWN or NOT_EVALUABLE; never silently coerce it into a known class.

## Validation and reporting
Use grouped splits that prevent related samples, frames, perturbations or derived views from crossing partitions. Pre-register primary metrics, baselines, ablations, OOD regimes and statistical analysis. Validate the simulator with independent analytical calculations, independently implemented models or held-out parameter regimes. Report sensitivity to uncertain assumptions.

Report results separately as SYNTHETIC_SIMULATION, INDEPENDENT_SIMULATION_VALIDATION, or REAL_WORLD_EXTERNAL_VALIDATION. A synthetic-only paper may make a bounded contribution about its simulator and experimental domain; it may not claim real-world product readiness. Physical or real-world claims require independent evidence appropriate to the claim, with rights, privacy and safety gates passed.

## Product boundaries
Coconut Harvest AI remains a non-climbing crane/arm system; Sentinel remains a four-legged inspection robot; AI HOME is limited to approved common areas and excludes face identification/enforcement; NOMAD remains an upright compact four-wheel assistant; SUV is a five-seat Full HEV concept with advisory AI only; scooter is petrol-primary mild hybrid with advisory AI only. No autonomous steering, throttle or braking claims.

## Implementation location
The full engineering methodology, generator schema, gates and implementation status are maintained in [PUI89-MOS Synthetic Data Research Methodology v1.0](https://github.com/Pui89/PUI89-MOS/blob/PUI89-Research/6-products-12-topics-execution-20261213/docs/research/PUI89_SYNTHETIC_DATA_RESEARCH_METHODOLOGY_V1.0.md). The deterministic generator is [generate_pui89_synthetic_scenarios_v1.py](https://github.com/Pui89/PUI89-MOS/blob/PUI89-Research/6-products-12-topics-execution-20261213/tools/generate_pui89_synthetic_scenarios_v1.py).

## Evidence status
The methodology and generator are committed on a feature branch. Generator execution, automated tests, independent simulator verification, model training on this new generator, external real-world validation and product validation are NOT YET VERIFIED. Existing Wave 26/27 results remain synthetic tabular baseline/model-selection demonstrations and must not be relabelled as real-world evidence.
