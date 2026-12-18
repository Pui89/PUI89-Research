# H02 G1 common-cause and citation-chain check — 2026-12-18

Status: **NOT CLEARED for first-paper selection. G1 remains HOLD; no Novelty PASS.**

This is the bounded follow-up to the focused H02 primary-source appraisal. It checks (a) the accessible full text of Tariq et al. (2024), (b) the full text of the 2026 Keleti systematic review and its common-cause synthesis, and (c) the published primary work on dependency-aware conformal multi-sensor classification. It is not an exhaustive systematic review.

## 1. Tariq et al. (2024): full-text access boundary and collision

Source: https://doi.org/10.1016/j.jobe.2024.110573

The publisher page exposes the abstract, article structure, highlights, method summary and conclusion, but the full PDF/results tables are access restricted. The accessible material confirms:
- a smart-building / subway indoor-air-quality sensor-validation framework;
- multi-sensor fault detection, identification and reconstruction;
- attention-based denoising autoencoder plus GRU prediction;
- explicitly evaluated single-sensor and multiple-sensor failure scenarios;
- downstream ventilation-control analysis.

This is a direct application-domain collision for generic smart-building multi-sensor fault handling. The complete numerical results, detailed limitations and all supplementary material could not be independently verified in this pass. Do not infer those inaccessible details.

## 2. Keleti (2026): common-cause and dependency-aware design are already explicit research concepts

Source: https://doi.org/10.3390/s26165316

The open full review synthesizes 65 primary studies and explicitly discusses:
- apparent sensor redundancy defeated by shared calibration, processor, power, communication, clock, mount, contamination, environmental and compute dependencies;
- the need for a failure-dependency matrix, fault-tree/dependency analysis and testing of common-cause combinations;
- distinguishing sensor health from task confidence and preserving uncertainty/provenance;
- limitations of current evidence for complete health-conditioned fusion and system-level fallback.

Its research agenda explicitly recommends common-cause failure analysis using shared power, network, clock, mount, environmental and software dependencies, with fault trees or Bayesian networks connected to empirical sensor evidence. Its minimum reporting checklist includes common-cause combinations.

**Interpretation:** A common-cause dependency matrix, fault tree/Bayesian network, shared-infrastructure failure scenarios, uncertainty/provenance, or graceful degradation cannot be presented as novel H02 contributions by themselves. The review is automotive-focused, not a smart-home hazard benchmark; it does not prove that the exact proposed H02 benchmark has already been published. It does, however, materially narrows any defensible novelty claim.

## 3. Siahkali & Gupta (2026): dependency-aware conformal multi-sensor classification

Source: https://doi.org/10.1016/j.neucom.2026.133182
Code: https://github.com/Farbod-Siahkali/Conformal-prediction-based-multi-sensor-classification

The published work directly addresses dependent multi-sensor conformal classification where sensor p-values may be correlated by shared noise or environmental factors. Its author publication page reports experiments on synthetic data, CIFAR-10, CIFAR-100 and MELD, with prediction-set-size improvements at fixed coverage.

**Interpretation:** H02 cannot claim novelty for dependency-aware conformal sensor fusion, correlated sensor evidence, or uncertainty-set fusion in general. A smart-home hazard application would need a distinct, rigorously justified contribution beyond reusing that method in a new domain.

## 4. Combined G1 decision

Earlier collisions already documented in this PR include SAFIRE smart-home fire detection, SAFE in-home sensor-fault-aware activity recognition, fire-risk sensor fusion, and cost-aware conformal accident detection with abstention. The current focused check adds direct smart-building multiple-sensor-failure evidence (Tariq), a systematic review explicitly prescribing common-cause dependency analysis (Keleti), and published dependency-aware conformal multi-sensor classification (Siahkali & Gupta).

The residual proposal — a smart-home hazard benchmark with evaluator-separated hazard/fault truth, common-cause fault scenarios, and a three-way evidence-sufficiency decision — has **not** been shown equivalent in one located source during this bounded pass. But its components are individually crowded, and no sufficiently distinct method or validated scientific contribution has yet been demonstrated.

### Disposition
**H02 = HOLD / NOT CLEARED as PUI89's first Q1 paper. Do not claim novelty and do not begin implementation or training under the current formulation.**

This is not a claim that no such paper exists anywhere. It is a decision that the current evidence does not justify a Novelty PASS or a first-paper commitment. Stop spending effort on incremental renaming of H02. Return to the canonical 12-topic registry and select the next candidate using the quality-over-count policy, with full-text collision checks before any novelty approval.

## Evidence boundary
- Tariq full PDF and complete results/limitations: not accessible in this pass.
- Keleti full review: open full text inspected, including common-cause discussion and research agenda.
- Siahkali & Gupta: publisher abstract and author publication page/code repository inspected; full article not independently downloaded in this pass.
- No H02 implementation, data download, rights approval, ground-truth generator, training, experiment, or validation is claimed.
