# C01 — Advisor Briefing Sheet

**Canonical title:** Automatic Coconut Appearance-Group Classification under Visual Variations  
**Disposition:** **ADVISOR-READY WITH DISCLOSED LIMITATIONS**  
**Document status:** DRAFT FOR ADVISOR REVIEW — NOT YET JOURNAL SUBMISSION READY  
**Evidence basis:** Synthetic-only RGB benchmark; 6,000 images; five seeds; 1,200 object groups; group-disjoint splits and nuisance-specific holdouts.

## Research question

Can a deterministic, multi-view synthetic benchmark support reproducible classification of four operational external-appearance groups under controlled visual nuisance variation, while keeping those labels distinct from biological maturity and harvest readiness?

## Main result

The image-only HSV-histogram RBF-SVM achieved 68.92% pooled accuracy and 68.21% macro-F1. Performance fell to 51.51% on unseen synthetic backgrounds and 55.43% under the declared occlusion holdout. The overlay ablation did not show a statistically resolved improvement. These results demonstrate a measurable synthetic benchmark with substantial nuisance sensitivity—not a field-ready classifier.

## What is supported

- 6,000 synthetic 96×96 RGB images; 1,200 object groups × five views; four balanced rule-defined labels.
- Group-disjoint 3,600/1,200/1,200 train/validation/test split.
- Independent decode, hash, ID, group-split and deterministic-label checks documented.
- Group-bootstrap uncertainty and four nuisance-specific held-out conditions reported.
- Privileged structured-parameter models are separated from the image-only baseline.

## What is not established

- No real coconut/orchard images, external orchard test, or sim-to-real transfer.
- No independent evidence that the four synthetic appearance groups are operationally useful.
- No novelty clearance; coconut appearance/maturity classification and synthetic agricultural vision have direct prior art.
- No complete systematic review, full reference audit, or journal-specific compliance.
- No claim about biological maturity, quality, harvest readiness, or safe harvesting.

## Advisor decisions requested

1. Is the four-group external-appearance construct scientifically useful and sufficiently distinct from maturity/quality grading?
2. Is the benchmark/protocol contribution defensible against the identified coconut appearance/texture prior art?
3. Which next experiment is most decisive: independent second renderer or a small rights-cleared real-orchard external test?
4. Should the paper be positioned as a benchmark/protocol study rather than a deployable classifier?

## Recommendation

Send the current full manuscript to อ.โอ for scientific critique now, with the novelty and construct-validity questions explicitly open. Do not submit to a journal or claim Q1 readiness.

**G1 novelty: HOLD · G6: NOT PASSED · Journal submission: NOT READY**
