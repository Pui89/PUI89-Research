# PUI89 Automatic Ground Truth Engine

**Status:** IMPLEMENTED AS A METADATA/CONTRACT PILOT; runtime tests and generated datasets are NOT YET VERIFIED.

## Pipeline boundary

`Generator state → Topic GT adapter → Ground-truth record/manifest → invariant validator → dataset quality metadata report`

The current adapter pilot covers:
- **C01:** four observable external appearance groups only (light green, dark green, yellow, brown); no maturity or harvest-readiness inference.
- **H02:** simulator hazard state plus sensor evidence/health; stale, faulty, or incomplete evidence becomes UNKNOWN.
- **N01:** rigid-body simulator contact events, event timestamps and impulses; no damage inference.

Other nine topics are registered in the canonical task registry but have no GT adapter in this pilot. Do not represent them as implemented.

## Input JSONL contract

Each line is one sample. Required common fields: `sample_id`, `topic_id`, `data_origin` (`SYNTHETIC` or `REAL`), `asset_path` (relative to the input file), `group_id`, and `split`.

Synthetic samples additionally require `generator: {name, version, seed, scene_state}`. The scene state is the deterministic simulator/generator reference, not a model prediction.

Real samples require `rights` with explicit PASS values for commercial_training, commercial_deployment, rights_review, provenance_review, privacy_review and china_control_review, plus `independent_reference: {reference_type, reference_id, independence_review: "PASS", labels: {...}}`. This records submitted evidence only; the tool does not independently establish legal rights. Real records are still ineligible for training.

Run locally (Python standard library only):

```bash
python tools/ground_truth/engine.py path/to/samples.jsonl --manifest-out build/ground_truth.jsonl --report-out build/quality_report.json
```

Exit code 0 means records passed the implemented metadata invariants, not that a dataset is scientifically valid. Exit code 1 means HOLD.

## Mandatory safeguards

- Synthetic and real data use distinct `data_origin` and `evidence_stratum` values; no pooling or silent conversion.
- SHA-256 is calculated from the asset bytes.
- Group IDs may not cross train/validation/test splits.
- Human annotation, pseudo-labels and AI predictions as GT are explicitly prohibited.
- UNKNOWN is retained when evidence is missing or insufficient.
- Training gate is hard-coded CLOSED for every record. No flag or CLI option can open it.
- No model training, data download, rights approval, performance metrics, physical validation or GitHub Actions are performed by this tool.
