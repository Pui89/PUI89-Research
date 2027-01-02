# Independent-style Reviewer Report — N01

**Manuscript:** Luggage Handling-Event Reconstruction from Multimodal Sensor Data  
**Review outcome:** Major revision; title-level temporal claim not yet demonstrated.

**Strengths.** The work combines inertial/contact observations and explicitly distinguishes impact exposure from proof of damage. It includes synthetic event-conditioned experiments and discusses leakage risks.

**Major issues.** One observation per sequence does not establish continuous temporal reconstruction. Event boundaries, clock drift, asynchronous streams, packet loss and physical ground truth are not yet evaluated. Damage inference is outside the current evidence.

**Evidence status.** Five-seed synthetic event-conditioned experiment with 6,000 records; not a continuous temporal reconstruction benchmark and no physical baggage trial.

**Required next work.** Sequence-level event intervals, independent contact-log ground truth, timestamp perturbations, event onset/offset metrics, grouped sequence splits and damage claims excluded unless independently measured.

**Recommendation.** Major revision. Reframe the current evidence as event-conditioned synthetic classification/regression.
