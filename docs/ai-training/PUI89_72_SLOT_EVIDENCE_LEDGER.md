# PUI89 72-slot evidence execution ledger

The execution matrix defines 72 product/topic slots (6 products × 12 topics). This ledger records each slot's eight lifecycle stages:

1. Discovery
2. Rights and provenance review
3. Quarantine
4. Dataset validation
5. Annotation quality control
6. Training
7. Inference
8. Evaluation

## Initialize and report

From the repository root:

```bash
python tools/training/pui89_72_execution_ledger.py --init
python tools/training/pui89_72_execution_ledger.py --report
```

Initialization refuses to overwrite an existing ledger. The initial statuses are deliberately NOT_STARTED or BLOCKED; this does not imply that any asset, dataset, model, or result exists.

## Evidence promotion rule

A stage marked PASS, COMPLETED, or VALIDATED must contain at least one evidence reference. Evidence should be a stable repository path, immutable source URL plus retrieval timestamp and hash, signed review record, test report, model artifact digest, or evaluation report as appropriate. A status without evidence is rejected by validation.

The script is a ledger/reporting utility only. It does not fetch media, grant rights, approve assets, train models, run inference, or calculate product performance. Real-data execution remains blocked until rights, provenance, privacy/jurisdiction, annotation QC, product-specific safety review, Founder approval, and an approved zero-cost backend are documented.

The 12 canonical topic-owner slots remain distinct from 60 cross-product transfer candidates. Transfer candidates require product-specific adapter and safety approval before execution.
