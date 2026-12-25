# AI HOME — First Physical Prototype Engineering Work Package

**Status:** PROPOSED / NOT VERIFIED. **Portfolio priority:** first physical prototype.

## Fixed design envelope
- Four-wheel indoor mobility.
- Target width 250–280 mm; length/depth 300–330 mm; height 300–350 mm.
- Complete mass target 4–6 kg including battery and all installed hardware; maximum design ceiling 10 kg.
- Payload remains TBD until structure, traction, braking and stability calculations are complete.
- No face identification.

## Immediate deliverables
1. Freeze use cases, indoor floor types, thresholds/ramps, doorways, turning space, speed, duty cycle, user interaction and foreseeable misuse.
2. Build parametric CAD envelope and assembly: chassis, four wheels, motor mounts, battery enclosure, compute, sensor mast/placement, shell, bumpers, access panels and cable routes.
3. Produce mass budget by component and centre-of-gravity estimate; check tip stability, wheel loading, traction, braking distance and obstacle/threshold limits. Keep payload TBD until calculations support it.
4. Define electrical architecture: battery chemistry/capacity TBD, BMS/protection, fuse, wiring, connectors, charging, isolation, thermal monitoring and emergency power cut. No battery selection until load and safety requirements are set.
5. Define compute/sensor architecture and interface contracts; identity-free occupancy H01 and multimodal hazard evidence H02 remain advisory research tracks, not certified home alarms.
6. Create software state machine: idle, mapping/initialisation, normal navigation, obstacle stop, degraded/UNKNOWN, emergency stop, manual recovery, charging and fault lockout.
7. Complete hazard/threat review for collision, tip-over, pinch, battery/charging, thermal, network loss, privacy, secure pairing and updates.
8. Define bench test fixtures and a safe indoor test area before any powered movement.

## Gate blockers
- Component-level mass/power/thermal budgets not yet verified.
- Payload, speed, braking, traction, obstacle height, battery and runtime acceptance criteria remain TBD.
- No physical prototype test, electrical safety test or indoor navigation validation is claimed.

## Acceptance records to create
HM-REQ requirements baseline; HM-CAD parametric assembly; HM-MASS mass/CoG budget; HM-PWR battery/power budget; HM-STATE software state machine; HM-SAFE hazard and stop architecture; HM-IF interface map; HM-VTP bench/indoor test protocol.

**Next gate:** P0/P1 design review. Prototype fabrication only after the safety-critical design review and a no-debt funding/resource decision.
