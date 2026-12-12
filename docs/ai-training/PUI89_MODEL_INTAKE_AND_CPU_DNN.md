# Shared AI Core: model intake and CPU neural baseline

## Model intake gate
Candidate metadata is screened before any binary download. PASS requires explicit evidence references for commercial rights and provenance, separate allowlisted licences for weights and code, HTTPS provenance, exact revision, SHA-256 for weights and code, and non-China source, control and processing. Missing evidence is HOLD. Non-commercial or prohibited China origin/control/processing is REJECT. PASS is only metadata eligibility; it does not authorize download or training.

## CPU neural-network baseline (experimental)
A deterministic one-hidden-layer tanh MLP is available in pure Python for all seven pipeline families. It trains on already-preprocessed numeric features using SGD/backprop, CPU-only and no pretrained weights or network. Depth uses regression; other families use classification.

This is a small neural-network research baseline. It is not a modern deep neural network architecture, pretrained foundation model, or production-grade perception model. Production-grade deep-learning backends remain NOT IMPLEMENTED.

## Runtime
The CLI can select `model_backend=classical` or `model_backend=deep_mlp`. The default remains classical. All runs require the training manifest gate and nonempty train/validation/test splits. The synthetic harness is designed to exercise all 12 workstreams with both backend modes, but has NOT YET BEEN EXECUTED in the repository runtime.

Real-data approval remains separate and CLOSED until file-level rights, origin/control/processing, provenance, privacy, annotation, integrity, grouped splits, zero-cost compute and Founder approval are all recorded.
