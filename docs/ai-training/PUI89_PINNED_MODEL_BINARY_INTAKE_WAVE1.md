# PUI89 pinned model binary intake — Wave 1

## Candidate

- Model: HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Immutable revision: `3444947b810d9efa1173515e44396d7710ba1042`
- Binary: `model.safetensors` (publisher reports approximately 2.03 GB)
- Publisher-stated checkpoint licence: Apache-2.0
- Publisher-reported SHA-256: `b9bfd456c9472c0acd5719d6e514c4b859891af205ee1a736552fd3497b8b0c3`
- Primary source: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct/blob/3444947b810d9efa1173515e44396d7710ba1042/model.safetensors

## Gate decision

**CONDITIONAL / NOT TRAIN-READY.** The checkpoint licence and publisher checksum are discoverable, but they do not establish PUI89's required non-China source/beneficial-owner/processing-country evidence, full dependency/code licence clearance, or training approval. The model card also cautions against high-stakes/critical decision use; do not use it as a safety controller or sole product-validation authority.

## Safe acquisition command

Run only on an explicitly approved zero-cost execution host with sufficient disk space and network access. The script:
- pins an immutable revision and one exact binary;
- requires reviewer evidence IDs for rights, origin/control and code/dependencies; separate source, beneficial-owner, controller and processing-country attestations; and explicit Founder acquisition approval;
- rejects China/PRC, mainland China, Hong Kong and Macau jurisdiction declarations, and obvious placeholder evidence values;
- downloads to a content-addressed quarantine directory;
- enforces a 2.5 GB hard transfer ceiling (publisher size is approximate), independently computes SHA-256 and deletes a mismatched file;
- writes `QUARANTINED_NOT_TRAIN_READY`; it never opens a training job;
- never commits binaries to Git.

```bash
python tools/model_intake/download_pinned_model.py \
  --quarantine /secure/pui89-quarantine/models \
  --rights-review-id RIGHTS-REVIEW-ID \
  --commercial-training-rights-evidence "Exact approved evidence reference" \
  --origin-control-review-id ORIGIN-CONTROL-REVIEW-ID \
  --source-country "Verified country" \
  --beneficial-owner-country "Verified country" \
  --controller-country "Verified country" \
  --processing-country "Verified country" \
  --code-dependency-review-id DEPENDENCY-REVIEW-ID \
  --founder-approval
```

Do not substitute guessed country values or placeholder review IDs. The command is expected to stop until actual evidence is supplied. A successful download/hash is not a training approval.

## Execution boundary

This repository connector can commit text source files, not fetch a 2.03 GB external model binary into the secure quarantine. No binary download, hash computation on a downloaded file, real-data training, evaluation, or product validation is claimed by this implementation commit. No GitHub Actions dispatch, main-branch edit, merge or deployment is performed.
