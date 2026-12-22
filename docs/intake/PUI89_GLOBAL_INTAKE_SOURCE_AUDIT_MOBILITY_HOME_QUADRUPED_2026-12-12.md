# PUI89 Global Intake Source Audit — Mobility, Home Robotics and Legged-Robot Sensors — 2026-12-12

## New source leads

This extension adds three cross-product candidates to the global queue. It prioritises real-world mobility video, indoor RGB-D interaction data and quadruped proprioceptive signals. The candidate status is not permission to download or train.

| ID | Source | Decision | Relevant products | Gate still open |
|---|---|---|---|---|
| INT-052 | Visaitech Mixed-Traffic Vehicle Detection Dataset v0.1 | CONDITIONAL | Scooter, SUV, Shared AI Core | Verify raw-clip licence scope, source-video rights, privacy and full file inventory |
| INT-053 | Homes of New York (HoNY) / Dobb·E | HOLD | AI HOME, AI NOMAD transfer, Shared AI Core | Exact dataset licence, commercial training rights and household privacy/consent |
| INT-054 | QCAT Legged Robot Classification Dataset (CSIRO DyRET) | CONDITIONAL | Sentinel M4, Shared AI Core | Original file inventory, units, sampling rates, labels and provenance |

## Source evidence

- INT-052 — https://huggingface.co/datasets/visaitech/vehicle-mixed-traffic-detection  
  The dataset card describes 293 annotated frames from six source videos, with an additional 203 raw clips reported at approximately 12 GB. It lists pedestrian, two-wheel, three-wheel and four-wheel traffic classes and declares CC BY 4.0. Sample imagery is described as having faces and plates pixelated. The full licence scope and contributor/source-video rights must be checked before any media copy.
- INT-053 — https://dobb-e.com/  
  The official Dobb·E project page describes Homes of New York as 13 hours, 5,620 trajectories and approximately 1.5 million frames across 22 homes and 216 environments, with RGB/depth video and gripper-action annotations. The exact dataset licence was not established in this review; therefore HOLD.
- INT-054 — https://researchdata.edu.au/qcat-legged-robot-classification-dataset/1606263  
  Research Data Australia describes a CSIRO DyRET quadruped dataset with four-leg force sensing and IMU measurements and states CC BY 4.0. It is sensor time-series data, not image/video data.

## Product relevance and limits

- INT-052 can support mixed-traffic object and road-user perception research for the scooter and SUV. It does not establish rider-view performance, warning lead time or vehicle safety. The raw clips are unannotated and must not be assumed covered by the same rights as the preview frames until verified.
- INT-053 can support indoor visual-context and action-observation research for HOME. It depicts private homes, so privacy, participant consent, retention and property-layout sensitivity are central. Household gripper actions are not navigation or mobile-assistant labels.
- INT-054 can support Sentinel M4 research on contact/force and inertial signals. It contains no stated RGB/video, and DyRET platform measurements do not validate PUI89 Sentinel hardware or recovery behaviour.

## Execution result

| Activity | Result |
|---|---:|
| New candidates catalogued | 3 |
| Media/sensor bytes downloaded in this audit | 0 |
| Quarantine files | 0 |
| SHA-256 hashes | 0 |
| Annotation approved | 0 |
| Training approved | 0 |
| Training runs | 0 |

## Controls

- All candidates remain metadata-stage only; download authorization NO and training authorization NO.
- CC BY 4.0 is commercial-use-compatible in principle, but the exact files, rights holder, third-party material, attribution, privacy and permitted training purpose must still be verified.
- No-cost means no purchase, subscription, paid API, cloud GPU or paid storage. Avoid wholesale downloads.
- China-origin media remains eligible if its exact rights and privacy gates pass. China-origin or China-controlled technology, models, weights, compute, hardware, sensors and robots remain excluded.
- Do not treat cross-domain transfer data as target-product ground truth.
