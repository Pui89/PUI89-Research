# PUI89 N01 — Internal Adversarial Review

**Canonical topic:** N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Review date:** 2027-01-03  
**Review basis:** Current manuscript and `N01_TEMPORAL_10SEED_EVIDENCE_20270102.md`, canonical registry.  
**Review type:** Internal evidence-based review; not independent peer review or novelty clearance.

## Disposition

**MAJOR REVISION — not advisor-ready as a completed paper.** The new temporal trajectory experiment materially supersedes the older one-record-per-sequence critique, but one negative-control gate failed and the near-perfect model scores expose a generator-separability risk.

## Verified temporal experiment

- Ten deterministic seeds; 600 trajectories per seed; **6,000 trajectories** total.
- Each trajectory contains 120 frames at 20 Hz; **720,000 frames** total.
- Complete-trajectory group split frozen at 70/15/15; 90 held-out test trajectories per seed.
- 25 observable IMU/contact features; target labels, onset/offset, payload metadata and GT fields excluded from model inputs.
- Nearest-centroid sequence accuracy **97.67% ± 1.77 pp**, macro-F1 **97.50% ± 2.05 pp**.
- Gaussian Naive Bayes accuracy **100.00%** across all seeds; this is a warning signal, not evidence of deployable performance.
- Frame precision **100.00%**, recall **77.73%**, F1 **87.46%**; onset MAE **45.1 ms**, offset MAE **65.5 ms**.
- Negative-control gate: **9/10 seeds passed; seed 18901 failed** because permutation mean accuracy was 19.11%, above the predeclared 18.89% bound. The threshold was not relaxed; overall experiment status remains HOLD.
- Synthetic Gaussian noise and global-shift stress tests are documented.

## Major scientific issues

1. **Negative-control failure:** retain seed 18901 as HOLD. Do not average away or relax the gate.
2. **Generator separability / inverse-crime risk:** 100% Gaussian NB and very high nearest-centroid scores suggest the event templates may be too easily reconstructed from observable features.
3. **Independent-generator validation absent:** the benchmark has not been reproduced with a separately implemented event simulator or an independently generated source of sensor signals.
4. **Incomplete asynchronous sensing:** per-sensor clocks, drift, jitter, packet dropout and sensor faults have not been tested in the temporal trajectories.
5. **Physical coupling absent:** payload mass/orientation are not yet validated as physically coupled to inertial/contact responses; no calibrated luggage experiment exists.
6. **Baseline fairness:** matched IMU-only, contact-only, late-fusion and threshold baselines remain incomplete.
7. **Scope boundary:** event/impact exposure does not prove physical luggage damage; damage inference requires independent damage ground truth.
8. **Novelty and references:** systematic claim-level literature/patent review and full DOI/source audit remain incomplete.

## Required correction before advisor-ready release

- Keep the failed seed visible and the overall experiment HOLD.
- Add a second independently implemented generator and cross-generator evaluation before interpreting high scores as generalizable.
- Add clock drift/jitter/dropout and sensor-fault experiments, preserving trajectory-level group splits.
- Compare matched IMU-only, contact-only, late-fusion and simple threshold baselines.
- Report event-boundary metrics with the 20 Hz temporal resolution limitation.
- Narrow all conclusions to the tested synthetic generator and parameter envelope.

## Advisor discussion questions

1. Does the current evidence support retaining the stronger “event reconstruction” framing, or should the title/claim be narrowed until independent generator validation passes?
2. Is a second independent simulator the most decisive falsification test for the perfect Gaussian NB result?
3. Which asynchronous fault model and event-boundary tolerance should be prespecified for the next experiment?

**Negative-control gate: HOLD · G6: NOT PASSED · Classification: MAJOR REVISION · Q1 submission: NOT READY**
