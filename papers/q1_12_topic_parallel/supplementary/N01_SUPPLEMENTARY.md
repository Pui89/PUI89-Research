# N01 Supplementary Materials

This file contains material moved from the Main Paper to preserve the eight-page main-article limit without deleting the underlying technical record. It is supplementary, not additional empirical evidence.

## Extended figure set

![Figure 2. Shared 12-topic experimental design](../figures/PUI89_Fig2_Experimental_Design.svg)

![Figure 3. Simulator, sensor model and independent ground-truth separation](../figures/PUI89_Fig3_Simulator_GroundTruth_Separation.svg)

---

## Appendix A — Temporal event and impact-exposure definitions

Represent a luggage episode as a synchronized multichannel sequence (X_{1:T}={x_t^{IMU},x_t^{contact},x_t^{aux}}_{t=1}^{T}), with a common time base and explicit sensor timestamp uncertainty. A handling event is (e_k=(c_k,t_k^{start},t_k^{end},r_k)), where (c_k) is the event class and (r_k) contains event-specific physical descriptors such as orientation change or contact impulse. Event reconstruction requires both class and boundary estimates; classifying a single feature row does not reconstruct a sequence.

For a predicted event (hat e_k), report class agreement, onset/offset error, event intersection-over-union in time, sequence edit distance and missed/false event rate. A matching rule between predicted and reference events must be fixed before test evaluation. The event-matching tolerance should be expressed in milliseconds or seconds and justified by the sensor sampling rate and the physical event duration. If clocks differ, record the estimated offset and drift; do not silently resample away synchronization error.

A simulator contact impulse may be defined as (J_k=int_{t_k^{start}}^{t_k^{end}}F_{contact}(t),dt), where (F_{contact}) is available from the simulator's contact solver. If physical force is not measured, an accelerometer-derived proxy must be named as a proxy and must not be reported in Newton-seconds. A normalized exposure index may be defined as (E=sum_k w_{c_k}|J_k|/m), but weights (w_{c_k}) and normalization must be preregistered and validated; this index is not a damage probability.

Evaluation must hold out payload, centre-of-mass, orientation, sensor-placement and handling-surface combinations. Counterfactual pairs should vary sensor fault while keeping the physical event fixed, and vary physical event while holding sensor quality fixed. The earlier static one-record-per-sequence baseline could not estimate temporal boundary error, event overlap or sequence reconstruction. A subsequent synthetic temporal-trajectory run now measures frame-level activity intervals and onset/offset proxies, but still does not evaluate overlapping-event reconstruction, event ordering under ambiguity, independently referenced physical boundaries or real luggage behaviour. This appendix defines the broader estimands; the new synthetic run measures only the explicitly reported subset.

---

## Reviewer-round refinement — temporal reconstruction and impact interpretation
Event classification and temporal reconstruction are different estimands. A reconstruction target should represent each event as (type, start time, end time, confidence and supporting modalities), including overlapping or partially observed intervals. The earlier one-observation-per-sequence baseline could not establish continuous reconstruction; the later temporal synthetic run adds sampled sequences but does not remove the simulator-dependence and physical-reference limitations. Future ground truth should originate from simulator contact logs or synchronized instrumented trials, not from estimator input features. Explicitly model source timestamps, arrival timestamps, clock offset, drift, sampling mismatch, packet loss and latency. Split complete handling sequences so adjacent windows cannot leak across partitions; imputation and alignment parameters must be fitted on training data only. Report event-level precision/recall/F1 at a declared temporal-overlap tolerance, onset/offset error, event ordering and impact-exposure regression separately. Compare threshold rules, change-point or hidden-state baselines and a non-temporal classifier. Bootstrap independent sequences, not overlapping windows. An acceleration/contact impulse measures exposure under a defined sensor model; it does not prove contents were damaged. Damage claims require independent inspection or fragile-item ground truth.

**Reviewer decision:** Major revision. Current evidence supports event-conditioned synthetic classification/regression, not continuous temporal reconstruction or damage diagnosis.

---

## Appendix B — Ten-seed synthetic temporal experiment (2027-01-03)

### B.1 Frozen execution design

Ten seeds (8901, 18901, 28901, 38901, 48901, 58901, 68901, 78901, 88901 and 98901) each generated 600 N01 trajectories. Each trajectory contained 120 frames at 50 ms sampling. Total generation was 6,000 trajectories and 720,000 frames. The frozen trajectory-level partition contained 420 training, 90 validation and 90 test trajectories per seed. All ten split-leakage checks passed.

Inputs used for event classification were summaries of three-axis acceleration, angular speed, contact-event observations and contact impulse. Feature standardization used training data only. The nearest-centroid and Gaussian Naive Bayes models were compared with a majority-class baseline. The permutation negative control used 20 group-level training-label permutations per seed. A fixed threshold of 0.25 was used for frame-level activity reconstruction; this threshold was not fitted to physical calibration data.

### B.2 Per-seed results

| Seed | Nearest-centroid accuracy | Macro-F1 | Frame F1 | Frame recall | Onset MAE (s) | Offset MAE (s) | Negative control |
|---:|---:|---:|---:|---:|---:|---:|---|
| 8901 | 0.9444 | 0.9367 | 0.7664 | 0.6213 | 0.0433 | 0.0607 | PASS |
| 18901 | 1.0000 | 1.0000 | 0.7840 | 0.6447 | 0.0493 | 0.0669 | HOLD |
| 28901 | 0.9667 | 0.9636 | 0.7418 | 0.5896 | 0.0409 | 0.0636 | PASS |
| 38901 | 0.9778 | 0.9777 | 0.8220 | 0.6978 | 0.0456 | 0.0619 | PASS |
| 48901 | 0.9889 | 0.9876 | 0.7855 | 0.6468 | 0.0403 | 0.0653 | PASS |
| 58901 | 0.9556 | 0.9521 | 0.7907 | 0.6538 | 0.0435 | 0.0649 | PASS |
| 68901 | 0.9667 | 0.9624 | 0.8099 | 0.6806 | 0.0437 | 0.0620 | PASS |
| 78901 | 0.9889 | 0.9882 | 0.7670 | 0.6221 | 0.0472 | 0.0674 | PASS |
| 88901 | 0.9889 | 0.9915 | 0.7805 | 0.6400 | 0.0397 | 0.0664 | PASS |
| 98901 | 0.9889 | 0.9907 | 0.7512 | 0.6015 | 0.0569 | 0.0757 | PASS |

### B.3 Aggregate metrics

Nearest-centroid accuracy was 0.97667 (sample SD 0.01772; 95% seed-level t interval 0.96399–0.98935) and macro-F1 was 0.97505 (SD 0.02045; interval 0.96042–0.98968). Gaussian Naive Bayes accuracy and macro-F1 were both 1.000 across all ten seeds. Majority accuracy was 0.15889 (SD 0.03554; interval 0.13346–0.18432).

Frame precision was 1.000, recall 0.63981 (SD 0.03323; interval 0.61604–0.66359) and F1 0.77990 (SD 0.02464; interval 0.76228–0.79752). Event-sequence detection recall under the threshold rule was 0.82222 (SD 0.04506; interval 0.78999–0.85445). Mean onset MAE was 0.04505 s (SD 0.00517; interval 0.04136–0.04875) and offset MAE was 0.06548 s (SD 0.00425; interval 0.06244–0.06852).

Nearest-centroid accuracy under additive standardized feature noise was 0.98111 (SD 0.01576) at sigma 0.25, 0.95556 (SD 0.02283) at sigma 0.50 and 0.89667 (SD 0.03851) at sigma 1.00. Under a global +1 training-standard-deviation feature shift it was 0.81778 (SD 0.04294). These are synthetic feature perturbations, not calibrated sensor-fault experiments.

### B.4 Failure analysis and interpretation

The negative-control gate passed in nine of ten seeds; seed 18901 failed and remains an unresolved blocker. Gaussian Naive Bayes achieved a perfect score in all ten seeds. Together, these observations suggest that the event-conditioned synthetic generator may create overly separable class signatures. A high score against the generator's own labels is therefore not evidence of real-world event recognition.

The threshold-based frame detector is not a learned temporal model. Its threshold is uncalibrated, and 100% event-sequence detection recall coexists with 77.73% frame recall, meaning parts of event intervals are missed. Onset and offset errors are measured only against synthetic frame labels sampled at 50 ms.

### B.5 Evidence provenance and SHA-256

The source evaluator is archived at `research_tools/n01_temporal_10seed_eval.py`. The initial aggregate JSON was superseded after the frame-level metrics failed to reproduce from the archived evaluator. The reproduced artifact is `PUI89_N01_Temporal_10Seed_Evidence_REPRODUCED_20270103.json`, SHA-256 `755e796045ad5ab2f8cb731a03b9e0669a7e0e71c034f810197c7f14775ba2b2`. The JSON evidence artifact itself and all raw per-seed trajectory datasets must be archived with the final reproducibility bundle before submission. The aggregate hash verifies file identity, not data correctness or independent replication.

**Supplementary decision:** N01 remains SCIENTIFIC HOLD. No independent simulator, real luggage recordings, calibrated physical force reference, damage labels or external validation are present.
