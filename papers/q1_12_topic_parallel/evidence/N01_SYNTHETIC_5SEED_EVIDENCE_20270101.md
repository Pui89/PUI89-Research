# N01 Five-Seed Synthetic Baseline Evidence — 2027-01-01

## Provenance
- Integrated workflow: [53134031750](https://github.com/Pui89/PUI89-Research/actions/runs/53134031750), run 448.
- Workflow commit: 2a29ec0f015f4ca65a8f6bb6731b08682012c02a.
- Artifact ID: 18398989260; ZIP SHA-256: 9cc31f763591d5f39519141bc143901a49b6232c529da93a4fb97c5d207b456a.
- Five seeds × 1,200 records = 6,000 synthetic records.
- Model: standardized nearest-centroid, 11 encoded input features.
- No physical validation.

## Per-seed event-type results
| Seed | Known test records | KNOWN coverage | Accuracy | Macro-F1 | Test groups | Group accuracy (95% bootstrap CI) |
|---:|---:|---:|---:|---:|---:|---:|
| 18901 | 254 | 95.49% | 77.17% | 73.90% | 128 | 76.97% (70.20–83.09%) |
| 28901 | 228 | 95.00% | 74.12% | 61.38% | 127 | 71.21% (63.72–78.41%) |
| 38901 | 245 | 96.84% | 73.06% | 69.84% | 122 | 71.40% (64.06–78.83%) |
| 48901 | 240 | 96.77% | 71.67% | 63.19% | 125 | 74.01% (66.76–80.87%) |
| 8901 | 229 | 95.82% | 75.55% | 73.80% | 120 | 75.12% (67.52–82.11%) |

Across seeds: accuracy 74.31% (SD 2.14 pp); macro-F1 68.42% (SD 5.87 pp); KNOWN coverage 95.98% (SD 0.81 pp). Total KNOWN test records: 1,196. Total independent test scenario groups: 622. All five label-permutation negative controls passed.

Impact-exposure-index regression across seeds: MAE 0.503 (SD 0.018); RMSE 0.639 (SD 0.038). This is error against a synthetic latent index, not calibrated physical impact or damage.

## Critical canonical-scope mismatch
The current N01 generator produces a single event-conditioned feature vector per record, with a timestamp, clock offset, payload estimate, pitch, 3-axis acceleration, angular speed, contact flag and impulse. It does not generate continuous or windowed time series, multiple event boundaries, overlapping events or event sequences. Therefore, the current experiment is static event-type classification, not temporal event reconstruction. G2 for the canonical research question remains HOLD.

## Prior-art implications
- Kavaliauskas et al. (2024), *Applied Sciences* 14(16), 7102, DOI 10.3390/app14167102: accelerometer-based smart impact detector for shipment monitoring.
- Honeywell, EP3181460A1 / EP3181460B1: smart-luggage tracking with accelerometer-based movement/trajectory detection.
- US10365150B2: travel facilitation system including accelerometer-based shock reporting.

These sources establish prior art for smart-luggage accelerometry and shipment-impact monitoring. Novelty must be demonstrated for the precise multi-event, payload/orientation-conditioned temporal reconstruction task, not for impact sensing alone. G1 remains HOLD.
