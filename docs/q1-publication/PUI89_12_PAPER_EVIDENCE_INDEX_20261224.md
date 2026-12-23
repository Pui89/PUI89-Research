# PUI89 — 12-Paper Evidence Index

**Execution branch:** `research/full-coverage-12-paper-execution-20261223`  
**Portfolio:** 6 products × 12 canonical topics  
**Evidence status:** IMPLEMENTATION ARTIFACTS COMMITTED; EXECUTION NOT VERIFIED  
**Cost policy:** Free/local/CPU-first; no paid API, cloud, GPU, CI workflow or Kaggle dependency.

## Manuscript collection

| Product | Topic | Manuscript | Main evidence target | Current implementation evidence |
|---|---|---|---|---|
| Coconut Harvest AI | C01 | [C01](../../papers/q1_12_topic_parallel/C01.md) | Four observable external-appearance groups | Structured appearance-feature generator and categorical baseline |
| Coconut Harvest AI | C02 | [C02](../../papers/q1_12_topic_parallel/C02.md) | Occlusion-aware 3D localization | Structured generator plus idealized two-view stereo metric simulator |
| PUI89 Sentinel | S01 | [S01](../../papers/q1_12_topic_parallel/S01.md) | Robot-conditioned traversability | Structured terrain/robot feature prototype |
| PUI89 Sentinel | S02 | [S02](../../papers/q1_12_topic_parallel/S02.md) | Terrain/robot vibration source separation | Structured baseline plus 200 Hz three-axis temporal mixture simulator |
| AI HOME | H01 | [H01](../../papers/q1_12_topic_parallel/H01.md) | Identity-free occupancy count/state | Structured occupancy signal; count classification, count MAE and occupied-state F1 configured |
| AI HOME | H02 | [H02](../../papers/q1_12_topic_parallel/H02.md) | Multimodal home hazard/fault evidence | Structured baseline plus temporal water/temperature/current and fault sequences |
| AI NOMAD | N01 | [N01](../../papers/q1_12_topic_parallel/N01.md) | Luggage handling-event reconstruction | Structured baseline plus variable-duration temporal event sequences/boundaries |
| AI NOMAD | N02 | [N02](../../papers/q1_12_topic_parallel/N02.md) | Thermal degradation and energy-aware control | Structured baseline plus dynamic lumped-RC diagnosis/control simulator; novelty HOLD |
| PUI89 AI Global SUV | V01 | [V01](../../papers/q1_12_topic_parallel/V01.md) | Vehicle-centric road/water hazard perception | Structured scalar water/road proxy |
| PUI89 AI Global SUV | V02 | [V02](../../papers/q1_12_topic_parallel/V02.md) | Asynchronous multimodal risk/abstention | Structured baseline plus asynchronous timestamped temporal streams |
| AI Step-Through Scooter | M01 | [M01](../../papers/q1_12_topic_parallel/M01.md) | Rider-view flood depth/mobility hazard | Structured scalar depth/road-plane proxy |
| AI Step-Through Scooter | M02 | [M02](../../papers/q1_12_topic_parallel/M02.md) | Two-wheel stability and sensor faults | Structured baseline plus simplified yaw/roll/IMU temporal proxy |

## Reproducibility tools

- [Canonical 12-topic registry](PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md)
- [Initial verified related-work leads](PUI89_12_TOPIC_VERIFIED_RELATED_WORK_LEADS_20261224.md)
- [Full-coverage execution plan](PUI89_FULL_COVERAGE_12_PAPER_EXECUTION_PLAN_20261223.md)
- [Execution manifest](../../research/PUI89_FULL_COVERAGE_12_PAPER_EXECUTION_MANIFEST_20261223.json)
- `research_tools/parallel_synthetic_engine.py` — native structured synthetic generator and strict audit
- `research_tools/integrated_synthetic_baseline.py` — leakage-aware categorical baseline; H01 count/occupancy metrics
- `research_tools/run_native_structured_12topic_baseline.py` — five-seed CPU pipeline screen
- `research_tools/run_topic_specific_physics_benchmarks.py` — C02 stereo geometry and N02 dynamic thermal benchmark
- `research_tools/advanced_temporal_simulators.py` — S02/H02/N01/V02/M02 temporal synthetic streams
- `research_tools/audit_12_manuscript_completeness.py` — manuscript structure/order/duplicate-heading gate

## Execution commands

```bash
python -m unittest discover -s research_tools -p 'test_*synthetic*.py' -v
python -m unittest discover -s research_tools -p 'test_topic_specific_physics_benchmarks.py' -v
python -m unittest discover -s research_tools -p 'test_advanced_temporal_simulators.py' -v
python research_tools/audit_12_manuscript_completeness.py
python research_tools/run_native_structured_12topic_baseline.py --scenarios 400 --variants 3 --workers 5
python research_tools/run_topic_specific_physics_benchmarks.py --samples 2000 --seeds 8901 18901 28901 38901 48901
python research_tools/advanced_temporal_simulators.py generate --scenarios 200 --steps 128 --seed 8901 --output-dir datasets/synthetic/temporal_v1
python research_tools/advanced_temporal_simulators.py audit --dataset-dir datasets/synthetic/temporal_v1
```

## Evidence rules

- All tests and benchmark commands above are committed instructions only. They have **not** been executed in a verified Python runtime.
- No numeric results, model training, physical validation, real-world validation or Q1 readiness are claimed.
- C02's pinhole stereo and N02's lumped RC models are idealized synthetic benchmarks, not hardware-calibrated systems.
- The five temporal generators are simplified signal models, not complete sensor forward models.
- The ten other topic-specific baseline screens are synthetic software checks, not the full topic-specific scientific metrics.
- References are initial traceable leads, not complete systematic reviews; patent/novelty clearance, journal indexing and zero-fee route checks remain outstanding.
- Preserve the canonical product/topic mapping. Shared AI Core remains infrastructure, not a seventh product.
