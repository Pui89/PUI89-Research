# Independent-style Reviewer Report — M02

**Manuscript:** Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults  
**Review outcome:** Major revision; current evidence weak.

**Strengths.** The manuscript distinguishes physical disturbances from sensor faults and includes two-wheel dynamics literature and a bounded safety claim.

**Major issues.** The simplified yaw/fault generator does not represent validated two-wheel/rider/tyre dynamics. Baseline accuracy is about 66.27% and macro-F1 about 65.92%, below majority in two of ten seeds. Fault discrimination, physical signals and independent fault injection remain absent.

**Evidence status.** Ten-seed synthetic simplified model only; no physical stability or fault validation.

**Required next work.** Validate reduced-order dynamics, use counterfactual fault/road perturbations, compare innovation and physics-residual baselines, report event detection/delay/calibration and perform controlled low-speed rig testing.

**Recommendation.** Major revision. No riding safety or actuator-control claim.
