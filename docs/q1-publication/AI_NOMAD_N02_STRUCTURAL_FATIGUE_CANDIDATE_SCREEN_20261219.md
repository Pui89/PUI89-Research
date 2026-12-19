# AI NOMAD N02 — Structural Fatigue Candidate Screen

**Date:** 19 December 2026  
**Candidate screened:** Physics-Guided Cumulative Structural Damage Prediction for Smart Luggage  
**Screen type:** Preliminary closest-document / claim-oriented screen  
**Status:** DOCUMENTED — CANDIDATE REJECTED FOR NOVELTY DEVELOPMENT; official-register and full-family verification remain pending.

## 1. Decision

**Recommendation: REJECT this candidate as currently formulated.**

Do not promote this title to the canonical N02 registry. Do not implement a damage-prediction model, build a synthetic benchmark, download data, or begin training under this candidate. The central combination—luggage structural simulation, multi-component loading, stress/deformation/damage fields, fatigue-life prediction, crack initiation/propagation and optimization—is already explicitly disclosed in close luggage-specific patent publications.

This is a research-screening decision, not a legal opinion on infringement, validity, enforceability or freedom to operate. Publication-family status, official prosecution records and claim scope must be independently verified in the relevant patent offices.

## 2. Candidate proposition examined

The candidate proposed to predict cumulative structural damage in luggage components under repeated and mixed loading (rolling, lifting, impact, vibration and drops), using physics-derived ground truth and sequence-aware fatigue evaluation.

Potential components included shell, frame, wheel/roller, handle, pull rod and attachment points. The proposed Q1 contribution would have needed to demonstrate a distinct scientific method or new validated insight—not merely apply existing fatigue models to a suitcase.

## 3. Closest documents and collision assessment

| ID | Document / source | Disclosed subject matter relevant to candidate | Preliminary collision |
|---|---|---|---|
| D1 | CN118551552A — Structure simulation optimization method and system for luggage fittings. https://patents.google.com/patent/CN118551552A/en | Luggage accessory structural information; static and dynamic loading; vibration/impact; stress and deformation; cyclic fatigue simulation; crack initiation and propagation; fatigue-life estimation; stress/deformation/fatigue maps and iterative simulation. | **VERY HIGH** |
| D2 | CN122926939A — Luggage structure optimization design method based on simulation technology. https://eureka.patsnap.com/patent/CN122926939A | Coupled suitcase shell, frame, pull rod, roller and internal-item models; rigid-flexible multibody/continuum-damage simulation; multi-scene coupled damage; damage-field time series; roller fatigue life; multi-fidelity surrogate and multi-objective structural optimization. | **VERY HIGH — DIRECT SYSTEM-LEVEL OVERLAP** |
| D3 | CN121902506A — Simulation design method for dynamic impact strength of luggage pull rod. https://eureka.patsnap.com/patent/CN121902506A | Explicit dynamic simulation of luggage trolley-rod impact at different energy levels and directions; weak-region/strain-energy extraction and optimized structural design. | **HIGH — COMPONENT / LOAD OVERLAP** |
| D4 | SATRA TM247 — Luggage handle strength, repeated lifting. https://www.satra.com/knowledge-hub/test-methods/tm247 | Repeated loaded lifting cycles and assessment of handle/frame damage. | **ESTABLISHED TEST PRACTICE** |
| D5 | SATRA TM242 — Luggage corner impact strength, drop test. https://www.satra.com/knowledge-hub/test-methods/tm242 | Loaded luggage corner-drop testing and damage assessment. | **ESTABLISHED TEST PRACTICE** |
| D6 | SATRA luggage testing overview. https://satra.com/spotlight/article.php?id=482 | Handle repeated-lifting, rolling-road wheel endurance, fittings, drop, zipper and other luggage durability tests. | **ESTABLISHED TEST PRACTICE** |
| D7 | A Physics-Informed Neural Network Approach to Fatigue Life Prediction Under Multi-Level Loads (2026). https://doi.org/10.1111/ffe.70437 | Physics-informed fatigue-life prediction under multi-level loads and load-sequence interactions. | **HIGH — METHOD OVERLAP** |
| D8 | Fatigue life estimation under statistically and spectrally similar variable-amplitude loading (2021). https://doi.org/10.1016/j.ymssp.2021.107856 | Variable-amplitude fatigue, load-sequence effects, rainflow overload identification and residual-stress variation. | **HIGH — FOUNDATIONAL METHOD OVERLAP** |
| D9 | Nonlinear fatigue damage accumulation under variable-amplitude loading considering loading-sequence effects (2023). https://doi.org/10.1016/j.ijfatigue.2023.107945 | Nonlinear cumulative damage evolution and sequence-sensitive residual-life prediction. | **HIGH — FOUNDATIONAL METHOD OVERLAP** |

### Key evidence requiring full verification

- D1's public text describes luggage-accessory static, dynamic and fatigue simulation, including vibration/impact and prediction of crack initiation/propagation and fatigue life. This substantially overlaps the candidate's core proposal.
- D2's public claims and description go further: coupled shell/frame/pull-rod/roller/internal-item models, damage-field time series, roller fatigue life and multi-objective optimization. This is especially close to a proposed multi-component luggage digital twin.
- D3 independently covers dynamic impact simulation and structural optimization of luggage pull rods.
- D4–D6 show that repeated lifting, rolling endurance and corner impact are already established luggage durability-test domains.
- D7–D9 show that sequence-aware variable-amplitude fatigue and physics-informed prediction are established methods outside the luggage domain.

The public sources are discovery evidence only. Exact priority dates, family members, legal status, claim amendments and official register records have not yet been verified.

## 4. Novelty element assessment

| Proposed element | Screen result | Reason |
|---|---|---|
| Physics-based luggage structural model | COLLISION | D1 and D2 |
| Multi-component suitcase simulation | COLLISION | D2 |
| Repeated vibration, impact and cyclic loading | COLLISION | D1–D6 |
| Fatigue-life / crack-growth prediction for luggage fittings | COLLISION | D1 |
| Coupled shell, frame, pull rod, rollers and contents | COLLISION | D2 |
| Damage-field time series and multi-fidelity optimization | COLLISION | D2 |
| Sequence-dependent fatigue under variable-amplitude loading | COLLISION | D7–D9 |
| Synthetic deterministic ground truth | NOT A NOVELTY CLAIM BY ITSELF | A data-generation choice does not establish a distinct scientific contribution |
| No-human-annotation workflow | NOT A NOVELTY CLAIM BY ITSELF | A project constraint, not sufficient research novelty |

## 5. Why a simple redesign is insufficient

The following changes would not independently rescue the candidate:

- Renaming “fatigue prediction” as “structural health intelligence”.
- Replacing a conventional model with a PINN, transformer or another model family.
- Adding IMU data to an existing fatigue workflow without a distinct, falsifiable contribution.
- Generating synthetic luggage loads and reporting model accuracy without new mechanics, identifiability, uncertainty or validation insight.
- Combining more luggage components when D2 already describes a coupled multi-component structure.

A defensible successor would require a specific unresolved scientific question supported by a new closest-work search. No such question is established in this screen.

## 6. Evidence gaps and required verification

1. Retrieve the official CNIPA records for D1–D3, including publication/application identifiers, priority data, applicant, legal status, claims and prosecution events.
2. Verify all family members and corresponding PCT / national-phase publications where available.
3. Compare the independent and dependent claims of D1 and D2 element by element against any materially redesigned proposal.
4. Review full text and methods for D7–D9, including assumptions, materials, loading regimes and validation datasets.
5. Search additional luggage-specific patents and non-patent literature before proposing another structural-damage topic.

These tasks may refine the record but are not a reason to continue implementation of the rejected candidate.

## 7. PUI89 evidence and governance controls

- Candidate state: **REJECTED FOR FURTHER NOVELTY DEVELOPMENT**.
- Canonical N02 status: **UNCHANGED** by this document.
- No replacement title is approved.
- No new model is added to the PUI89 model registry.
- No dataset is downloaded and no external resource is approved.
- No synthetic generator, model, training, experiment, test or physical validation is implemented.
- No Q1 readiness or publication outcome is claimed.
- N01 remains separate and unchanged.

The current canonical registry and topic-retirement policy remain the naming authority. This screening memo is a branch-level evidence artifact only and must not silently reactivate or replace a retired topic.

## 8. Summary

The structural-fatigue candidate is rejected because close luggage-specific disclosures already cover structural simulation, cyclic and dynamic loading, multi-component damage, fatigue-life prediction and optimization. The next N02 search must start from a different scientific problem—not a new model name or a cosmetic title change.
