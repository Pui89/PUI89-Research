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

Evaluation must hold out payload, centre-of-mass, orientation, sensor-placement and handling-surface combinations. Counterfactual pairs should vary sensor fault while keeping the physical event fixed, and vary physical event while holding sensor quality fixed. The current one-record-per-sequence dataset cannot estimate temporal boundary error, event overlap or sequence reconstruction. This appendix defines the required future estimands; it does not claim they have been measured.

---

## Reviewer-round refinement — temporal reconstruction and impact interpretation
Event classification and temporal reconstruction are different estimands. A reconstruction target should represent each event as (type, start time, end time, confidence and supporting modalities), including overlapping or partially observed intervals. One observation per sequence cannot establish continuous reconstruction. Future ground truth should originate from simulator contact logs or synchronized instrumented trials, not from estimator input features. Explicitly model source timestamps, arrival timestamps, clock offset, drift, sampling mismatch, packet loss and latency. Split complete handling sequences so adjacent windows cannot leak across partitions; imputation and alignment parameters must be fitted on training data only. Report event-level precision/recall/F1 at a declared temporal-overlap tolerance, onset/offset error, event ordering and impact-exposure regression separately. Compare threshold rules, change-point or hidden-state baselines and a non-temporal classifier. Bootstrap independent sequences, not overlapping windows. An acceleration/contact impulse measures exposure under a defined sensor model; it does not prove contents were damaged. Damage claims require independent inspection or fragile-item ground truth.

**Reviewer decision:** Major revision. Current evidence supports event-conditioned synthetic classification/regression, not continuous temporal reconstruction or damage diagnosis.
