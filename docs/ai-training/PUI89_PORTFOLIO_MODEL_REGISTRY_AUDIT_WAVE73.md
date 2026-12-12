# PUI89 Portfolio Model Registry Audit — Wave 73
**Date:** 2026-12-12  
**Scope:** Six active product repositories, PUI89 Shared AI Core and PUI89 Research.

## Canonical Shared AI Core register
The current PUI89-Shared-AI-Core/config/pui89_shared_ai_model_registry.v1.json contains **12 topic-specific model design records** (two per product). The register status is PROPOSED_MODEL_DESIGNS_NOT_TRAINED.

| Product | Topic IDs | Canonical task models | Implementation status |
|---|---|---|---|
| Coconut Harvest AI | C01–C02 | Maturity classification; fruit detection/range/3D localisation | C01 limited baseline available; C02 not implemented |
| PUI89 Sentinel | S01–S02 | Multimodal terrain state estimation; temporal balance event prediction | Not implemented |
| AI HOME | H01–H02 | Identity-free indoor perception; indoor traversability/safe-hold | Not implemented |
| AI NOMAD | N01–N02 | Wheel-terrain interaction; traversability/mobility-failure prediction | Not implemented |
| PUI89 AI Global SUV | V01–V02 | Multimodal temporal road world model; evidence-conditioned OOD/calibration | Not implemented |
| PUI89 AI Step-Through Scooter | M01–M02 | Flood segmentation/depth estimation; action-conditioned two-wheeler world model | Not implemented |

All 12 canonical records currently state training_status=NOT_TRAINED; no trained checkpoint or experiment ID is recorded. The C01 limited baseline is code availability, not a trained model or verified real-image performance.

## Shared model candidates
PUI89-Shared-AI-Core/config/pui89_model_candidate_registry.v1.csv contains **20 candidate families**:
- External families MC001–MC014: RF-DETR, Florence-2, SAM 2, DINOv2, Detectron2, Torchvision ResNet, MobileNetV3, Faster R-CNN, Mask R-CNN, Keypoint R-CNN, DeepLabV3, DocTR, TrOCR and Intel Anomalib.
- PUI89-proposed architectures MC015–MC020: TCN, Temporal Transformer, Sensor Fusion Network, Metric Depth and Range Network, Uncertainty/OOD/Abstention Heads, and Anomaly/Change Detection.

These are candidate families, not 20 admitted or trained models. The external candidates remain LICENSE_REVIEW_REQUIRED; the PUI89 architectures remain PUI89_DESIGN_PROPOSED. Every candidate is subject to exact code/weight licence, origin/control, commercial-use, dependency and compute review. Pretrained weights remain disallowed by the current shared registry policy; random initialisation or PUI89-trained weights only.

## Product-repository model/adapter files found in the current main trees
These paths are implementation modules/adapters, not evidence of trained weights or completed perception tasks.

| Product repository | Existing model-related paths found |
|---|---|
| Pui89/Coconut-Harvest-AI | pui89_models/coconut_maturity.py; pui89_models/hf_vision.py; pui89_models/smolvla.py; src/coconut_harvest_robot/action_model.py; config/advanced_models.yaml; config/ai_stack.yaml |
| Pui89/PUI89-All-Terrain-Inspection-Robot | pui89_models/hf_vision.py; config/models.yaml; config/model_registry.example.json; docs/MODEL_REGISTRY.md |
| Pui89/AI-Home-Safety-Robot | pui89_models/hf_vision.py; pui89_models/pui89_shared_core_v01.py; pui89_perception/indoor.py |
| Pui89/AI-Mobile-Assistant-Robot | pui89_models/hf_vision.py |
| Pui89/PUI89-AI-Global-SUV | pui89_models/hf_vision.py |
| Pui89/AI-Step-Through-Scooter | pui89_models/hf_vision.py |

These modules are not a complete unified model registry. Do not infer that each module is a separate trained model; wrappers and shared adapters may appear in multiple repositories.

## Shared capability coverage
The Shared AI Core capability-to-test register defines 8 capability families × 6 products = 48 allocations. This is a requirements/test allocation register, not 48 implemented or validated models. The current register status is REFERENCE_IMPLEMENTED_WITH_UNVERIFIED_TESTS; individual test statuses are not run/not validated.

## Perception task coverage
The PUI89 Research register defines 12 Q1 workstreams (P01–P12), two per product. A separate portfolio audit defines 120 lower-level perception task specifications (20 per product, 10 per workstream). These are task specifications and evidence requirements, not 120 model implementations.

## Execution status and required work
- Canonical Shared AI Core model designs: 12.
- Candidate model families: separate catalogue; not admitted or trained.
- Product model/adapter modules: present in repositories; inventory above is a path audit, not trained-model count.
- Approved real-data datasets: 0 verified in the current training-preflight status.
- Approved training manifests: 0.
- Real-data training runs: 0.
- Real-data evaluation runs: 0.
- Physical product validation: NOT YET VERIFIED.

## Implementation rule
Every model record must link to one or more P01–P12 task IDs, input modality schema, exact code and weight licence, non-China origin/control evidence, training adapter, approved asset subset IDs, group split, experiment approval, run ID, checkpoint hash and evaluation report. A candidate is not promoted to IMPLEMENTED, TRAINED, EVALUATED or VALIDATED without those artifacts.
