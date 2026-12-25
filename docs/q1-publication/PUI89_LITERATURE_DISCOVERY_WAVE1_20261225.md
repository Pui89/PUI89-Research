# PUI89 Literature Discovery — Wave 1 (25 December 2026)

**Scope:** preliminary discovery leads for the 12 canonical research topics only.  
**Status:** DISCOVERED / SCREENING REQUIRED. This is not a completed systematic review, novelty clearance, rights approval, or Q1 assessment.

## Interpretation rules

- Search-result discovery is not equivalent to reading and screening the full paper.
- A DOI, publisher abstract, repository page, or free-to-read page does not establish permission to download, text-mine, adapt figures, or redistribute.
- Record exact bibliographic metadata, version, peer-review status, corrections/retractions, full-text availability, licence, and SHA-256 in the topic evidence ledger before use.
- These are related-work leads, not proof of novelty or a complete search. Search additional indexes and patent claims independently.
- N02 remains **HOLD**. The sources below concern broader thermal/cooling diagnosis and do not establish a luggage-specific research gap.

## Initial candidate leads by canonical topic

| Topic | Candidate lead | Relevance to screen | DOI / source |
|---|---|---|---|
| C01 | Detection of Coconut Clusters Based on Occlusion Condition Using Attention-Guided Faster R-CNN for Robotic Harvesting (2022) | Direct coconut-cluster detection under occlusion; manually acquired image data and supervised labels differ from PUI89's synthetic automatic-GT policy. | [10.3390/foods11233903](https://doi.org/10.3390/foods11233903) · [PMC full-text landing page](https://pmc.ncbi.nlm.nih.gov/articles/PMC9737954/) |
| C02 | A new occlusion-avoidance and dual-view fruit localization method with a 6-DoF manipulator for orchard harvesting (2025) | Directly overlaps occlusion-aware fruit localization and dual-view geometry; compare sensor setup, localization GT, matching and uncertainty. | [10.1016/j.compag.2025.110634](https://doi.org/10.1016/j.compag.2025.110634) |
| S01 | State estimation and traversability map construction method of a quadruped robot on soft uneven terrain (2023) | Quadruped traversability, contact/slip-aware state estimation, terrain parameterization and sensor fusion. | [10.1002/rob.22175](https://doi.org/10.1002/rob.22175) |
| S02 | AI-Enabled Vibrotactile Feedback-Based Condition Monitoring Framework for Outdoor Mobile Robots (2023) | Explicitly separates system-generated and terrain-induced vibration classes using IMU and motor-current signals; close prior work requiring careful differentiation. | [10.3390/math11183804](https://doi.org/10.3390/math11183804) |
| H01 | Privacy-Preserving Non-Wearable Occupancy Monitoring System Exploiting Wi-Fi Imaging (2020) | Non-wearable, identity-free occupancy sensing; assess privacy threat model and whether time-series outputs can still reveal sensitive routines. | [10.3390/mi11040379](https://doi.org/10.3390/mi11040379) |
| H02 | Sensor Failure Detection in Ambient Assisted Living Using Association Rule Mining (2020) | Non-intrusive smart-home sensor fault detection and isolation; compare missing/false events, unknown states and multimodal abstention. | [10.3390/s20236760](https://doi.org/10.3390/s20236760) |
| N01 | Tracer: Taming Anomalous Events with CRFID Tags for Trajectory Management (2013) | Baggage-handling anomalies and item trajectory reconstruction; adjacent rather than direct suitcase-mounted handling-event reconstruction. | [10.1155/2013/148353](https://doi.org/10.1155/2013/148353) |
| N02 | A data-driven approach to simultaneous fault detection and diagnosis in data centers (2021) | Thermal/cooling fault diagnosis using gray-box thermal models and classifiers; adjacent domain only, not proof of novelty for mobile luggage cooling. **Novelty HOLD.** | [10.1016/j.asoc.2021.107638](https://doi.org/10.1016/j.asoc.2021.107638) |
| V01 | Safer this way: Identifying flooded roads for facilitating mobility during floods (2023) | Road/flood situational awareness using radar, flood models and network analysis; compare vehicle-centric visual sensing and road-level risk outputs. | [10.1016/j.jhydrol.2023.130100](https://doi.org/10.1016/j.jhydrol.2023.130100) |
| V02 | Bayesian Multimodal Estimation of Driver Readiness via Adaptive Sensor Fusion for Safety-Critical Driving under Uncertainty (2026) | Adaptive multimodal fusion for asynchronous, noisy and incomplete streams with sensor degradation; adjacent method family for fault-aware vehicle risk. | [10.1016/j.ress.2026.113375](https://doi.org/10.1016/j.ress.2026.113375) |
| M01 | Depth estimation in urban flooding using surveillance cameras and high-resolution LiDAR data (2025) | Perspective camera and LiDAR/DEM projection for street-scale flood depth; compare rider-view geometry and local reference constraints. | [10.1016/j.envsoft.2025.106572](https://doi.org/10.1016/j.envsoft.2025.106572) |
| M02 | A novel crash detection algorithm for two-wheeled vehicles (2021) | Motorcycle crash-like event detection using GNSS and inertial measurements; adjacent to dynamics anomaly detection, but not equivalent to sensor-fault-aware stability estimation. | [10.1109/TIV.2020.3028462](https://doi.org/10.1109/TIV.2020.3028462) |

## Topic coverage and next screening actions

| Topic | Discovery status | Next required action |
|---|---|---|
| C01 | Candidate found | Retrieve lawful full text; compare coconut-specific labels, occlusion taxonomy and evaluation split. |
| C02 | Candidate found | Retrieve lawful full text; compare dual-view geometry, localization error and GT source. |
| S01 | Candidate found | Retrieve lawful full text; map terrain variables, contact model and simulator/physical evidence. |
| S02 | Candidate found | Retrieve lawful full text; compare vibration decomposition, sensor channels and class definitions. |
| H01 | Candidate found | Retrieve lawful full text; inspect privacy analysis and re-identification leakage risk. |
| H02 | Candidate found | Retrieve lawful full text; compare fault taxonomy, missing/false alarms and unknown handling. |
| N01 | Adjacent candidate found | Search luggage/suitcase IMU handling-event reconstruction specifically; do not treat baggage logistics as equivalent. |
| N02 | Adjacent candidate found; HOLD | Expand thermal observer, fan/airflow degradation, portable edge device and energy-aware control prior art; patent review required. |
| V01 | Candidate found | Retrieve lawful full text; compare water-depth evidence, radar/vision modalities and vehicle-specific outputs. |
| V02 | Candidate found | Retrieve lawful full text; compare asynchronous fusion, reliability weighting, fault injection and abstention. |
| M01 | Candidate found | Retrieve lawful full text; compare rider-view versus surveillance view and independent depth GT. |
| M02 | Adjacent candidate found | Search two-wheel stability estimation, roll-angle fault detection and sensor fault isolation separately. |

## What this wave does and does not establish

**Established:** initial related-work leads have been identified for every canonical topic, including adjacent-domain leads where direct matches were not found in this first pass.

**Not established:** complete search coverage, paper counts, screening decisions, source-file availability, reuse rights, novelty, journal quartiles, experimental results, or manuscript readiness.

**Next gate:** create per-topic search logs and screening records; verify bibliographic metadata and source versions; obtain only lawfully accessible files; inspect full text and record evidence page-by-page. Do not advance a topic to novelty clearance until its closest prior art and patent claims have been compared.
