# PUI89 Experiment Contract & Baseline Adapter Registry v1.0

**Status: IMPLEMENTED CONTRACT / NO MODEL BACKEND / NO TRAINING**

## Purpose
Give all six products and twelve workstreams a consistent machine-readable task contract before selecting model architectures or weights. The registry is dependency-free Python and contains no model implementation.

## Files
- `tools/training/task_registry.py`: P01–P12 product mapping, input modality requirements, task type, primary metrics and output contract.
- `tools/training/tests/test_manifest_validator.py`: offline unit tests for fail-closed manifest validation.
- `schemas/dataset_manifest.schema.json`: JSON Schema contract for individual manifest records.

## Execution
From repository root:
```bash
python -m unittest discover -s tools/training/tests -v
python tools/training/validate_dataset_manifest.py data/manifests/your_manifest.jsonl
```
The empty template intentionally fails because it contains no samples. Do not insert data until the rights gate has documentary evidence.

## Adapter interface (next integration boundary)
A future model adapter must declare: workstream ID, implementation/version, source repository, exact licence, weight provenance/licence, runtime dependencies, supported modalities, preprocessing version, output schema, training configuration, deterministic seed controls, hardware/runtime profile, and evidence output location. It must implement explicit train/evaluate methods and emit a machine-readable run record. No adapter is accepted until commercial-use rights, non-China origin/control, dependency licences, privacy, and compute-cost checks pass.

## Safety / honesty gates
- A registry entry is a task definition, not a model choice or proof of capability.
- A manifest passing code checks is not independent legal verification.
- Unknown provenance, rights, privacy, data origin/control, or processing location means HOLD.
- No inference, training, fine-tuning, data download, or external service is invoked by these files.
- No model weights, dataset samples, API keys, credentials, or paid dependencies are included.
- Product-specific control remains outside these research contracts; no direct model-to-actuator path.
