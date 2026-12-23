# PUI89 Full-Coverage 12-Paper Execution Plan
**Execution branch:** `research/full-coverage-12-paper-execution-20261223`  
**Portfolio:** 6 products × 2 registered topics = 12 manuscripts  
**Status:** IMPLEMENTATION PLAN COMMITTED; experiments remain NOT RUN until logs and artifacts prove otherwise.  
**Policy:** zero-cost toolchain; no Kaggle; no paid APIs/cloud/GPU; no human annotation, manual label correction, or AI pseudo-labels.

## 1. Objective and release rule

Advance all twelve existing manuscripts in parallel while preserving distinct research questions, datasets, simulator states, baselines, and evaluation claims. This plan does not create a thirteenth topic and does not certify any manuscript as submission-ready.

A paper may move from draft to evidence-backed manuscript only when its own generator, schema/ground-truth audit, leakage-safe split, baselines, ablations, robustness tests, statistical analysis, reproducibility package, literature verification, journal fit and fee review have passed. Physical-product claims require physical validation and must never be inferred from synthetic results.

## 2. Portfolio workstreams

| Product | Topic | Distinct evidence target | Primary outcomes |
|---|---|---|---|
| Coconut Harvest AI | C01 | Four observable coconut surface-appearance groups; no biological maturity or harvest-readiness inference | Macro-F1, balanced accuracy, per-group recall, calibration, UNKNOWN coverage |
| Coconut Harvest AI | C02 | Multi-view calibrated geometry, occlusion and 3D target reconstruction | 3D centre/range error, reprojection error, success by visible-view count and occlusion |
| PUI89 Sentinel | S01 | Robot-conditioned terrain geometry and traversability under declared footprint/kinematic limits | False-traversable rate, balanced accuracy, calibration, terrain-family generalization |
| PUI89 Sentinel | S02 | Temporal vibration-source attribution: gait/contact/terrain/structural anomaly/sensor fault | Source macro-F1, event F1, detection delay, spectral reconstruction error |
| AI HOME | H01 | Identity-free occupancy/activity-state inference from permitted ambient sensors | State macro-F1, event delay, false occupancy, calibration and abstention |
| AI HOME | H02 | Multimodal home hazard/anomaly detection with missing, stale and conflicting sensors | Hazard recall at controlled false-alarm rate, event delay, selective risk, UNKNOWN coverage |
| AI NOMAD | N01 | Luggage handling-event reconstruction from multimodal sensor sequences | Event macro-F1, temporal IoU, boundary error, sequence edit distance |
| AI NOMAD | N02 | Edge-device thermal degradation diagnosis and energy-aware control using thermal telemetry | Degradation AUROC/F1, temperature residual MAE, detection delay, energy and overshoot |
| PUI89 AI Global SUV | V01 | Road/water hazard perception from vehicle-centric scene and trajectory evidence | Hazard recall, TTC/depth error, warning lead time, calibration |
| PUI89 AI Global SUV | V02 | Asynchronous multimodal vehicle-risk fusion with explicit sensor-quality and abstention | Risk macro-F1, Brier score, fusion error, latency sensitivity, selective risk |
| AI Step-Through Scooter | M01 | Rider-view floodwater depth and two-wheel mobility hazard assessment | Depth MAE, hazard recall, false alarms, error by visibility and UNKNOWN coverage |
| AI Step-Through Scooter | M02 | Physics-guided two-wheel stability anomaly detection under sensor faults | Anomaly precision/recall, yaw residual MAE, fault AUROC, false alarms, delay |

**Scope separation requirements**
- C01 is observable appearance grouping only; it must not claim biological maturity, cultivar, internal quality, or harvest readiness.
- C02 is geometric multi-view localization/reconstruction, not C01 classification.
- S01 assesses robot-configuration-conditioned traversability; S02 attributes temporal vibration sources. Neither may imply field safety certification.
- H01 must remain identity-free and must not infer identity or sensitive personal traits. H02 is hazard detection, not occupancy profiling.
- N01 is the sole luggage handling-event reconstruction topic. N02 is an independent thermal/energy research workstream; do not conflate it with N01 or invent an additional NOMAD topic.
- V01 studies scene/trajectory hazard perception; V02 studies asynchronous fusion, sensor disagreement and fault-aware abstention. Keep their input representations and hypotheses separate.
- M01 studies water-depth/visibility estimation from rider-view evidence; V01 must remain vehicle-centric and cover its own road/water hazard problem without reusing M01 as the same experiment.
- M02 studies two-wheel dynamics and sensor-fault-aware stability anomalies, not generic scooter perception.

## 3. Shared experimental rules

### 3.1 Ground-truth authority
Allowed labels only: simulator geometry and state, physics equations, deterministic rules, direct sensor measurements, calibrated transforms, joint/force/IMU/LiDAR/depth values, and provenance metadata. Every target carries its source and rule/version identifier. Ambiguous, missing, invalid, or out-of-domain targets are UNKNOWN. Model predictions are never ground truth. Human annotations, manual label correction and pseudo-labels are prohibited.

Keep simulator-oracle variables out of model inputs. Store oracle labels separately from observable inputs. Add automated leakage tests for target aliases, latent state, future information, episode IDs and derived windows.

### 3.2 Data partitioning
Split by independent scene seed, physical parameter family, episode or sequence—not by frames, windows, or camera views. Freeze split manifests before model selection. Hold out parameter ranges and scenario families for OOD tests. Never place derivatives of one episode in different splits. Keep synthetic and physical datasets separate in every table and claim.

### 3.3 Minimum experiment matrix per topic
1. Deterministic generator smoke test and schema validation.
2. Ground-truth authority audit and UNKNOWN handling audit.
3. Leakage audit and frozen train/validation/test manifests.
4. Transparent deterministic baseline.
5. Classical statistical/feature baseline appropriate to the modality.
6. One suitable learned baseline only when a free, license-compatible implementation and runtime are available.
7. At least five independent seeds for stochastic training/evaluation; report all seeds and uncertainty, not only the best run.
8. Factorial nuisance/fault ablation, including missingness, noise, drift, saturation, latency or occlusion as relevant.
9. OOD evaluation on held-out factor ranges/scenario families.
10. Calibration and selective-risk/abstention analysis where probabilistic outputs are used.
11. Independent metric recomputation from immutable predictions and labels.
12. Reproducibility rerun from a clean environment.

No experiment is marked complete without a run ID, timestamp, code/config hash, data manifest and SHA-256, split manifest, logs, metrics, and audit result.

### 3.4 Statistics and reporting
Report per-class/per-condition metrics, macro averages, confidence intervals and seed-wise distributions. Use paired comparisons on identical held-out episodes where appropriate. State the statistical test, assumptions, effect size and correction for multiple comparisons. Do not infer population performance from synthetic data. Do not fabricate values to fill tables; until runs exist, use “Not yet measured”.

## 4. Topic-specific simulator upgrades before model claims

The current portfolio status identifies simplified generators (e.g. scalar features or simplified dynamics) in several topics. Such generators can support software smoke tests, not broad physical claims. Upgrade the generator fidelity to match the manuscript's stated input modality before making image, waveform, trajectory, sensor-fusion or vehicle-dynamics claims.

| Topic | Required fidelity upgrade / audit |
|---|---|
| C01 | Generate reproducible surface appearance observations with controlled illumination/viewpoint/material nuisance; preserve four observable groups and UNKNOWN boundaries. |
| C02 | Generate calibrated multi-view projections, occlusion masks, camera transforms and exact 3D geometry; audit reprojection consistency. |
| S01 | Generate terrain meshes/height fields and robot footprint/clearance/contact constraints; expose all assumptions and test threshold sensitivity. |
| S02 | Generate time-series waveforms from separable gait/contact/terrain/fault components with documented sampling, anti-aliasing and injected faults. |
| H01 | Generate identity-free time-stamped ambient sensor events and household state transitions; exclude cameras/biometrics unless explicitly in approved scope. |
| H02 | Generate distinct hazard mechanisms and asynchronous sensor observations, with stale/missing/conflicting channels and deterministic hazard states. |
| N01 | Generate synchronized multimodal time series and event sequences with exact simulator event boundaries; test clock drift and missing segments. |
| N02 | Replace single-node-only claims with documented thermal RC networks and workload/fan/ambient/fault trajectories; keep parameters explicitly synthetic until calibrated. |
| V01 | Generate coherent road/water scenes and time trajectories with sensor observability and hazard ground truth; avoid scalar-score-only evidence for perception claims. |
| V02 | Generate asynchronous camera/radar/wheel-speed/IMU-like streams, timestamp jitter, stale data and controlled disagreement; audit fusion availability and UNKNOWN rules. |
| M01 | Generate rider-view geometry, water surface/road-edge references, visibility and measurement noise; quantify uncertainty and UNKNOWN cases. |
| M02 | Implement a documented two-wheel yaw/stability model with speed, steering, friction and sensor faults; sensitivity-test model assumptions before interpreting results. |

## 5. Manuscript completion work

For each manuscript, complete and verify:
- Structured abstract with no unsupported results.
- Introduction and current, directly relevant literature review.
- Explicit research questions, hypotheses and novelty comparison against closest work.
- Mathematical problem formulation and assumptions.
- Full simulator/data-generation specification and ground-truth authority.
- Baselines, split strategy, ablations, OOD and statistical plan.
- Results populated only from verified runs.
- Discussion tied to measured evidence, limitations and threats to validity.
- Reproducibility and data-rights/provenance statement.
- DOI/reference metadata verification and citation-to-claim audit.
- Journal scope, current indexing/category and all author charges checked at submission time.

## 6. Data and software governance

Use only resources with documented lawful access, commercial-use and AI-training rights where relevant, privacy compliance, provenance and SHA-256. Do not rely on a single dataset provider. No Kaggle or paid resources. China-origin/China-controlled exclusions remain in force for hardware, sensors, robotics, compute/components, AI models/weights, cloud/compute/infrastructure and platform dependencies. Do not use a dataset merely because it is downloadable; record the exact license and intended-use permission.

Preferred zero-cost path: Blender/BlenderProc and Kubric for synthetic visual data; Python, NumPy, SciPy, OpenCV and FFmpeg for signal/data processing; CPU-capable PyTorch/scikit-learn baselines where feasible. Do not assume GPU availability. Pin versions and record environment. Do not trigger paid cloud jobs or GitHub Actions.

## 7. Execution order and stop conditions

Run common static checks and topic-specific generator smoke tests first. In parallel, complete literature/novelty audits and generator fidelity upgrades. Only after the data/label/leakage gates pass should baseline experiments begin. Then run ablations/OOD/statistics, independently reproduce metrics, and complete manuscript integration.

Stop and mark HOLD if: scope conflict exists; license/rights are unclear; labels cannot be derived deterministically; leakage cannot be excluded; generator assumptions invalidate claims; CPU/runtime exceeds zero-cost limits; or independent reproduction fails. Narrow claims rather than inventing evidence.

## 8. Portfolio status snapshot

| Gate | Current verified status at plan creation |
|---|---|
| 12 working manuscript files exist | VERIFIED in repository |
| Topic-specific working drafts | PRESENT; not submission-ready |
| Shared protocol | DOCUMENTED; proposed/not executed |
| Generator runs for all 12 | NOT VERIFIED |
| Ground-truth/schema audits for all 12 | NOT VERIFIED |
| Baseline experiments for all 12 | NOT RUN / NOT VERIFIED |
| Ablation and OOD results | NOT RUN / NOT VERIFIED |
| Physical validation | NOT DONE |
| Final Q1 journal and fee audit | NOT DONE |

**Release rule:** “Full paper” means a complete, evidence-backed manuscript. A polished draft with empty results or unverified references is not a completed paper. No intermediate download or premature submission-ready label.


## Native generator-to-baseline integration repair — 2026-12-23

The first integration audit found a schema mismatch between `parallel_synthetic_engine.py` (native `pui89.synthetic.structured.v1`) and `integrated_synthetic_baseline.py` (legacy integrated schema). The evaluator has now been adapted to ingest native records after checking:
- manifest and per-topic SHA-256, record counts and canonical topic set;
- per-row schema/topic/evidence class and physical-validation flag;
- unique sample IDs and scenario-group split isolation;
- deterministic generator-state provenance and false human/manual/pseudo-label flags;
- topic-specific categorical targets from the actual generator output.

Target mapping for the categorical screening baseline is C01 appearance_group, C02 visibility_state, S01 traversability, S02 vibration_source, H01 zone_occupied, H02 hazard_state, N01 handling_event, N02 cooling_state, V01 water_hazard, V02 risk_state, M01 mobility_hazard and M02 stability_state.

Added `test_integrated_synthetic_baseline_adapter.py` for all-12-topic evaluability, group-leakage rejection, pseudo-label provenance rejection and SHA-256 mismatch rejection. Added `run_native_structured_12topic_baseline.py` for five-seed CPU-only runs and per-topic repeatability summaries.

**Execution status:** code and test files committed; tests and five-seed runner have NOT YET BEEN EXECUTED in a verified Python environment. Do not report baseline metrics until actual run reports are generated and independently checked.

**Interpretation boundary:** this is a categorical software-pipeline screen. It does not measure C02 metric 3D reconstruction, N02 energy-control performance, continuous-state errors, calibration, safety or physical validity. Those require separate topic-specific experiments.


## 8. Implementation addendum — 24 December 2026

The execution branch now contains additional implementation artifacts beyond the original plan:

- A native-schema adapter and leakage-aware categorical baseline for all 12 topics, plus a five-seed CPU runner. This is a software-pipeline screen only.
- A strict synthetic dataset integrity audit covering the exact topic registry, safe file paths, SHA-256, row schema/title/target, provenance, evidence class, record totals and deterministic scenario-group split assignments.
- Regression tests for adapter leakage gates, generator determinism, audit tampering and topic-specific simulator contracts. These tests are committed but have **not** been executed in a verified runtime.
- A separate C02 two-view rectified-stereo simulator with metric 3D centre/range/reprojection outcomes, and an N02 dynamic lumped-RC thermal simulator with validation/test separation and paired controller comparison. Five seeds are configured; these runs have **not** been executed.
- Initial traceable related-work leads and selected bibliography entries have been added to all 12 manuscripts. This is not a systematic review, full citation audit, patent search or novelty clearance.

### Current manuscript status

All 12 manuscripts have been reordered into a consistent structure: abstract; introduction; research questions; related work; contributions; methodology; results; discussion; limitations; reproducibility; conclusion; topic-specific model and data sections; topic-specific evaluation protocol; references; completion checklist. The latest repository-content review found all required headings in order and no duplicate level-two headings. Current drafts are approximately 1,989–2,355 words each; these are still short working manuscripts, not completed 8-page submission papers.

### Commands for a future verified CPU runtime

```bash
python -m unittest discover -s research_tools -p 'test_*synthetic*.py' -v
python -m unittest discover -s research_tools -p 'test_topic_specific_physics_benchmarks.py' -v
python research_tools/audit_12_manuscript_completeness.py
python research_tools/run_native_structured_12topic_baseline.py --scenarios 400 --variants 3 --workers 5
python research_tools/run_topic_specific_physics_benchmarks.py --samples 2000 --seeds 8901 18901 28901 38901 48901
```

Do not trigger paid cloud/compute or GitHub Actions. The above commands are documented for reproducibility and are not evidence that execution has occurred.

### Non-negotiable release gate

No numerical results may be inserted into the manuscripts until the corresponding scripts have run successfully and the output, seeds, hashes, logs and audit reports have been preserved. C02's idealized stereo benchmark is not an orchard-image evaluation. N02's lumped RC/fan model is not measured luggage hardware. The remaining ten topics still require modality-faithful simulation and dedicated metric execution. No paper is Q1-ready until its scientific results, complete references, claim-level novelty/patent review, target-journal scope/indexing and zero-author-charge route have been verified.


### Additional temporal simulation coverage — 24 December 2026

A separate temporal dataset generator now covers five more topics:
- **S02:** three mixed vibration axes with terrain/gait/motor/fault source waveforms stored separately as simulator oracle.
- **H02:** water/temperature/current sequences, a bounded hazard interval, modality-validity state and injected sensor faults.
- **N01:** variable-duration handling-event sequences with per-sample labels and exact event boundaries.
- **V02:** asynchronous camera-risk/range/vehicle streams, timestamp jitter, stale/dropout/clock faults and a time-varying risk interval.
- **M02:** simplified single-track yaw/lateral/roll proxy with IMU bias/dropout and separate oracle state.

The temporal generator includes a manifest, SHA-256, deterministic group split, provenance/evidence checks and sequence-length checks. Contract tests are committed but not executed. These are simplified synthetic stream models; they do not yet replace calibrated sensor forward models, full rigid-body/contact simulation, dynamic vehicle models or physical tests.

The H01 classical baseline now screens occupancy count (0–5) and reports numeric MAE plus derived occupied-state F1, rather than reducing the task to a binary occupied flag alone. This is also committed but not executed.
