# S02 — Preliminary Novelty and Prior-Art Screening

**Status: G1 HOLD — preliminary screen only, not a legal opinion.**  
**Canonical scope:** distinguish terrain-induced vibration from robot/system anomalies using synchronized dynamics and sensor evidence.  
**Current implementation:** component-level least-squares decomposition of composite vertical acceleration using gait harmonics, contact-impulse templates and a robot-fault basis.

## Prior-art matrix

| Prior work | Established contribution | Overlap with S02 | Implication |
|---|---|---|---|
| Hoffmann, Štěpánová & Reinstein (2014), *Robotics and Autonomous Systems* 62(12), 1790–1798, DOI 10.1016/j.robot.2014.07.006 | Terrain classification for mobile robots using multiple gaits and proprioceptive/inertial sensing | Gait-conditioned vibration/terrain classification | Terrain classification and gait-conditioned sensor interpretation are established |
| Hoepflinger et al. (2010), IEEE ICRA, 2828–2833, DOI 10.1109/ROBOT.2010.5509309 | Haptic terrain classification using joint motor currents and ground-contact forces | Robot-state and contact signals for terrain inference | Multi-sensor terrain inference is established |
| Pookkuttath et al. (2023), *Mathematics* 11(16), 3594, DOI 10.3390/math11163594 | Outdoor mobile-robot condition monitoring with 3D LiDAR and 1D CNN; five vibration-threshold classes; offline and field evaluation | Robot/system condition monitoring and vibration source classification | Broad novelty claims around robot vibration condition monitoring are not defensible |
| Pookkuttath et al. (2023), *Mathematics* 11(18), 3804, DOI 10.3390/math11183804 | IMU and wheel-current-based vibrotactile condition monitoring; distinguishes system- and terrain-induced vibration threshold classes; nine classes and field case studies | Direct overlap with terrain-versus-system vibration attribution | Strong prior art against broad claims of separating terrain and robot/system vibration |

## Potential distinction — not yet cleared

The plausible narrower distinction is **waveform-level component reconstruction** (gait, terrain-contact and robot-anomaly time series) from a single composite acceleration signal plus gait/contact context, rather than classification of threshold-level vibration classes. This may be a substantive difference, but the current paper does not establish novelty or generalization.

## Critical validity issue

The estimator's gait-harmonic, contact-impulse and robot-fault basis templates share the same analytic family as the synthetic generator. The very low component RMSE may therefore reflect a matched-basis inverse-crime effect. The current experiment does not test unseen source waveform families, gait frequencies, terrain spectra, contact dynamics, actuator fault signatures or sensor transfer functions. The main source-attribution classifier is also below majority accuracy in all five seeds.

## Required work before G1

1. Compare the full methods and claims of the two 2023 outdoor-mobile-robot papers against S02's actual waveform-level decomposition.
2. Expand the literature search to vibration source separation, signal decomposition, mobile-robot condition monitoring, gait adaptation, fault diagnosis and uncertainty/abstention.
3. Search patent families and official registers; no complete patent search has been completed.
4. Separate generator and estimator families: hold out waveform shape, frequency, damping, gait phase, contact-impulse timing, actuator dynamics and terrain spectrum.
5. Add fair signal-decomposition baselines and evaluate component-wise error under sensor faults and missing data.
6. Add physical robot measurements with independent source ground truth or a defensible instrumented proxy.
7. Preserve the below-majority classification result and low anomaly recall; do not claim a reliable fault detector.

Do not mark G1 PASS, G6, professor-ready or journal-ready until a substantive contribution and independent validity are established.

## Sources

1. https://www.sciencedirect.com/science/article/abs/pii/S0921889014001477
2. https://ieeexplore.ieee.org/document/5509309
3. https://www.mdpi.com/2227-7390/11/16/3594
4. https://www.mdpi.com/2227-7390/11/18/3804
