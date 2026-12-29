# PUI89 — Ground-Truth Independence and Pipeline Static Code Audit
**Date:** 29 December 2026  
**Repository:** `Pui89/PUI89-Research`  
**Branch:** `q1-12-topic-implementation-sprint-2026-12-29`  
**Audit type:** source inspection through GitHub file API; no code was executed  
**Result:** **STATIC DESIGN REVIEW ONLY — independent GT NOT VERIFIED**

## 1. Executive finding

The active synthetic pipeline is designed to generate deterministic, topic-specific records, validate schema/semantics, keep scenario groups within one split, hash artifacts and optionally fit classical baselines. Its own source and tests correctly describe its outputs as synthetic-only and explicitly disclaim physical validation.

However, the current validators and tests establish **internal consistency with the same simulator/generator assumptions**, not independent scientific ground truth. The GT validator checks manifest fields, known/UNKNOWN semantics, asset hashes and group-level split leakage; its own docstring explicitly says it does not validate scientific truth or simulator fidelity. The semantic validator also describes its purpose as checking internal consistency of generated labels and declared simulator provenance.

Therefore:
- deterministic synthetic GT is suitable as a controlled software/protocol target if the simulator and label rules are frozen and auditable;
- it is not an independent evaluation reference;
- no topic currently has independently measured physical GT or validated simulator fidelity evidenced by this code review;
- no synthetic baseline score can be described as real-world accuracy.

## 2. Source files inspected

- `AGENTS.md`: mandatory governance preflight and scope-lock rules.
- `pyproject.toml`: package requires Python >=3.10; project declares no runtime dependencies; pytest configuration points to `tests/`.
- `research_tools/run_q1_portfolio.py`: orchestration requires governance, dossier and experiment-config preflights before plan/screen and ten-seed synthetic execution. It requires at least ten unique seeds and uses a fresh empty output directory.
- `research_tools/run_q1_multiseed_synthetic.py`: seed orchestration; does not train deep networks; classical baseline fitting is opt-in.
- `research_tools/run_q1_fasttrack_parallel.py`: generates 12 canonical synthetic topic artifacts, runs structural/semantic/hash/split audit, creates a 72-cell portfolio matrix, and only fits classical baselines if explicitly authorized. Its report declares synthetic-only evidence and no physical validation.
- `research_tools/generate_audit_12topic_dataset.py` and `generate_audit_12topic_dataset_parallel.py`: generate topic records, run structural and semantic validators, hash JSONL, and enforce scenario-group split isolation.
- `src/pui89_core/topic_generators.py`: creates records from seeded procedural simulator scenarios and deterministic rules; labels carry source/rule descriptions and synthetic evidence flags.
- `src/pui89_core/synthetic_semantics.py`: topic-specific checks for label/input consistency, UNKNOWN semantics and forbidden simulator-oracle input fields.
- `tools/validate_gt_manifest.py`: schema, IDs, known/UNKNOWN fields, file hashes and group-level split leakage only; explicitly does not validate scientific truth, simulator fidelity, licensing or safety.
- `tools/validate_q1_experiment_configs.py` and `tools/validate_q1_submission_dossiers.py`: fail-closed text/JSON structural validators; not scientific validators.
- `tests/test_topic_generators.py`, `tests/test_synthetic_semantics.py` and `research_tools/test_pui89_governance_guard.py`: regression assertions for generated-rule consistency, prohibited label sources, schema and governance behaviour. Tests were inspected, not run.

## 3. Topic-specific independent-GT gap

| Topic | Current synthetic target mechanism seen in source | Independent reference still required |
|---|---|---|
| C01 | Four appearance groups from a generated appearance score and fixed thresholds; explicitly not biological maturity. | Independently measured/curated external-appearance reference under a frozen ontology, with inter-condition consistency and a rights-cleared reference set. |
| C02 | Known generated 3D geometry, multi-view projections, calibration/visibility assumptions and deterministic localization checks. | Independently measured 3D coordinates and camera calibration, with traceable uncertainty; verify simulator/rendering geometry against reference metrology. |
| S01 | Robot-conditioned geometry/threshold rule for slope, roughness, step height, clearance and friction. | Independently measured contact/traction/slip/support outcomes for a declared robot, gait, payload and terrain envelope; validate dynamics and false-safe labels. |
| S02 | Simulator decomposition of gait, terrain and robot-anomaly signal components; latent simulator truth is retained for audit and excluded from model inputs. | Independent force/IMU/contact measurements and controlled fault injection on a physical test rig; source attribution under mixed sources and sensor noise. |
| H01 | Occupancy label from simulator agent presence; synthetic motion/thermal/door signals. | Independently verified room occupancy reference under a privacy/consent protocol; privacy attack evaluation for re-identification and sensitive attributes. |
| H02 | Synthetic hazard states, sensor response thresholds, sensor faults and freshness rules. | Calibrated sensor response and independently measured hazard references across safe laboratory conditions; fault/contradiction matrix. Not a certified-alarm substitute. |
| N01 | Rigid-body simulator event state, contact event and contact impulse drive handling-event labels. | Independently instrumented drop/handling rig with synchronized reference event timing, measured impulse/contact and payload variation. Damage requires a separate inspection reference. |
| N02 | Simplified lumped thermal RC simulation; degradation is injected and residual is computed against a healthy reference trajectory. | Measured thermal capacitance/resistance, fan curve/airflow, workload heat and ambient conditions; independent airflow/temperature reference and fault injection. |
| V01 | Synthetic road/water geometry and quality/fusion thresholds. | Surveyed road plane and measured water-depth reference with calibrated vehicle-view camera/range sensors across adverse conditions. |
| V02 | Simulated hazard state, timestamp ages, modality quality and estimate-spread thresholds; UNKNOWN under insufficient evidence. | Hardware-in-the-loop time synchronization, measured latency/jitter/dropout/stale/fault traces and independently established hazard/risk references. |
| M01 | Synthetic road/water depth, camera quality and water-surface reference availability. | Independently surveyed road/water depth, calibrated rider-view camera pose, vehicle pitch/roll and uncertainty reference. No dangerous floodwater riding. |
| M02 | Declared simplified two-wheel yaw reference model, estimated friction, IMU/wheel-speed validity and injected faults. | Independently instrumented two-wheel dynamics rig or controlled test track with measured yaw/roll/steering/tyre-road conditions and injected sensor faults. No uncontrolled road-safety claims. |

## 4. Important interpretation controls

1. A generated label can be deterministic and still be wrong as a model of the physical world.
2. A validator that recomputes the generator's own rule can catch implementation defects but cannot independently establish the rule's physical validity.
3. A split/hash pass does not prove absence of semantic leakage, near-duplicate scenes, shared parameter leakage or simulator shortcut learning.
4. The 10-seed design measures variability across random seeds only if the independent unit and scenario sampling are correctly specified. Ten seeds do not replace independent scenes, devices, subjects, sites or physical measurements.
5. A classical baseline fitted to synthetic labels measures agreement with the synthetic label function. It does not establish real-world performance.
6. No baseline or model result should be reported as an empirical finding until the full pipeline has executed and immutable artifacts are retained.
7. A simulator can supply deterministic training labels, but independent validation requires a separately implemented/reference measurement path, not a second call to the same function.

## 5. Required independent-GT architecture

For each topic, retain four separate layers:
- **Simulator truth:** hidden state/geometry/physics used to generate the synthetic scenario.
- **Observable input:** sensor-like data actually made available to the predictor.
- **Operational synthetic label:** versioned deterministic rule derived from simulator truth, used for controlled synthetic experiments.
- **Independent reference:** a separately measured or independently computed reference with its own instrument/model, calibration, uncertainty, provenance and hash. It must not reuse the operational label function.

For simulation-only studies, add an independent implementation check where a second implementation computes the reference from exported simulator state and is tested against analytical invariants. This strengthens software verification but must still be called simulator-internal verification, not physical ground truth. For claims about real-world performance, independent physical measurement remains mandatory.

## 6. Pipeline and test status

The source code indicates a fail-closed orchestration sequence:
1. governance guard;
2. dossier structural validator;
3. experiment-config structural validator;
4. 72-workstream plan and evidence screen;
5. ten-seed synthetic generation and audit;
6. optional classical synthetic baseline only with explicit opt-in.

The sequence was read from source; it was not executed. No current output directory, run manifest, test log, pytest result, generator audit report or baseline result was available to this source-only audit.

The validators inspected are not interchangeable:
- dossier validator: structural completeness and canonical alignment;
- experiment-config validator: text-level checks (not YAML parsing);
- GT manifest validator: JSONL schema/hash/group split checks;
- synthetic semantic validator: generated-label/input consistency;
- pytest suite: regression checks if actually executed.

## 7. Exact local execution gate

After obtaining a full checkout of the exact branch, read `AGENTS.md` and run from the repository root:

```bash
python research_tools/pui89_governance_guard.py --root .
python tools/validate_q1_submission_dossiers.py
python tools/validate_q1_experiment_configs.py --root .
python -m pytest -q
```

Only if all required preflights and tests pass, use a new, absent output directory and run the orchestrator with the required ten seeds. Keep baseline fitting disabled unless a separate synthetic-baseline experiment is explicitly authorized. Retain full stdout/stderr, commands, environment, seed list, artifact hashes, audit report, failures and runtime.

GitHub Actions are not an execution fallback because the available Actions minutes are exhausted. The GitHub file API can inspect and modify text files but cannot execute this repository. No alternate paid/cloud compute is authorized.

## 8. Final disposition

**Independent ground truth:** NOT VERIFIED.  
**Synthetic GT internal consistency:** designed and regression-tested in source; actual tests not run in this audit.  
**Full pytest and validators:** NOT RUN.  
**10-seed synthetic experiments:** NOT RUN.  
**Real physical validation:** NOT PERFORMED.  
**Scientific Results:** NOT AVAILABLE.  
**Q1 submission readiness:** NOT READY.

This audit does not reject the synthetic-first research strategy. It identifies the exact evidence boundary and the additional independent measurement work needed to support claims beyond synthetic software evaluation.
