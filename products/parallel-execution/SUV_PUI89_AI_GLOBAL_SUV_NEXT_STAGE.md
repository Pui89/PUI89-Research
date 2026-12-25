# PUI89 AI Global SUV — Next-Stage Engineering Work Package

**Status:** PROPOSED / NOT VERIFIED. **System boundary:** advisory decision support only.

## Product boundary
No autonomous driving, steering, braking or propulsion control is authorised by this plan. Driver remains responsible. V01 covers temporal road/water hazard state; V02 covers asynchronous multimodal risk evidence from camera/radar/wheel speed/IMU with quality and timing gates.

## Immediate deliverables
1. Define target vehicle classes, intended markets, integration mode (standalone advisory vs vehicle-integrated), driver interaction, operating envelope and non-goals.
2. Create system context and data-flow architecture: camera, radar, wheel speed, IMU, timestamps, calibration, vehicle network boundary, compute, HMI and logs.
3. Specify sensor contracts: units, frames, timestamp source, synchronisation tolerance TBD, freshness, calibration, quality, uncertainty and dropout state.
4. Design degraded/advisory states: insufficient modalities, disagreement, stale data, sensor fault, OOD and communication loss must produce UNKNOWN or a bounded advisory.
5. Define V01/V02 simulation and fault-injection cases: held-out routes, water/friction/visibility variation, clock skew, jitter, packet loss, duplicates, out-of-order data and spoofing.
6. Conduct applicability review for automotive functional safety, cybersecurity, software update, privacy, driver distraction and market-specific homologation.
7. Define vehicle integration and test plan with qualified partners only when available; no public-road experiments without lawful approvals and safety controls.

## Gate blockers
- Target vehicle/platform, market, integration interfaces and regulatory pathway not defined.
- No vehicle-level safety case, automotive cybersecurity case, homologation or field evidence.
- Research model outputs are advisory; no safety-critical vehicle control claim.

## Acceptance records to create
SUV-REQ; SUV-SYS context; SUV-IF sensor contract; SUV-HMI driver authority; SUV-V01/V02 protocols; SUV-CYB threat model; SUV-REG market applicability matrix.

**Next gate:** P0 scope and P1 system boundary review.
