# N01 Planar Rigid-Body Contact Simulator — v0.1

**Status:** IMPLEMENTED IN SOURCE / NOT YET EXECUTED OR VALIDATED  
**Scope:** A standard-library-only planar rigid rectangle with x-z translation, pitch rotation, gravity, a unilateral floor contact, restitution and Coulomb-bounded tangential impulse.

## Physical model
- SI units; constant mass and rectangular-body moment of inertia about the out-of-plane axis.
- Semi-implicit Euler integration.
- Floor support radius computed from rectangle dimensions and pitch.
- Contact normal impulse from a Newton restitution rule when downward velocity is present.
- Tangential impulse limited by the Coulomb friction bound.
- Acceleration outputs are finite differences of simulated velocity.

## Handling inputs
Deterministic external force/torque profiles can represent LIFT, TILT, PULL_OR_ROLL, SET_DOWN and a short IMPACT pulse. Event names are commanded inputs; the simulator's contact flag and computed normal/tangential impulses are separate physical outputs. Do not treat the commanded event as an independently inferred label.

## Explicit limitations
This is not a 6-DoF engine. It omits full 3-D orientation, corner/edge contact manifolds, contact torque, wheel dynamics, compliant luggage, handle/hand interaction, internal payload motion, aerodynamic effects and validated sensor models. The simple contact resolution is a research prototype, not a validated physical engine. It must not be described as realistic physical ground truth until independently checked against analytical cases and a trusted simulator or physical measurements.

## Next verification
Run `python -m unittest discover -s tests/nomad_n01 -v` locally. Add convergence tests at multiple time steps, energy/contact invariants and comparisons against an independently trusted rigid-body solver before scientific use.
