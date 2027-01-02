# Internal Reviewer Report — H02

**Manuscript:** Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment  
**Review outcome:** Major revision; scientific, safety and novelty HOLD.

**Strengths.** The work distinguishes a deterministic three-state evidence assessment from a separate binary latent-hazard prediction task. The supervised target is simulator-only latent hazard truth held outside model inputs. The current tests explicitly check that latent truth is not exposed through `_features()` and that the H02 target remains available when the evidence state is UNKNOWN.

**Major issues.**
1. Operational evidence coverage remains low: approximately 27.41% KNOWN and 72.59% UNKNOWN. Conditional evidence-rule sensitivity/specificity must always be reported with this abstention burden.
2. The learned classical baselines predict latent hazard across KNOWN and UNKNOWN evidence states; they do not produce an end-to-end three-state decision. Binary latent-hazard accuracy must not be described as operational evidence-state performance.
3. Removing direct target leakage does not establish independence from the generator's causal structure. All current data derive from one synthetic generator; independent-generator and held-out mechanism-transfer tests remain absent.
4. Matched-coverage per-sensor, naive OR and sensor-majority comparators, a complete risk–coverage/selective-risk analysis, and physical sensor-fault trials remain incomplete.
5. No real-home validation, independent physical ground truth, safety certification, novelty clearance or independent external review is established.

**Evidence status.** Ten-seed synthetic-only execution: 36,000 records. Nearest-centroid mean accuracy 85.96% (SD 1.38 percentage points), macro-F1 85.35% (SD 1.46 pp); Gaussian Naive Bayes mean accuracy 82.60% (SD 1.13 pp). The deterministic evidence rule's mean KNOWN coverage is 27.41% (SD 0.66 pp). These are conditional synthetic results, not physical or real-home performance.

**Required next work.** Freeze a confirmatory estimand and cost model; implement independent matched-coverage fusion baselines; evaluate risk–coverage and false-safe risk; vary generator mechanisms independently; verify all source-to-claim references; conduct calibrated physical sensor-bench tests if claims extend beyond the synthetic envelope; obtain independent human review.

**Recommendation.** Major revision. Do not present H02 as a certified safety detector or replacement for certified alarms.
