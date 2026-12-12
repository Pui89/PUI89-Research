# Shared AI Core: model intake and deep CPU backend

## Model intake gate
Candidate metadata is screened before any binary download. PASS requires explicit commercial-use rights, an allowlisted permissive licence, HTTPS provenance, exact revision, SHA-256 for weights and code, and non-China source, beneficial control and processing. Unknown/missing evidence is HOLD. Non-commercial or prohibited China origin/control/processing is REJECT. PASS is only metadata eligibility; it does not authorize training or Founder approval.

## CPU deep-learning backend
A deterministic one-hidden-layer tanh MLP is available in pure Python for all seven pipeline families. It trains on already-preprocessed numeric features, with SGD/backprop, CPU-only and no pretrained weights or network. Depth uses regression; other families use classification. It is a baseline research implementation, not a production model.

## Runtime
The CLI can select `model_backend=classical` or `model_backend=deep_mlp`. The default remains classical. All runs require the training manifest gate and nonempty train/validation/test splits. Real-data approval remains separate and closed until file-level rights, origin/control/processing, provenance, privacy, annotation, integrity, grouped splits, zero-cost compute and Founder approval are all recorded.
