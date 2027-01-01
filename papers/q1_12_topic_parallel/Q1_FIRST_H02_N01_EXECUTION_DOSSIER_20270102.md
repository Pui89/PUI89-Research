# PUI89 Q1-First Execution Dossier — H02 + N01
**Execution branch:** `gpt/q1-first-H02-N01-full-execution-20270102`
**Baseline:** `gpt/q1-statistics-evidence-remediation-20270101-clean`
**Created:** 2027-01-02
**Priority:** These two topics only. No Coconut three-paper work or other 10 topics are in this execution lane.

## Authority and scope lock
Use `docs/q1-publication/PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md` version 1.3 as the source of truth.
- **H02:** Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment. The target is three-state evidence: supported hazard, supported no-hazard, and insufficient evidence under sensor faults and contradictory modalities. It is not a certified alarm.
- **N01:** Luggage Handling-Event Reconstruction from Multimodal Sensor Data. Reconstruct handling events and quantify impact exposure from time-aligned inertial/contact telemetry across payload and orientation changes. Impact exposure is not physical damage.
Do not change either title, ID, product mapping, scope or explicit boundary without Founder approval.

## Existing work inspected
- Existing working manuscripts: `papers/q1_12_topic_parallel/H02.md`, `N01.md`.
- Existing protocol: `EXPERIMENTAL_PROTOCOL.md`; portfolio and rolling delivery registers.
- Existing five-seed evidence: `evidence/H02_SYNTHETIC_5SEED_EVIDENCE_20270101.md`, `evidence/N01_SYNTHETIC_5SEED_EVIDENCE_20270101.md`.
- Generator: `src/pui89_core/topic_generators.py`; tests: `tests/test_topic_generators.py`.
- Baseline evidence is from integrated workflow 53134031750, commit 2a29ec0f015f4ca65a8f6bb6731b08682012c02a, artifact 18398989260, archive SHA-256 9cc31f763591d5f39519141bc143901a49b6232c529da93a4fb97c5d207b456a.
- No physical sensor, home hazard or luggage recordings are present in the cited evidence. Synthetic results must remain labelled synthetic.

## Verified baseline and blockers

### H02
Five-seed synthetic baseline: 6,000 records; standardized nearest-centroid; mean KNOWN-only accuracy 81.91% (SD 2.32 pp), macro-F1 79.50% (SD 2.01 pp), KNOWN test coverage 39.89%; label-permutation controls passed 5/5.
**Blocking defects:** cross-sensor conflict is hard-coded false; model is trained only on KNOWN binary classes; UNKNOWN is assigned by the generator and not predicted; no deterministic rule-fusion or per-sensor threshold comparator; no risk–coverage analysis; thresholds are not physically calibrated.
**Required work:** redesign simulator observations so at least two modalities can independently observe the same declared hazard event; define causal contradiction cases (including sensor-specific false positives/negatives, stale data, correlated faults and dropouts); generate three-state ground truth only from the declared physical/event state and observability rules; expose only observed telemetry and quality/freshness to the model; implement a three-state predictor plus exact deterministic-rule and per-sensor-threshold baselines; evaluate selective risk, false-safe rate/cost, false alarms, per-hazard sensitivity, coverage, calibration, fault-stratified performance and group-held-out generalization. Freeze thresholds and split manifests before test evaluation.

### N01
Five-seed synthetic baseline: 6,000 records; standardized nearest-centroid; mean event classification accuracy 74.31% (SD 2.14 pp), macro-F1 68.42% (SD 5.87 pp), KNOWN coverage 95.98%; label-permutation controls passed 5/5. Impact-exposure-index MAE 0.503 (SD 0.018 synthetic index units).
**Blocking defect:** current generator emits one event-conditioned feature vector per record, not continuous time series or event sequences. The existing result is static event classification, not temporal reconstruction.
**Required work:** implement deterministic rigid-body/contact episode simulation with timestamped multichannel IMU/contact samples, variable event duration, transitions and multiple events per episode; include sensor clock offset/drift, sampling jitter, noise, saturation/dropout and payload/orientation variation. Generate event boundaries and impulse/exposure targets from simulator state, never as model inputs. Split by complete episode and held-out payload/orientation/fault groups. Compare threshold/event-window baselines, classical feature baseline and temporal sequence baseline; report event macro-F1, event-boundary MAE, onset/offset error, impact precision/recall, exposure-index MAE, calibration, fault robustness and uncertainty/UNKNOWN coverage. Include an ablation removing contact, payload conditioning and clock correction.

## Shared execution controls
1. Preserve current baseline and raw artifacts; all new runs are append-only with unique run IDs.
2. Record commit, runtime, OS/CPU, dependency versions, command, seed, counts, split hashes, model/config hashes, logs, exit codes and SHA-256 manifest.
3. Use at least 10 independent seeds for the final synthetic study; add seeds if intervals are unstable. Resample independent scenario groups/episodes, never correlated rows/windows.
4. Test deterministic replay, schema, split isolation, target provenance, UNKNOWN/null consistency and absence of oracle leakage.
5. Keep failed runs and negative controls; do not tune on held-out test data.
6. GPT-first and free/local CPU first. Do not use paid APIs, cloud GPU, external AI models or unnecessary Actions. If execution infrastructure is unavailable or quota-constrained, report NOT RUN rather than implying a run.
7. Do not invent literature, DOI, data, physical calibration, author contributions or journal metrics.

## Release gates
- G1: claim-level novelty/prior-art screen completed; currently HOLD for both.
- G2: complete topic-specific data/generator/GT audit and executed experiment; current baseline is partial only.
- G3: full statistical, calibration, robustness and ablation report; partial only.
- G4: full manuscript consistent with implemented method/results; working drafts only.
- G5: independent scientific/reproducibility review.
- G6: professor-review ready only after G1–G5 evidence-backed clearance.
- G8: exact journal scope, current JCR/Scopus quartile/category, indexing, article type, fees and timeline verified.
- G9: submission only after all authors approve and Founder explicitly authorizes.
No topic is currently COMPLETE or SUBMISSION-READY.

## Immediate execution order
1. H02 generator + deterministic tests + three-state baselines + full experiments.
2. N01 episode simulator + deterministic tests + temporal baselines + full experiments.
3. Rebuild both manuscript result sections and figures only from new verified outputs.
4. Conduct claim-level novelty review and journal audit in parallel with implementation, without treating discovery as clearance.
5. Independent audit, professor review queue, journal-specific package.
