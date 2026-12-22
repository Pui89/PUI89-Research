# PUI89 Physics-Inspired Temporal Simulator — 12 Topics

**Status:** source implementation added in this PR; tests authored, not executed.  
**Runtime:** Python standard library only.

## Model
- 2D planar point-mass state: position, velocity and acceleration.
- Semi-implicit Euler integration with configurable time step and substeps.
- Slope gravity component, normal force, friction-limited rolling drag.
- Fixed-obstacle contact with declared restitution and impulse logging.
- Damped small-angle roll proxy for balance-related sequences.
- Per-sample force, energy, contact, state and deterministic simulator-GT records.

## Run
    py -m pytest -q tests/test_physics_simulator.py
    py -m pui89_core.physics_cli generate-all --count 30 --seed 89 --dt 0.02 --substeps 4
    py -m pui89_core.physics_cli generate --topic S02 --count 100 --seed 89

## Scope boundaries
This is a lightweight physics-inspired fixture, not a general-purpose rigid-body engine. It does not model full 3D articulation, deformable bodies, wheel/terrain contact patches, hydrodynamics, tire models, motor/battery dynamics, calibrated sensor noise, or validated collision geometry. Scenario masses, friction coefficients, forces and contact geometry are declared synthetic assumptions, not measured product parameters. The same compact solver is applied across topics for reproducible pipeline integration; topic-specific physical fidelity remains future work.

No actuator command is generated. M02 remains prediction/evaluation only. The simulator does not establish safe traversability, flood-riding permission, product safety, or physical performance.

## Ground-truth policy
Labels are derived only from deterministic simulator internal state and explicit equations. No human annotation, pseudo-label, model prediction, or real-world measurement is used. Synthetic simulator ground truth is separate from physical measured ground truth. Training authorization remains false.

## Evidence
Source and tests are present; tests are not claimed as executed. No ROS 2 bag, physical simulator, calibrated sensor, model training, hardware test or real-world validation is included.
