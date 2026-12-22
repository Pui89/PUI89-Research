# Shared AI Core execution framework — implementation status

## What is now in this PR
- Six-family CPU-first validator/evaluator module with deterministic JSON interfaces.
- PF-01 video metadata/frame-index validator (not a codec decoder).
- PF-02 binary-mask sample IoU evaluator (not a neural segmentation model or full raster/instance evaluator).
- PF-03 timestamp/track-ID observation F1 smoke evaluator (not benchmark-grade MOT association).
- PF-04 metric-depth MAE/RMSE evaluator in metres.
- PF-05 LiDAR point schema/frame/unit validator (not registration or point-cloud model training).
- PF-06 ROS1/ROS2 topic-inventory validator (not native rosbag decoding).
- PF-07 timestamp association prototype with missing-sensor reporting; no coordinate transforms or calibrated uncertainty propagation yet.
- CLI to run one family and generate a 72-workstream coverage/readiness CSV.
- Synthetic unit tests for the family contracts.

## Training boundary
A pipeline validator/evaluator is not an AI model. Neural training for detection, segmentation, tracking, depth estimation, point-cloud perception, sensor fusion and action prediction requires task-specific architectures, labels, differentiable losses, data loaders, metrics and dependencies. Do not claim those models have been trained merely because the family interfaces exist.

The existing image-classification baseline remains a narrow CPU prototype. The numeric synthetic 12-route smoke harness validates runner wiring only. Neither establishes perception performance across 72 workstreams.

## Real-data training gate
Training must remain blocked unless every selected asset has:
- D2 exact commercial AI-training/evaluation rights for the intended use;
- D3 privacy/consent/safety clearance;
- D4 verified bytes, hashes, provenance, modality and calibration;
- D5 approved annotation ontology and QA;
- D6 leakage-resistant group split and frozen evaluation set;
- D7 explicit run-specific authorisation.

A conditional or held candidate is not eligible. Never silently substitute synthetic fixtures for real data.

## Run locally (stdlib only for the new family module)
\`\`\`bash
python -m unittest discover -s tools/shared_ai_core/tests -v
python tools/shared_ai_core/run_family.py --family PF-01 --input sample.json
python tools/shared_ai_core/report_72_workstreams.py --out reports/shared_ai_core/72_workstream_readiness.csv
\`\`\`

The family tests use synthetic metadata/arrays and are software contract tests only. FFmpeg, Pillow, ROS bag readers, model frameworks and hardware-specific SDKs are optional external adapters and must undergo dependency/licence review before use. No network calls, weight downloads, cloud GPU, paid API or GitHub Actions are required.
