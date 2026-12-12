# PUI89 Shared AI Core — Six Pipeline Families v1.0

**Status: IMPLEMENTED RESEARCH SCAFFOLD + SYNTHETIC METADATA TESTS; NOT A TRAINED MODEL STACK**

## Architecture
One reusable Shared AI Core serves all six products and P01–P12. Product/workstream differences are declarative routes and task contracts, not six duplicated training systems.

## Six pipeline families
1. Video — media inventory, timestamps, frame references, clip/sequence identity and decoding adapter boundary.
2. Segmentation — semantic/instance mask references, class maps, annotation review and quality status.
3. Temporal — monotonic timestamps, sequence grouping, causal windows, track continuity and leakage-resistant future targets.
4. Depth — metric units, calibration references, invalid-depth handling and RGB-depth alignment.
5. LiDAR — point-cloud formats, units, coordinate frames, calibration and point-cloud references.
6. ROS Bag — ROS 2 bag/MCAP/DB3 topic allowlists, topic metadata and optional extraction boundary.

## Shared execution order
- Wave A, parallel foundation: Video + Segmentation + Temporal.
- Wave B: Depth + LiDAR + ROS Bag, while Wave A remains reusable.
- Wave C: Sensor Fusion synchronizes timestamped modality references using explicit skew tolerance and coordinate transforms.
- Experiment runner resolves each P01–P12 task to required shared families. New datasets/models add manifest/adapter records, not duplicated product pipelines.

## Product and topic routing
| Product | Topics | Shared family use |
|---|---|---|
| Coconut Harvest AI | P01, P02 | P01 Video/Segmentation/Temporal; P02 adds Depth/LiDAR |
| PUI89 Sentinel | P05, P06 | P05 all six; P06 Temporal/ROS Bag |
| AI HOME | P03, P04 | P03 Video/Segmentation/Temporal; P04 adds Depth/LiDAR/ROS Bag |
| AI NOMAD | P07, P08 | P07 Video/Segmentation/Temporal/Depth/LiDAR; P08 Temporal/Depth/LiDAR/ROS Bag |
| PUI89 AI Global SUV | P09, P10 | P09 all six; P10 Video/Segmentation/Temporal |
| PUI89 AI Step-Through Scooter | P11, P12 | P11 Video/Segmentation/Temporal/Depth/ROS Bag; P12 Temporal/ROS Bag |

## Controls
- Real assets require TRAIN-READY, SHA-256 and the existing rights/provenance/privacy/origin/Founder gates.
- Synthetic and simulated data remain explicitly separate; synthetic smoke validates metadata wiring only.
- China-origin, China-beneficial-control and China-processing are prohibited.
- No automatic downloads, paid dependencies, cloud GPU, API, Kaggle, Actions dispatch or deployment.
- ROS extraction is not claimed unless ROS 2 libraries and an authorized real bag are present.
- Fusion requires explicit timestamp tolerance and coordinate transforms. Missing modalities, excessive skew or missing transforms are dropped, never guessed.

## Implementation status
Implemented: family contracts, registry, P01–P12 routes, metadata validators, sensor-fusion synchronizer, optional ROS2 adapter boundary, experiment router, backend registration contract, family training-record gates, annotation workflow templates and unit tests.
Not implemented: concrete production video codec/decode backend, segmentation neural model, temporal neural model, metric depth network, LiDAR neural model, complete ROS2 message extraction/clock correction, trainable sensor-fusion network, model weights, GPU backend or secure binary quarantine. Backend interfaces are ready for individually rights-cleared implementations; no backend is falsely marked trained or approved.
Next: add lawful local file loaders and CPU-compatible train/evaluate adapters behind these interfaces; verify package and weight licences before adoption.
