# PUI89 Temporal, Sensor-Fusion and OOD Utilities

**Status:** Implemented in source; tests authored but not executed here.

## Timestamp alignment
`align_nearest` aligns sorted timestamped streams to a reference stream within a caller-specified tolerance. Each source sample is consumed at most once. Unmatched measurements remain UNKNOWN/None; the utility never fabricates sensor values.

## Sensor consistency
`sensor_consistency` compares at least two already-calibrated scalar readings. It does not perform calibration, coordinate transforms, synchronization on hardware, or safety decisions. A single reading returns UNKNOWN.

## Numeric OOD screening
`fit_numeric_reference` records mean, standard deviation and observed range from a reference set. `score_numeric_ood` flags values outside the observed range or beyond a configurable absolute z-score. This is a transparent baseline, not a validated statistical guarantee or learned OOD detector.

## Limits
- Timestamp alignment is nearest-neighbour only; it is not a substitute for clock synchronization or physical sensor calibration.
- Numeric OOD screening is intended as a baseline for ablation and stress tests.
- UNKNOWN is preserved where evidence is insufficient.
- No sensor hardware, ROS middleware, pretrained model or external dependency is installed.
