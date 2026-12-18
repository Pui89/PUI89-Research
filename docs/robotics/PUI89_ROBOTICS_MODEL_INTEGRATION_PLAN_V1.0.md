# PUI89 Robotics Model Integration Plan
**Version:** 1.0  
**Date:** 18 December 2026  
**Status:** DOCUMENTED / PROPOSED — no model is approved for hardware deployment.  
**Scope:** Six products, robotics and embodied-AI capability integration.  
**Constraints:** Zero-cost-first; no paid APIs/cloud/GPU; no human annotation or pseudo-labels; verify commercial-use rights, provenance and PUI89 non-China-origin/control restrictions for non-media technology dependencies.

## 1. Decision

Adopt a capability-based robotics architecture, not a single-model strategy:

1. **Perception:** camera, depth, LiDAR, IMU, force/tactile and state estimation.
2. **World/state representation:** geometry, object/terrain state, temporal alignment, uncertainty and provenance.
3. **Planning / task intelligence:** task decomposition, navigation or manipulation planning, constrained by declared operating envelopes.
4. **Control:** deterministic, bounded low-level controllers with safety interlocks. Learned policies may propose actions only inside an independently verified envelope.
5. **Evidence and validation:** simulator-derived ground truth, fault injection, reproducible evaluation and independent validation.

A VLA is not a replacement for perception, state estimation, motion planning, a safety controller or product certification.

## 2. Initial model decision

### Primary robotics framework candidate
- **Hugging Face LeRobot:** candidate framework for robotics datasets, policy training, evaluation and rollout workflows. Screen exact software dependencies, versions, licences and origin/control before approval.
- **SmolVLA base (lerobot/smolvla_base):** first VLA candidate for offline/simulation manipulation experiments only. The Hugging Face model card identifies Apache-2.0 and describes multi-view images, robot state and optional language instruction as inputs, with continuous action outputs. This is a 450M-parameter model; it is not a lightweight guarantee for the user's available machine.
- Official documentation says fine-tuning is task/data specific, recommends roughly 50 demonstration episodes as a starting point, and cites approximately four hours on one A100 for a 20k-step run. Therefore, full fine-tuning is **not approved under the current zero-cost compute constraint**. Begin with model-card inspection, small local inference feasibility checks if hardware permits, or free simulation/evaluation that does not require training.

References:
- https://huggingface.co/lerobot/smolvla_base
- https://huggingface.co/docs/lerobot/en/smolvla
- https://github.com/huggingface/lerobot
- https://arxiv.org/abs/2506.01844

### Strict applicability boundary
SmolVLA is a manipulation-oriented VLA candidate. It is **not** selected as a universal model for quadruped locomotion, autonomous road driving, scooter stability, luggage event reconstruction or safety-critical control. No checkpoint is approved for real hardware.

## 3. Product-to-capability map

| Product | Robotics capability families to screen | Initial model disposition |
|---|---|---|
| Coconut Harvest AI | 3D perception, object localization, grasp/approach planning, manipulation, force-aware control | SmolVLA may be a later manipulation baseline only after an articulated harvesting simulator and action-space mapping exist. HOLD. |
| PUI89 Sentinel | Quadruped locomotion, terrain-conditioned control, state estimation, contact-aware recovery, vibration/anomaly perception | Do not use SmolVLA as locomotion policy. Discover and screen quadruped-specific policies separately. HOLD. |
| AI HOME | Indoor mobile navigation, obstacle avoidance, object interaction, human-aware assistance | Separate navigation and manipulation policies; SmolVLA only a possible manipulation baseline. HOLD. |
| AI NOMAD | Mobile navigation, luggage interaction, handling-event reconstruction, multimodal temporal sensor fusion | N01 is an event-reconstruction research topic, not a VLA control task. Keep temporal reconstruction models separate from action policies. HOLD. |
| PUI89 AI Global SUV | Road perception, localization, prediction, planning, vehicle dynamics and safety monitoring | VLA is not an autonomous-driving controller. Use task-specific perception/planning research; no learned actuation authority. HOLD. |
| AI Step-Through Scooter | Rider/road perception, two-wheel state estimation, stability monitoring and hazard assessment | Do not use a VLA for throttle, steering or braking. Keep learned outputs advisory and outside safety-critical control. HOLD. |

## 4. Hugging Face model-search feature requirements

Search and classify models by these capabilities, not just by popularity or the Robotics tag:

- Vision-Language-Action (VLA) / imitation-learning policy
- Robot manipulation and grasping
- Quadruped locomotion / legged control
- Mobile robot navigation and local planning
- 3D perception / spatial representation
- Sim-to-real transfer and domain randomization
- Multimodal sensor fusion (RGB, depth, LiDAR, IMU, force/tactile)
- Temporal action segmentation and event reconstruction
- Offline reinforcement learning / behavior cloning
- Runtime uncertainty, OOD detection and safe abstention
- ROS 2 / simulator integration and documented action/state schemas

For every candidate, record: exact model ID and revision; architecture; parameter count and tensor format; input/output schema and action units; robot embodiment; training data and its rights; code/model/dataset licences separately; provenance and origin/control; dependency tree; hardware/VRAM/RAM requirements; inference latency; training cost; safety limitations; reproducible evaluation evidence.

## 5. Experiment sequence (zero-cost-first)

**R0 — Discover and screen**
- Discover model cards and source repositories.
- Check model, code and dataset licences independently.
- Check provenance and PUI89 origin/control restrictions for model weights, software, tools and infrastructure.
- Confirm supported observation/action schema and target embodiment.
- Reject candidates that require paid services or unapproved dependencies.

**R1 — Simulator contract**
- Select one product task and one simulator; define coordinate frames, timestamps, units, observation schema, action schema and operating envelope.
- Generate synthetic state/geometry labels from simulator state and deterministic physics/rules only.
- Preserve simulator ground truth separately from model predictions. No human labels or pseudo-labels.

**R2 — Baselines**
- Compare deterministic controller / planner, behavior-cloning or small policy baseline, and one eligible pretrained candidate.
- Use identical train/validation/test scenarios and leakage-resistant splits by scene, object configuration, trajectory or environment.
- Evaluate task success, collision/constraint violations, trajectory/action error, robustness to sensor dropout and distribution shift, inference latency and compute/memory use.

**R3 — Ablation and falsification**
- Remove modalities, vary timestamp offsets, inject sensor faults, alter payload/object mass, friction, lighting and geometry within declared ranges.
- Include OOD and insufficient-evidence cases; output UNKNOWN or abstain rather than fabricate confidence.
- Test whether the learned model adds measurable value over simple deterministic baselines.

**R4 — Independent validation gate**
- Reproduce from a clean environment and pinned revisions.
- Require independent review of scenarios, metrics, failures and safety constraints.
- Hardware tests remain separately gated by risk assessment, physical safeguards and explicit approval.

## 6. Safety architecture

- Learned policies do not directly command actuators by default.
- Put a deterministic safety supervisor between policy output and any actuator interface.
- Enforce joint/velocity/force/torque/temperature/tilt/speed/geofence limits as applicable to the product.
- Validate action dimensions, units, timestamps, finite values and bounds; reject malformed, stale or out-of-envelope actions.
- On sensor fault, OOD state, disagreement or insufficient evidence: stop/hold/controlled fallback as defined by the product hazard analysis; expose UNKNOWN.
- No autonomous vehicle steering/braking/throttle, scooter actuation, quadruped recovery or harvesting motion is authorized by this document.

## 7. Current status

| Work item | Status |
|---|---|
| Robotics architecture and product mapping | DOCUMENTED |
| SmolVLA candidate discovery | DISCOVERED |
| SmolVLA model-card licence/IO review | PRELIMINARY SCREEN ONLY |
| Full dependency, provenance and origin/control review | NOT YET VERIFIED |
| Free local hardware feasibility | NOT YET VERIFIED |
| Simulator/task contracts for six products | NOT YET IMPLEMENTED |
| Model download / inference | NOT RUN |
| Fine-tuning / training | NOT RUN |
| Benchmark / ablation / robustness tests | NOT RUN |
| Hardware integration / physical validation | NOT RUN |
| Q1 novelty clearance | NOT CLAIMED |

## 8. Immediate next action

Start with one offline/simulation vertical slice, not six simultaneous hardware integrations. Keep N01 luggage event reconstruction as a separate temporal-sensor research pipeline. Select a manipulation task for the SmolVLA feasibility test only after confirming that an existing free simulator and the available compute can run it without paid resources. If not, retain the model as a screened reference and implement the simulator-grounded baseline first.

**Approval boundary:** this plan documents a screening and experiment direction. It does not approve model weights, data, dependencies, training, deployment, hardware control, product claims or publication novelty.
