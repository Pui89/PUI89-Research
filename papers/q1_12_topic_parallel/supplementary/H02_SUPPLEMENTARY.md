# H02 Supplementary Materials

This file contains material moved from the Main Paper to preserve the eight-page main-article limit without deleting the underlying technical record. It is supplementary, not additional empirical evidence.

## Extended figure set

![Figure 2. Shared 12-topic experimental design](../figures/PUI89_Fig2_Experimental_Design.svg)

![Figure 3. Simulator, sensor model and independent ground-truth separation](../figures/PUI89_Fig3_Simulator_GroundTruth_Separation.svg)

---

## Appendix A — Separation of hazard state, sensor health and evidence sufficiency

Let (h_t) denote the latent physical hazard state, (q_{j,t}) the health/freshness state of sensor (j), and (x_{j,t}) its observation. A useful generative decomposition is
[
x_{j,t}=g_j(h_t,eta_t)+b_{j,t}+epsilon_{j,t},
]
where (g_j) is the sensor response to physical state and nuisance conditions (eta_t), (b_{j,t}) is a fault-dependent bias or stuck component, and (epsilon_{j,t}) is stochastic measurement error. Sensor health (q_{j,t}) must be estimated separately from hazard state (h_t); otherwise a failed sensor may be misinterpreted as evidence of no hazard.

The decision output is (d_tin{	ext{HAZARD},	ext{NO_HAZARD},	ext{UNKNOWN}}). A false-safe error occurs when (h_t) indicates a hazard but (d_t=	ext{NO_HAZARD}). Report this error separately from false alarms. For each threshold policy, report hazard sensitivity, specificity, false-safe rate, evidence-state accuracy, calibration, detection delay and coverage (C=Pr(d_t
e	ext{UNKNOWN})). Risk–coverage curves should compare policies at matched coverage rather than hiding abstention burden.

The present 36,000-record priority run reports 27.41% mean KNOWN coverage and 72.59% UNKNOWN. Conditional latent-outcome sensitivity/specificity cannot be interpreted as unconditional hazard performance. The deterministic simulator's shared construction of inputs and labels also creates a target-reconstructibility risk; the 100% Gaussian NB score requires independent rule perturbation and feature-removal controls. Required baselines include per-sensor thresholds, rule-based fusion, naive/late fusion and an explicit sensor-health estimator. Physical validation requires independently calibrated reference instruments and safe controlled fault injection. These definitions do not upgrade the synthetic experiment to a real-home safety system.

---

## Reviewer-round refinement — evidence sufficiency and sensor-fault logic
Separate latent hazard H, sensor-health state F and evidence sufficiency E. The decision must distinguish hazard, supported no-hazard and insufficient evidence; a failed or unavailable sensor is not evidence that a hazard is absent. Audit whether simulator hazard labels are independently generated from model inputs to exclude target/input coupling. Report sensitivity/specificity conditional on known cases together with known-case coverage, UNKNOWN rate, false reassurance and false alarm rates. The existing high UNKNOWN share means conditional sensitivity/specificity cannot be presented without the coverage burden. Build a fault matrix for dropout, stuck-at, drift, saturation, delay, bias, contradiction and common-mode failure; report results by fault class. Include negative controls with nuisance conditions but no hazard, and contradictory-modality tests where one source is faulty. Calibration must use held-out data and be stratified by fault/hazard class. User-facing output must not imply “safe” when evidence is insufficient. This remains an evidence-assessment aid, not a certified alarm or substitute for smoke/gas detectors. Physical testing should use safe bench stimuli and calibrated sensors, not dangerous hazards in occupied homes.

**Reviewer decision:** Major revision. The dedicated synthetic run is useful but exposes abstention burden and unresolved target/input coupling; complete fusion baselines and bench validation before safety claims.
