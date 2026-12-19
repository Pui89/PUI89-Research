# PUI89 12-topic maximum-speed implementation — Batch 02

Date: 2026-12-20  
Branch: `feat/max-speed-physics-groundtruth-batch02-20261220`  
Scope: C02, S02, H02, M02

## Changes implemented in source

- **C02 — 3D coconut localization:** constrain synthetic targets to the common calibrated pinhole-camera frustum; generate four lateral views with explicit occlusion; inject pixel measurement noise; calculate RMS reprojection residual from the injected pixel errors rather than an unrelated random number.
- **S02 — vibration attribution:** replace the off-topic body-balance placeholder with separate simulator-known terrain-excitation and robot-anomaly components, noisy measured chassis acceleration, sample dropout and UNKNOWN when fewer than 80% of samples are valid.
- **H02 — home hazard evidence:** remove the invalid rule that treated different hazard families (e.g. smoke and water) disagreeing as a sensor conflict. Keep sensor freshness/fault gating and require at least three usable modalities. Redundant-sensor disagreement still needs a separately defined model.
- **M02 — two-wheel stability:** replace the generic future-speed placeholder with a declared reference-yaw residual, injected IMU bias / wheel-speed dropout / friction-estimate mismatch states, and UNKNOWN when a required sensor is unavailable.

## Verification status

- Source changes: **IMPLEMENTED**.
- Focused tests: **ADDED**.
- Test execution: **NOT RUN / NOT VERIFIED**.
- Model training: **NOT STARTED**.
- Physical validation: **NOT STARTED**.
- Dataset rights approval: **NOT STARTED**.
- Novelty / patent clearance: **HOLD** for all four topics.
- No GitHub Actions, paid compute, deployment, or merge was initiated for this batch.

## Limitations and next work

All four generators remain simplified synthetic simulators. C02 does not yet model lens distortion, full camera extrinsics, real occluder geometry or calibrated sensor noise. S02 needs a physically justified chassis/terrain transfer model and factorial fault/terrain experiments. H02 needs hazard-specific sensor response curves, redundant-sensor conflict handling and privacy/safety threat analysis. M02 needs a validated two-wheel dynamics envelope, road disturbance model and parameter sensitivity. Passing generator tests would establish software invariants only, not physical validity, novelty, or publication readiness.

## Next maximum-speed queue

1. N01: make handling-event labels physically consistent with contact impulses, timestamps, orientation and rolling dynamics.
2. N02: test thermal-model identifiability and replace the equilibrium-residual shortcut with a transient healthy-reference model.
3. V01 and M01: strengthen geometry-derived water/road perception ground truth and uncertainty.
4. C01 and S01: add boundary/uncertainty and grouped-domain-shift audits.
5. Run the complete test suite locally or in an explicitly approved execution environment; do not use GitHub Actions without authorization.


## Additional implementation in the same batch — N01 and N02

- **N01:** event-conditioned orientation, inertial response and contact impulse now agree with the simulator event class. Pickup, tilt, rolling and stationary have no impact contact; set-down and impact carry contact impulse. This is still a simplified event generator, not a continuous rigid-body reconstruction engine.
- **N02:** replaced the equilibrium-temperature shortcut with a transient healthy-reference RC trajectory driven by the same fan command as the degraded simulation. The residual is measured telemetry minus the transient healthy reference; stale/faulty temperature telemetry still yields UNKNOWN. The simulator remains uncalibrated and cannot support product thermal-safety claims.

Focused N01/N02 tests were added but remain **NOT EXECUTED**.


## Additional implementation in the same batch — V01 and M01

- **V01:** separate latent road/water scene ground truth from noisy distance, speed, water-depth and friction observations; add camera/radar/wheel-speed quality and UNKNOWN when fewer than two modalities are usable.
- **M01:** separate latent flood scene ground truth from noisy rider-view depth/current/visibility observations; make depth noise increase as visibility worsens; abstain when camera quality or water-surface reference is insufficient.

Focused tests for V01/M01 and semantic invariants for C01/S01 were added. All tests remain **NOT EXECUTED**.
