# Shared Evidence Contract — all 12 topics

The standard-library module `pui89_evidence_contract.py` audits JSONL evidence records. It is shared infrastructure, not a label generator or simulator.

## Required record fields
`topic_id`, `sample_id`, `evidence_class`, `label_source`, `ground_truth`, `unknown_reason`, `scenario_config_sha256`, `seed`, `base_family_id`, `split`.

## Allowed label provenance
- `SIMULATOR_STATE`
- `GEOMETRY`
- `PHYSICS`
- `DIRECT_SENSOR_MEASUREMENT`
- `CONTROLLED_FAULT_INJECTION`
- `TRACEABLE_METADATA`
- `UNKNOWN`

Model predictions and pseudo-labels are not accepted as ground truth. UNKNOWN requires a null value and an explicit reason. Grouped split leakage is rejected.

## Run
From this directory:

```sh
python pui89_evidence_contract.py path/to/topic_manifest.jsonl
python -m unittest discover -s tests -v
```

PASS means the metadata contract passed only. It does not establish physical plausibility, label correctness, model performance or product safety. Keep SYNTHETIC, SIMULATED, BENCH and PHYSICAL evidence distinct.
