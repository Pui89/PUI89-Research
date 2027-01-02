# Independent-style Reviewer Report — V02

**Manuscript:** Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention  
**Review outcome:** Major revision; asynchronous fusion novelty not established.

**Strengths.** The manuscript addresses sensor faults, uncertainty and abstention, and explicitly excludes autonomous steering/braking authority.

**Major issues.** The current fixed simulator eligibility flag is not a learned asynchronous fusion model. Known coverage is low (about 28.06%); high conditional accuracy must be paired with risk–coverage analysis. Real timestamps, clock drift, delayed/out-of-order observations and sensor faults are absent.

**Evidence status.** Ten-seed synthetic baseline only; no real sensor-stream or vehicle validation.

**Required next work.** Implement explicit asynchronous observations, compare timestamp-aware and synchronous baselines, inject delay/jitter/drift/dropout, report risk–coverage and calibration, and validate hardware-in-the-loop.

**Recommendation.** Major revision. Keep novelty and vehicle-safety claims HOLD.
