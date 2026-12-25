# AI NOMAD — Next-Stage Engineering Work Package

**Status:** PROPOSED / NOT VERIFIED. Continue the existing AI NOMAD luggage-assistant product; do not create or refer to “AI NOMAD 2027” as a new product.

## Product boundary
Existing four-wheel suitcase assistant. N01 reconstructs handling events from timestamps, payload mass, pitch, IMU, angular speed and contact/impulse. Impact exposure is not proof of damage. N02 uses a simplified lumped thermal RC residual for cooling-degradation diagnosis and energy-aware control; simulated thresholds are not hardware protection limits.

## Immediate deliverables
1. Define user/travel scenarios, luggage size classes, payload envelope, handle loads, wheel/surface conditions, stairs/curbs, transport/storage and battery charging context.
2. Create CAD assembly: case shell/frame, four-wheel modules, handle, battery/compute compartment, thermal path, cooling hardware envelope, sensor mounts and service panels.
3. Estimate structural load paths, centre of gravity, wheel/handle loads, drop/impact cases, ingress and rolling endurance.
4. Define thermal architecture and heat sources; create RC model with explicit ambient, workload and cooling assumptions. Separate diagnostic model from independent battery/thermal protection.
5. Define event sensing/time synchronisation and fault handling; test clock offset, missing/stale sensors and UNKNOWN.
6. Set energy budget per travel-day scenario and cooling energy/thermal constraints; no runtime claim before measured hardware.
7. Screen suppliers, battery, motors, fans, sensors, models and platforms for origin/control and file-level rights.

## Gate blockers
- Payload, impact, drop, wheel endurance, battery, thermal and cooling targets not approved.
- No verified prototype thermal protection, structural/drop tests or measured travel-day energy.
- Do not label detected impact as damage.

## Acceptance records to create
NM-REQ; NM-CAD; NM-LOAD; NM-THERM-RC; NM-ENERGY; NM-N01/N02 simulation protocols; NM-SAFE; NM-BOM provenance register.

**Next gate:** P0 scope + P1 mechanical/thermal architecture review.
