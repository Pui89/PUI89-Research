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

### H02 — current-HEAD audit (2027-01-02)
The current source commit `45a17b321aba82561a42d959e64078ad8bc5225c` completed workflow [53190437627](https://github.com/Pui89/PUI89-Research/actions/runs/53190437627): 18 topic tests passed and five seeds generated 6,000 H02 synthetic records. Nearest-centroid accuracy/macro-F1 were 100% in all five seeds; Gaussian NB mean accuracy was 99.25%; test-label coverage averaged 26.20%. These are diagnostic results, not validated AI performance.
**Independent audit findings:** 545/6,000 cross-channel conflicts; 1,508 KNOWN and 4,492 UNKNOWN records; among KNOWN records TP=541, FP=0, FN=0, TN=967 against simulator-only latent hazard truth; all 30,000/30,000 input sensor-fault flags exactly match injected fault truth. The fault indicator is therefore oracle-perfect, and the evidence target is a deterministic function of model inputs. All channels also estimate one aggregate hazard state rather than physically justified sensor-specific hazard coverage.
**Current status: HOLD.** The config retains TBD protocol fields, the experiment used five seeds while the cross-paper protocol requires at least 10, no end-to-end three-state predictor/risk–coverage analysis exists, and the exact deterministic-rule/per-sensor threshold comparators remain absent. Novelty and physical validity are unresolved. See `evidence/H02_CURRENT_HEAD_SYNTHETIC_AUDIT_20270102.md` and `evidence/H02_LATENT_OUTCOME_AUDIT_20270102.json`.
**Required work:** correct the causal sensor coverage model; replace oracle-perfect fault flags with imperfect observable health diagnostics while retaining injected truth only in GT; define meaningful same-hazard contradictions; freeze a three-state evidence policy and costs; compare per-sensor thresholds, naive OR/majority, exact deterministic rule and learned model on identical deployable inputs; report selective risk, false-safe/false-alarm, missed-fault and UNKNOWN coverage by hazard/fault group; complete at least 10 seeds and all statistical/novelty/reproducibility gates before H02 can pass.

### N01
Five-seed synthetic baseline: 6,000 records; standardized nearest-centroid; mean event classification accuracy 74.31% (SD 2.14 pp), macro-F1 68.42% (SD 5.87 pp), KNOWN coverage 95.98%; label-permutation controls passed 5/5. Impact-exposure-index MAE 0.503 (SD 0.018 synthetic index units).
**Blocking defect:** current generator emits one event-conditioned feature vector per record, not continuous time series or event sequences. The existing result is static event classification, not temporal reconstruction.
**Required work:** implement deterministic rigid-body/contact episode simulation with timestamped multichannel IMU/contact samples, variable event duration, transitions and multiple events per episode; include sensor clock offset/drift, sampling jitter, noise, saturation/dropout and payload/orientation variation. Generate event boundaries and impulse/exposure targets from simulator state, never as model inputs. Split by complete episode and held-out payload/orientation/fault groups. Compare threshold/event-window baselines, classical feature baseline and temporal sequence baseline; report event macro-F1, event-boundary MAE, onset/offset error, impact precision/recall, exposure-index MAE, calibration, fault robustness and uncertainty/UNKNOWN coverage. Include an ablation removing contact, payload conditioning and clock correction.

## Current execution record — 2027-01-02

- Current PR #451 remains Draft and unmerged. Branch is 220 commits ahead of main; its 71 changed files make it too broad to merge without separate scope review.
- Latest source-code CI run [53190437627](https://github.com/Pui89/PUI89-Research/actions/runs/53190437627) succeeded on commit `45a17b321aba82561a42d959e64078ad8bc5225c`; it ran all 16 workflow steps and uploaded the five-seed evidence artifact. Later branch commits added audit tooling and documentation.
- A new all-12 workflow run [53195994119](https://github.com/Pui89/PUI89-Research/actions/runs/53195994119) is in progress on commit `0a22ab98768ae3e0b448238cfc25649c3561128a`; as of this dossier update, its preflight, compile, topic tests and contract suites have passed, while the full orchestration step is still running.
- H02's current evidence and scientific HOLD are recorded in the current-head audit and latent-outcome audit. The H02 manuscript's results, discussion and conclusion were aligned to current evidence; prior 2026/2027-01-01 figures are no longer represented as current results.
- N01 has not been advanced in this execution lane. Its older static event-feature baseline is historical and does not satisfy the temporal episode-reconstruction requirement. N01 remains blocked by the required H02-first sequence.
- No merge, publication, submission, physical validation or certification was performed.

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
