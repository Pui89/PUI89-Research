# PUI89 Fast-Track Parallel Execution — 6 Products × 12 Topics

**Status:** IMPLEMENTED — portfolio execution scaffold and registry committed on a review branch. **Not** a claim that experiments, datasets, models or products are complete.

## Operating mode
All twelve workstreams proceed in parallel through the same short loop: **Specify → Build minimal synthetic/physics capability → derive deterministic GT → audit → baseline → ablation → independent evaluation**. Product boundaries remain explicit; shared utilities are reused only where their contracts genuinely match.

## Workstream allocation

| Product | Topic 1 | Topic 2 | Product-level integration boundary |
|---|---|---|---|
| Coconut Harvest AI | C01 appearance groups | C02 3D localization | Perception outputs; no harvest-readiness claim |
| PUI89 Sentinel | S01 traversability | S02 vibration attribution | Robot-conditioned perception and diagnostics |
| AI HOME | H01 identity-free occupancy | H02 fault-aware hazard evidence | Privacy-first home sensing; no autonomous safety actuation |
| AI NOMAD | N01 handling-event reconstruction | N02 thermal degradation and energy control | Luggage event/thermal intelligence |
| PUI89 AI Global SUV | V01 road/water perception | V02 asynchronous risk and abstention | Vehicle perception only; no control authorization |
| AI Step-Through Scooter | M01 rider-view flood depth | M02 two-wheel stability anomalies | Mobility hazard/stability research; no safe-depth claim |

Topic-specific synthetic strategy, deterministic ground-truth source, baseline, primary metrics and approval gate are machine-readable in `pui89_12x6_workstreams.json`.

## Parallel execution lanes
1. **Lane A — Contracts:** freeze topic question, variables, units, assumptions, output schema and UNKNOWN conditions.
2. **Lane B — Synthetic/physics:** build minimal deterministic generators or analytical simulators; keep each topic's evidence class explicit.
3. **Lane C — Ground truth and integrity:** export labels from simulator state/geometry/physics/sensor measurements/fault injection only; hash configs and artifacts; audit provenance.
4. **Lane D — Evaluation:** grouped splits, simple baseline, ablations, robustness, calibration/abstention and independent test.
5. **Lane E — Product integration:** document interface contracts and resource limits; do not integrate into physical products before product-specific safety and verification gates.

Lanes operate concurrently across topics. Dependencies are handled by reusable contracts, not by forcing all topics to wait for one model or dataset.

## Fast-track priority
- Start with renderer-independent contracts, deterministic simulators and unit tests for all 12 topics.
- Prioritize the first runnable vertical slice per topic over polishing any one topic.
- Reuse common test utilities for schema, deterministic seeds, hashing, grouped split leakage, UNKNOWN handling and metric reporting.
- Add a renderer or model only after its licence, origin/control, zero-cost availability and reproducibility are screened.
- No broad dataset hunt when a synthetic/physics experiment can answer the current research question.

## Non-negotiable gates
- Zero human annotation, manual label correction and AI pseudo-labels.
- Synthetic GT only from pre-inference simulator state, geometry, physics, direct sensor measurements, controlled fault injection or traceable metadata. Ambiguous evidence = UNKNOWN.
- No dataset training until asset-level commercial-use/AI-training rights, provenance, privacy, source/control and SHA-256 gates pass.
- No paid API/cloud/GPU/service, purchases, Kaggle, unapproved Actions, deployments or merges.
- Synthetic results do not establish real-world performance. Bench/physical evidence must be separate.
- Q1 claims require novelty screening, robust independent experiments and journal-by-journal zero-cost publication verification.

## Status ledger
Each topic advances independently: Proposed → Discovered → Screened → Approved → Implemented → Trained → Tested → Validated. Do not skip stages or infer a later stage. The registry currently describes research designs; implementation status for individual generators, models, training and validation remains NOT YET VERIFIED unless separately evidenced.

## Immediate next build increments
- Implement shared deterministic scenario/record contracts and tests.
- Add one minimal renderer-independent generator/simulator per topic.
- Run the exact committed test suites in a controlled zero-cost environment and retain outputs.
- Create per-topic baseline/evaluation runners only after the scenario contracts are executable.
- Preserve C01's Founder approval gate; its G0–G3 generation remains disabled.
