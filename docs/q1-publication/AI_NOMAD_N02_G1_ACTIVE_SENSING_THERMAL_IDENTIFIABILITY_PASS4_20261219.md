# AI NOMAD N02 — Active Sensing and Thermal Identifiability Review (Pass 4)

**Date:** 19 December 2026  
**Branch:** `feat/nomad-n02-fast-track-reopen-20261219`  
**Gate:** G1 — adjacent-field prior-art screening, pass 4  
**Decision:** **HOLD — HIGH COLLISION RISK; NO NOVELTY PASS**  
**Canonical status:** Review candidate only; the canonical 11-topic registry is unchanged.  
**Scope:** Active sensing / value of information, event-triggered sampling, thermal-network identification, structural/practical identifiability and sensor placement.

## 1. Executive decision

Pass 4 finds mature prior art for both halves of the remaining candidate:

1. **Energy-aware acquisition:** value-of-information collection, event-triggered estimation, sensor scheduling and energy-constrained selection are established.
2. **Thermal identifiability:** grey-box thermal RC networks, multiple thermal masses, parameter estimation, structural/practical identifiability, profile likelihood and sensor-placement analysis are established.

Consequently, N02 must not claim novelty for:
- adaptive or event-triggered sampling under energy constraints;
- value-of-information sensing in general;
- thermal RC modelling or multi-node thermal dynamics;
- structural/practical parameter identifiability as general methods;
- profile-likelihood identifiability analysis;
- sensor placement for thermal observability;
- using multiple temperature sensors to estimate heat storage or heat flow.

**The candidate remains unproven.** The possible research gap is now limited to a specific *joint decision problem*: deciding whether an external environmental exposure is identifiable from a moving, thermally heterogeneous luggage enclosure, and selecting whether/which additional observation is worth acquiring when the energy cost and risk of a false attribution are both explicit. No exact disclosure of this entire combination was established in this targeted pass; that absence is not evidence of novelty.

## 2. Active sensing and energy-aware acquisition prior art

### AS1 — Patil & Fiems (2018), “The value of information in energy harvesting sensor networks”
- Journal: Operations Research Letters, 46(3), 362–366.
- URL: https://www.sciencedirect.com/science/article/abs/pii/S0167637717305436
- Abstract describes optimal data collection where data value decays with time and collection frequency is constrained by acquisition cost and available energy.
- **Collision:** HIGH for generic value-of-information data collection under energy constraints.
- **N02 implication:** Do not claim energy-priced information acquisition as a new general principle.

### AS2 — Ge et al. (online 2019; journal issue 2020), “Distributed Event-Triggered Estimation Over Sensor Networks: A Survey”
- IEEE Transactions on Cybernetics, 50(3), 1306–1320.
- DOI: https://doi.org/10.1109/TCYB.2019.2917179
- PubMed: https://pubmed.ncbi.nlm.nih.gov/31199279/
- Survey of event-triggered estimation in resource-constrained sensor networks, including reduced unnecessary sampling/transmission and resource use.
- **Collision:** VERY HIGH for event-triggered sensing/estimation as a generic contribution.
- **N02 implication:** Event-triggered acquisition is a baseline family, not a novelty claim.

### AS3 — Flanigan & Lynch (2022), “Optimal Event-Based Policy for Remote Parameter Estimation in Wireless Sensing Architectures Under Resource Constraints”
- IEEE Transactions on Wireless Communications, 21(7), 5293 onward.
- PDF: https://static1.squarespace.com/static/628e8b68c08d3b562d2aea4b/t/65234b3dc6402c1948366776/1696811838888/ieee22-1.pdf
- Abstract describes an optimal event-based collection/transmission policy accounting for energy, buffer size, stochastic energy availability, event arrivals and value of information.
- **Collision:** VERY HIGH for resource-constrained event-based acquisition and information-value scheduling.

### AS4 — Mo, Ambrosino & Sinopoli (2011), “Sensor selection strategies for state estimation in energy constrained wireless sensor networks”
- Automatica, 47(7), 1330–1338.
- DOI: https://doi.org/10.1016/j.automatica.2011.02.001
- Selects sensor subsets over a multi-step horizon under an energy/channel budget to reduce state-estimation error covariance.
- **Collision:** HIGH for energy-budgeted sensor selection/scheduling.

### AS5 — “Value of information and mobility constraints for sampling with mobile sensors” (2012)
- Computers & Geosciences, 49, 102–111.
- DOI: https://doi.org/10.1016/j.cageo.2012.07.005
- Uses expected value of information and mobility constraints to select mobile-sensor sampling locations while accounting for energy depletion.
- **Collision:** HIGH for combining mobile sensing, information value and mobility/energy cost.

### AS6 — Li, Merrett & White (2013), “Energy-efficient data acquisition for accurate signal estimation in wireless sensor networks”
- EURASIP Journal on Wireless Communications and Networking (2013), article 230.
- URL: https://link.springer.com/article/10.1186/1687-1499-2013-230
- Addresses long-term environmental monitoring, limited sensor energy and accurate signal estimation.
- **Collision:** HIGH for energy-efficient acquisition in environmental monitoring.

### AS7 — “Spatial-Temporal Value-of-Information Maximization for Mobile Crowdsensing in Wireless Sensor Networks” (2022)
- Electronics, 11(19), 3224.
- URL: https://www.mdpi.com/2079-9292/11/19/3224
- Studies spatial-temporal value-of-information under energy constraints in mobile crowdsensing.
- **Collision:** HIGH for mobile sensing plus information-value allocation.

## 3. Thermal system identification and identifiability prior art

### TH1 — Brastein et al. (2019), “Parameter estimation for externally simulated thermal network models”
- Energy and Buildings, 191, 200–210.
- DOI: https://doi.org/10.1016/j.enbuild.2019.03.018
- Uses thermal RC-network grey-box modelling, Kalman-filter residual likelihood and profile likelihood to examine structural/practical parameter identifiability and parameter interdependence.
- **Collision:** VERY HIGH for thermal RC system identification and profile-likelihood identifiability.

### TH2 — Brastein, Sharma & Skeie, “Sensor placement and parameter identifiability in grey-box models of building thermal behaviour”
- SIMS 60 proceedings.
- PDF: https://ep.liu.se/ecp/170/ecp19170.pdf
- Studies parameter identifiability in grey-box thermal models and the relationship between sensor placement and reliable parameter estimation.
- **Collision:** VERY HIGH for thermal sensor placement and parameter-identifiability analysis.

### TH3 — MacLeod et al. (2018), “System identification calorimetry”
- arXiv: https://arxiv.org/abs/1808.04518
- Describes model-based heat-flow and heat-storage estimation using multiple thermal sensors, nonlinear lumped-element models and multiple participating thermal masses.
- **Collision:** VERY HIGH for multiple thermal masses and multi-sensor thermal energy estimation.

### TH4 — “Implementation of System Identification Techniques and Optimal Control for RC Model Selection by Means of TRNSYS Simulation Results and Experimental Data” (2022)
- Buildings, 12(10), 1625.
- URL: https://www.mdpi.com/2075-5309/12/10/1625
- Describes thermal resistance-capacitance networks, multiple thermal nodes, state-space equations and parameter identification from simulated and real measurements.
- **Collision:** HIGH for RC model selection and thermal system identification.

### TH5 — “On the Evolution and Application of the Thermal Network Method for Energy Assessments in Buildings” (2018)
- Energies, 11(4), 890.
- URL: https://www.mdpi.com/1996-1073/11/4/890
- Reviews thermal-network modelling and system identification; reports prior work where not all parameters in a multi-parameter RC model could be accurately identified.
- **Collision:** HIGH for general thermal-network modelling and known parameter-identifiability limitations.

### TH6 — “Estimating sensor number and spacing for inverse calculation of thermal boundary conditions using the conjugate gradient method” (2020)
- International Journal of Heat and Mass Transfer.
- DOI: https://doi.org/10.1016/j.ijheatmasstransfer.2020.119638
- Studies how sensor count and spacing affect inverse estimation of transient, spatially varying thermal boundary conditions.
- **Collision:** HIGH for sensor-number/spacing optimization in thermal inverse problems.

### TH7 — “Development of RC model for thermal dynamic analysis of buildings through model structure simplification” (2019)
- Energy and Buildings, 191, 51–67.
- DOI: https://doi.org/10.1016/j.enbuild.2019.04.042
- Uses model simplification and confidence intervals to remove non-identifiable thermal parameters.
- **Collision:** HIGH for thermal model structure selection and parameter identifiability.

### TH8 — “System parameter identification theory and uncertainty analysis methods for multi-zone building heat transfer and infiltration” (2012)
- Building and Environment.
- URL: https://www.sciencedirect.com/science/article/abs/pii/S0360132312000418
- Covers multi-zone heat transfer, tracer-gas diffusion, parameter identification, uncertainty and excitation design.
- **Collision:** HIGH for multi-zone heat/airflow identification and uncertainty analysis.

### TH9 — “Entropy switch for Bayesian thermal network discovery” (2026 discovery record)
- URL: https://www.sciencedirect.com/science/article/pii/S1290072926004928
- Discovery abstract describes Bayesian inference of thermal RC network structure and parameters, including parameter identifiability and temperature sensitivity.
- **Collision:** HIGH. Full paper, publication metadata and methods require verification before detailed comparison.

## 4. Consolidated claim chart

| Proposed N02 element | Closest records | Screening decision |
|---|---|---|
| Energy-aware adaptive sampling | AS1–AS7 | REJECT as standalone novelty |
| Event-triggered estimation | AS2, AS3 | REJECT as standalone novelty |
| Value-of-information acquisition | AS1, AS3, AS5, AS7 | REJECT as standalone novelty |
| Energy-constrained sensor selection | AS3, AS4, AS6 | REJECT as standalone novelty |
| Thermal RC / multi-node model | TH1–TH5, TH7–TH8 | REJECT as standalone novelty |
| Multiple thermal masses estimated from multiple sensors | TH3 | REJECT as standalone novelty |
| Thermal parameter identifiability / profile likelihood | TH1, TH2, TH5, TH7 | REJECT as standalone novelty |
| Thermal sensor placement / inverse boundary estimation | TH2, TH6 | REJECT as standalone novelty |
| Joint luggage pose/motion + payload/enclosure thermal state + sensor dynamics + clock uncertainty + external exposure identifiability | No exact single disclosure established in this targeted pass | OPEN QUESTION ONLY |
| Acquisition policy that prices the expected reduction in *unsupported attribution risk* and the probability of an unavoidable UNKNOWN, conditioned on physical identifiability and a measured device energy budget | No exact single disclosure established in this targeted pass | OPEN QUESTION ONLY; screen decision-theoretic sensing, selective risk, active diagnosis and thermal observability combinations |

## 5. Refined research question — candidate only

> In a moving, thermally heterogeneous luggage enclosure, under what physical conditions are external environmental exposures identifiable separately from payload/enclosure thermal dynamics, pose-dependent heat transfer, sensor response lag, clock uncertainty and concurrent sensor faults; and can an acquisition policy select the next observation or abstain based on expected reduction in unsupported-attribution risk per measured joule?

This is deliberately a question, not a claim that a method is new.

A possible contribution would require all of the following:
1. A physically coherent state-space or grey-box model with explicit external exposure, enclosure and payload thermal states, motion/pose-dependent heat-transfer terms, sensor dynamics, clock uncertainty and fault variables.
2. Structural and practical identifiability analysis that establishes which state combinations cannot be separated with the proposed sensors.
3. Counterfactual synthetic episodes with deterministic ground truth from simulator state and physics; no human annotation, manual correction or pseudo-labels.
4. A decision rule comparing candidate observations by expected reduction in a pre-registered attribution-risk measure, including the option to abstain.
5. Comparison against fixed-rate, threshold/event-triggered, conventional value-of-information, and standard sensor-selection baselines.
6. Energy measured at the sensor/system level where hardware is available; until then, report only explicit simulated energy models and label them as simulations.
7. Held-out joint shifts in payload thermal mass, pose, airflow, exposure profile, sensor lag, clock offset and fault schedule.
8. A test that deliberately demonstrates non-identifiable cases and verifies that the system returns UNKNOWN rather than a fabricated attribution.

## 6. Critical methodological cautions

- Do not treat a low prediction error as proof that physical parameters or causes are identifiable.
- Distinguish structural identifiability (a property of the model structure) from practical identifiability under finite, noisy observations.
- Do not infer sensor energy from sample count alone. Measure or transparently model acquisition, warm-up, processing, storage and communication costs separately.
- Do not assume every environmental sensor is motion-sensitive. Model and justify each selected modality independently.
- Do not use conformal prediction, event-triggering, value-of-information, RC networks or fault isolation as the claimed novelty; compare them as established baselines.
- Do not claim that a lack of an exact match in this search sample proves novelty.
- Avoid a broad claim that the method detects all environmental hazards or certifies safety.

## 7. Gate decision and next steps

**Pass 4 result: DOCUMENTED. G1 remains HOLD — HIGH COLLISION RISK. Novelty PASS NOT ESTABLISHED.**

Before any substantial model build:
1. Verify the complete papers and supplementary materials for AS1–AS7 and TH1–TH9.
2. Screen active diagnosis, Bayesian experimental design, optimal stopping, sequential decision theory, risk-sensitive control, selective classification and expected value of sample information.
3. Search patent claims for smart luggage/container thermal monitoring, sensor scheduling, event-triggered acquisition, thermal state estimation and cargo exposure attribution.
4. Construct a formal causal/state-space model and test structural identifiability symbolically or numerically before generating a large synthetic dataset.
5. Prepare a final claim chart against the closest documents and their patent families.
6. If no defensible contribution remains, reject the candidate rather than rename it.

## 8. Evidence boundary

- This is a targeted public-source discovery screen, not a systematic review.
- Search result abstracts and accessible publisher records are discovery evidence; full-text verification remains pending for several records.
- No official patent-register search or claim-family clearance was performed in Pass 4.
- No novelty, patentability, freedom-to-operate, Q1 acceptance or product-safety claim is made.
- No model, synthetic generator, training, physical sensor test, measured energy result or independent validation is implemented by this document.
- No paid services, cloud compute, GitHub Actions, merge or deployment was used or requested.
- The canonical AI NOMAD topic registry remains unchanged; this candidate is not approved as active N02.

**Final status: G1 HOLD — HIGH COLLISION RISK. Pass 4 DOCUMENTED only.**
