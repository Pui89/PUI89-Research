# PUI89 Tiny AI & Robotics Capability Evidence — 19 December 2026

**Source:** `docs/PUI89_TINY_AI_ROBOTICS_MODE_REGISTRY_20261219.md`, merged through PR #234.  
**Status:** DOCUMENTED capability taxonomy; not product implementation or physical validation.

## Registered capability modes

| Mode | Capability | Required fallback / safety boundary |
|---|---|---|
| M-VIS-01 | Image perception | UNKNOWN on low-quality or out-of-distribution input. |
| M-VIS-02 | Video perception | Invalidate stale tracks. |
| M-SPA-01 | Depth and 3D perception | No metric claim without calibration. |
| M-SEM-01 | Visual-language understanding | Evidence-linked output; abstain if ungrounded. |
| M-SEN-01 | Sensor time-series | UNKNOWN on missing or conflicting channels. |
| M-FUS-01 | Multimodal fusion | Preserve per-sensor health and disagreement. |
| M-LOC-01 | Localisation and mapping | Explicit localisation-invalid state. |
| M-PLAN-01 | Motion and route planning | Planner failure leads to HOLD/operator escalation. |
| M-ACT-01 | Action policy / imitation | Simulation-only until independently cleared. |
| M-CTL-01 | Low-level control | Deterministic bounded control, watchdog and hard limits. |
| M-SAF-01 | Independent safety supervisor | Fail-safe HOLD; AI cannot override. |
| M-OPS-01 | Robot operations | Degraded mode and human escalation on faults. |

## Operating separation

Perception describes observations. Localisation estimates pose/map. Planning proposes a trajectory. An action policy proposes an action chunk. Low-level deterministic control executes only bounded commands. An independent safety supervisor may reject or stop a proposed action.

No VLM/VLA or perception model is a safety controller. No AI policy may directly bypass the independent supervisor.

## Portfolio mapping

The merged registry maps capability modes across the six active PUI89 products and canonical eleven research topics. It does not add a seventh product or a twelfth topic. AI NOMAD N01 remains a sensor time-series and contact-grounded event-reconstruction topic; a VLM/VLA is not required for its initial research scope.

## Implementation status

The registry and JSON mode map are repository artifacts. Their presence proves documentation/configuration only. This audit did not install dependencies, load model weights, run inference, benchmark hardware, connect sensors, issue motor commands or perform physical testing.

**Decision:** Retain the capability taxonomy as a shared design reference. Require separate model admission, interface tests, independent safety review and product-specific verification before any mode is described as implemented or validated.
