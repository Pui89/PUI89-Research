# H02 G1 focused primary-source appraisal — 2026-12-18

Status: **G1 HOLD — very high collision risk; no Novelty PASS.**

This addendum records a focused appraisal of three primary sources inspected on 2026-12-18. It does not claim exhaustive literature coverage or a completed systematic review.

## 1. Cost-Aware Conformal Learning for Reliable Accident Detection Under Exchangeability Violations (Mustafa et al., Sensors 2026, 26(22), 7125; DOI: 10.3390/s26227125)

**Inspection:** Open full article, including abstract, introduction, related work, methods overview, results/discussion excerpts and dataset/method details.

**Collision:** Directly covers safety-oriented classification with uncertainty, cost-sensitive decisions and abstention/review. The paper explicitly uses accident/normal/review outcomes, asymmetric cost allocation, class-conditional conformal prediction, duplicate-controlled evaluation, temporal drift and uncertainty. Its reported evaluation measures missed accidents, false alerts, coverage and human review.

**Implication:** H02 cannot claim novelty merely from three-way outputs (hazard/no-hazard/insufficient evidence), abstention, asymmetric safety costs, conformal calibration, coverage-risk trade-offs, or evaluation under distribution shift. The application domain differs, but the decision-policy formulation substantially overlaps.

**Potential residual distinction:** evaluator-separated hazard-state and fault-state ground truth, combined with explicitly modeled common-cause sensor failures in a smart-home hazard benchmark. This remains a hypothesis, not a demonstrated gap.

## 2. A Risk Evaluation Framework in System Control Subject to Sensor Degradation and Failure (Yuan et al., Sensors 2024, 24(5), 1550; DOI: 10.3390/s24051550)

**Inspection:** Open full article, including methods, scenario equations, case study and multi-sensor failure section.

**Collision:** The framework already links sensor degradation/failure to decision errors and quantified risk; it generates fault scenarios, simulates model decisions, applies consequence/loss matrices, and evaluates combinations of multiple simultaneous sensor failures. It explicitly extends beyond single faults to pairs and higher-order simultaneous failures.

**Important limitation in the prior work:** The risk prediction equations assume independent sensor failure events. The case study uses a fixed-input/fixed-output access-control classifier and specific photoelectric sensor failure modes. The paper does not establish the H02-specific combination of smart-home hazard-state truth, evaluator-only fault truth, and common-cause dependencies.

**Implication:** H02 cannot claim novelty for simulated sensor failures, multi-sensor failure combinations, risk quantification, loss matrices, or ranking sensor-failure impacts. A common-cause dependency model may be a narrower distinction, but must be compared against common-cause failure and dependency-aware fusion literature.

## 3. Multi-sensor fault detection and correction for automated IAQ monitoring in smart buildings through attention-aware autoencoders with spatial prediction module (Tariq et al., Journal of Building Engineering 96, 110573, 2024; DOI: 10.1016/j.jobe.2024.110573)

**Inspection:** Publisher full-text page and accessible abstract, introduction, methods/section snippets and conclusion; publisher marks full PDF as organization/purchase access, so the complete results tables and full limitations were not independently inspected.

**Collision:** Direct smart-building overlap: multi-sensor failures, attention-based denoising autoencoder + GRU, fault detection/identification/reconstruction, and downstream ventilation-control assessment. The paper specifically motivates simultaneous/multiple sensor failures and shows why reconstruction using other sensors can fail when several fail together.

**Implication:** H02 cannot claim novelty for smart-building context, multi-sensor failures, attention-based fusion, sensor fault diagnosis, or connecting sensor validation to downstream building control. The full article remains a required source before final rejection/ reframing.

## G1 synthesis

The broad H02 direction — multimodal home hazard detection under sensor faults with uncertainty, cost-sensitive decisions and abstention — is highly crowded. The inspected sources independently cover:
- smart-building multi-sensor fault detection and downstream control (Tariq et al., 2024);
- decision-risk quantification under single and simultaneous sensor failures (Yuan et al., 2024);
- safety-critical cost-aware conformal decisions with abstention, coverage and missed-event/false-alert trade-offs (Mustafa et al., 2026).

Combined with the earlier H02 collision checkpoint (including SAFIRE, SAFE, dependency-aware conformal fusion and fire-risk sensor fusion), these findings do **not** support Novelty PASS.

### Decision
**HOLD / REFRAME OR REJECT — not approved as a first-paper novelty claim.**

Do not start implementation, training or experiments on the current H02 formulation.

### Final narrow check before disposition
Only one bounded check remains justified: inspect the full results/limitations of Tariq et al. if accessible, and compare the proposed evaluator-separated hazard/fault truth plus common-cause dependency benchmark against the primary studies cited by the 2026 Keleti review and dependency-aware conformal fusion work. If those sources already cover the same joint contribution, reject H02 rather than renaming it. If full texts are inaccessible, record that limitation and do not infer novelty.

## Evidence boundary
- No H02 dataset downloaded or rights-approved.
- No synthetic ground-truth generator implemented.
- No frozen benchmark protocol.
- No model trained; no experiments or validation run.
- This is a literature appraisal checkpoint only.

## Sources inspected
- Mustafa et al. (2026), https://doi.org/10.3390/s26227125
- Yuan et al. (2024), https://doi.org/10.3390/s24051550
- Tariq et al. (2024), https://doi.org/10.1016/j.jobe.2024.110573
