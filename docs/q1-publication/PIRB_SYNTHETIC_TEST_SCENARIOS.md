# PIRB Synthetic Test Scenarios and Automatic Ground Truth
**Version 0.1 | Proposed catalogue**

## Common scenario contract
Record topic/product, scenario ID, generator version, deterministic seed, intervention and fixed variables, simulator state, sensor configuration, frames, units, GT source, UNKNOWN regions, split and hashes.

| Topic | Scenario families and interventions | Automatic GT |
|---|---|---|
| C01 | four visible appearance groups; lighting, viewpoint, background, occlusion, blur | renderer parameters and visible appearance metadata |
| C02 | isolated/clustered fruit in multi-view orchard; camera pose, view count, occlusion | 3D scene geometry, object transforms, camera poses |
| S01 | flat/sloped/rough/stepped terrain; slope, friction, gaps, noise | terrain mesh, physical parameters, simulator state |
| S02 | nominal locomotion and terrain vibration; impact, imbalance proxy, IMU faults | simulator dynamics and injected disturbance metadata |
| H01 | empty/occupied rooms without identity; layout, occlusion, sensor placement | simulator occupancy and environmental sensor state |
| H02 | leak, humidity and electrical anomaly proxies; intensity, simultaneous events, sensor faults | simulator event state and deterministic rules |
| N01 | normal luggage movement/handling; impact, orientation, payload | rigid-body motion, impact state and declared damage proxy |
| N02 | indoor/outdoor travel scenes; crowd density, occlusion, lighting, moving obstacles | scene geometry, trajectories and privacy metadata |
| V01 | road/water/rain/visibility; water level, slope, glare, fog, occlusion | road mesh, water-surface geometry, simulator hazard state |
| V02 | synchronized vehicle streams; timestamp offset, transform error, missing modality | simulator state, calibration, timestamps, injected-fault metadata |
| M01 | flooded road with reference geometry; depth, turbidity, reflection, rain | water surface and road geometry in common frame |
| M02 | bounded two-wheel dynamics; speed, curvature, friction, payload, disturbances | simulator pose, velocity, acceleration and dynamics state |

## Ground-truth rules
Derive labels only from simulator state, geometry, physics, direct sensor measurement or deterministic rules. Store formula/rule version and source-state pointer. Model predictions are never GT. No human annotation or pseudo-labels. Use UNKNOWN for unobservable geometry, unrepresented physical variables, invalid sensors or simulator uncertainty. A configured simulator parameter (e.g. friction) is not a measured real-world coefficient. Keep synthetic GT and physical evidence separate.

## Leakage controls
Split by independent scene, episode, tree/orchard, home, luggage instance, route, vehicle configuration or environment—not adjacent frames. Keep counterfactual pairs in one split. Lock test seeds/templates against tuning where feasible.

## Scenario checklist
- [ ] Seed and generator revision recorded.
- [ ] Intervention and fixed variables declared.
- [ ] GT equation/rule, units and UNKNOWN conditions documented.
- [ ] Sensor noise/fault model declared.
- [ ] Independent split and leakage audit complete.
- [ ] Hash manifest and GT validator report retained.
- [ ] No human annotation or pseudo-labeling.
- [ ] Simulator assumptions and limitations documented.
