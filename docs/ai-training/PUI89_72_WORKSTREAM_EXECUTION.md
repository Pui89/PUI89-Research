# PUI89 72-slot execution matrix

The execution portfolio is represented as six products crossed with twelve canonical research topics: 6 × 12 = 72 product-topic workstream slots.

## Important distinction

- 12 **native** slots use the canonical topic's existing product mapping and label contract.
- 60 **transfer-candidate** slots are not automatically valid tasks. They remain on HOLD until a product-specific adapter, labels, safety envelope and acceptance criteria are reviewed.
- Every slot still requires asset-level commercial AI-training/adaptation rights, provenance, privacy/jurisdiction clearance, annotation QC, explicit Founder approval and an approved model/backend before real-data execution.

## Generate / verify

```bash
python tools/training/build_72_workstream_matrix.py
```

This writes `tools/training/pui89_72_workstream_matrix.json` and asserts the 72 / 12 / 60 counts.

## Execution lifecycle

1. Discover candidate media and models; record evidence without downloading.
2. Screen each asset's item-level rights, provenance, ownership/control and processing jurisdiction.
3. Download only Founder-approved media into quarantine; verify SHA-256.
4. Review labels, annotation quality and group-disjoint splits.
5. Pass the training gate and select a commercially cleared, origin/control-cleared backend.
6. Train on train/validation splits; run inference on held-out test data.
7. Report task-specific metrics, uncertainty, failure slices and safety limits.
8. Mark each slot TESTED / VALIDATED only with reproducible evidence and human review.

The current repository baseline has no approved real-media assets and no approved production backend. Existing CI runs synthetic engineering checks only. Therefore this matrix is an implementation scaffold, not a claim that 72 real-data training or evaluation jobs have run.
