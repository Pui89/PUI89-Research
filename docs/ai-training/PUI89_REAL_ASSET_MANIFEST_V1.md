# PUI89 Real Asset Manifest v1

Schema: `schemas/pui89-real-asset-manifest-v1.schema.json`

This schema defines the minimum per-asset evidence record for real-media experiments across all six products and P01–P12. It covers asset identity, topic/product mapping, asset type, HTTPS provenance, source/control/beneficial-owner/processing countries, access evidence, licence and rights evidence, commercial-use/AI-training/adaptation permissions, privacy and annotation review, SHA-256, size, grouped split and annotation QC.

## Required operating rules

- Treat the schema as a structural contract, not legal approval. The asset intake gate remains authoritative for country/access screening.
- Country fields must be reviewed separately. China-origin, China-controlled, China beneficial ownership, or China processing is REJECT under PUI89 policy. Do not rely only on the schema's enumerated country values.
- `train`, `validation`, and `test` must be split by `group_id` (for example, source video, capture session, orchard/room/route, vehicle trip, robot mission or sensor bag) to prevent leakage. Never place one group in multiple splits.
- Every file must be hashed from the acquired bytes. A declared SHA-256 value without a verified hash is not evidence.
- A valid manifest does not override source terms, privacy review, human annotation QC, zero-cost compute requirements or Founder approval.
- `founder_training_approval` must remain false/absent until the Founder has explicitly approved the specific manifest and evidence package. The schema's `true` value is only for a final approval-bearing manifest; do not populate it speculatively.
- No assets are currently represented as acquired, quarantined, train-ready or trained by adding this schema.

## P01–P12 topic map

| Topic | Product | Data emphasis |
|---|---|---|
| P01 | Coconut Harvest AI | Coconut bunch maturity/state images and timestamped clips |
| P02 | Coconut Harvest AI | Bunch instance masks, calibrated depth and 3D localization |
| P03 | AI HOME | Identity-free indoor hazard images/video and masks |
| P04 | AI HOME | Indoor navigation video, depth, LiDAR and synchronized ROS 2 |
| P05 | Sentinel | Terrain, obstacle, slip and recovery sensor sequences |
| P06 | Sentinel | Time-series stability and recovery events |
| P07 | AI NOMAD | Floor/terrain traversability, depth and point clouds |
| P08 | AI NOMAD | Wheel/terrain interaction and failure-event sequences |
| P09 | AI Global SUV | Road-scene temporal hazards and synchronized vehicle sensors |
| P10 | AI Global SUV | Evidence-conditioned risk labels and uncertainty annotations |
| P11 | AI Step-Through Scooter | Flood scenes, depth measurements and water-hazard labels |
| P12 | AI Step-Through Scooter | Action-conditioned scooter state and future-state sequences |

## Execution status

Schema and documentation are IMPLEMENTED. They have NOT YET BEEN VALIDATED by an executed JSON Schema validator or populated with real assets. Real-data training remains CLOSED.
