# PUI89 Sentinel — Next-Stage Engineering Work Package

**Status:** PROPOSED / NOT VERIFIED. **Priority:** parallel simulation and architecture; physical locomotion is gated.

## Product boundary
All-terrain inspection robot dog. Exclude legacy narcotics/X-ray functions. S01 is robot-specific terrain traversability from mesh/geometry and declared robot limits. S02 is vibration source attribution from 100 Hz vertical acceleration, gait phase/contact; it is not a balance-loss or fall-prevention claim.

## Immediate deliverables
1. Define inspection mission, terrain classes, slope/step/roughness/clearance limits, weather, duty cycle, communications range and recovery scenario.
2. Create mechanical architecture and CAD skeleton: body, leg/joint arrangement, actuator envelopes, feet, battery bay, compute, sensors, guards and service panels.
3. Build a sizing method before choosing motors: robot mass estimate, centre of gravity, stance/support assumptions, joint torque-speed envelope, thermal duty, power peaks and structural load cases.
4. Define safe state for fall, joint fault, overheating, low battery, localisation loss and communication loss; specify manual recovery and remote stop.
5. Simulate S01 geometry traversability and S02 gait/contact/terrain attribution with deterministic simulator state and injected bias, drift, saturation and dropout.
6. Define endurance, joint wear, ingress, impact, thermal and battery verification plan.
7. Screen every component/model/platform against PUI89 origin/control restrictions and record provenance.

## Gate blockers
- No approved mass, dimensions, payload, actuator, torque-speed, battery, speed or terrain envelope.
- No verified fall/entrapment analysis, emergency stop, actuator thermal protection or recovery procedure.
- Simulation does not validate physical locomotion.

## Acceptance records to create
SE-MSN mission envelope; SE-CAD skeleton; SE-ACT actuator sizing; SE-PWR power/thermal budget; SE-SAFE fault/safe-state matrix; SE-S01/S02 simulation protocols; SE-BOM provenance register.

**Next gate:** P0 scope + P1 architecture review. Do not energise locomotion hardware until safety gate is approved.
