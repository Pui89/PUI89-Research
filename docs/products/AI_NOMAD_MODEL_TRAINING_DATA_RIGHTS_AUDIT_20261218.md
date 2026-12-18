# PUI89 AI NOMAD — Model Training-Data Provenance and Commercial-Rights Audit (2026-12-18)

**Scope:** First-pass audit of four candidate checkpoints for canonical N02.  
**Status:** DISCOVERED / PARTIALLY SCREENED.  
**Decision:** HOLD — no model approved for commercial deployment or training dependency.  
**Cost boundary:** No paid API, hosted inference, paid cloud/GPU or purchase. No download or runtime test performed by this audit.

## 1. Why this audit is separate from the model license shortlist

A permissive license on a model repository or checkpoint does not automatically establish that every upstream training example, pretrained backbone, annotation, audio/video recording, or derived artifact was cleared for commercial AI training and downstream commercial use.

PUI89 requires file-level rights, provenance, privacy review and SHA-256 before using any dataset file. For pretrained models, apply an equivalent artifact-level review: exact repository and immutable revision, weight and code license, upstream lineage, disclosed training corpus, corpus-level and source-level rights, privacy constraints, and dependency provenance.

## 2. Candidate audit

### A. facebook/detr-resnet-50

- Repository-listed model license: Apache-2.0.
- Model card says trained on COCO 2017 object detection (118k annotated images).
- COCO's official terms say annotations and website are CC BY 4.0, but the COCO Consortium does not own image copyrights; image use must follow Flickr terms, and users accept responsibility for copyrighted copies.
- The repository record does not itself establish commercial training rights for every source image.
- Result: **MODEL LICENSE SCREEN — PASS (provisional); TRAINING-DATA COMMERCIAL RIGHTS — HOLD.**
- Use only as a research baseline pending source-level rights review. Do not infer that Apache-2.0 weights clear all image rights.

Sources:
- https://huggingface.co/facebook/detr-resnet-50
- https://cocodataset.org/dataset/termsofuse.htm

### B. microsoft/Florence-2-base

- Repository-listed model license: MIT.
- Model card describes Florence-2 as pretrained on FLD-5B, reported as 5.4 billion annotations over 126 million images.
- The public model card and documentation reviewed for this audit do not provide a file-level rights ledger sufficient to verify commercial AI-training rights and provenance for all underlying image sources.
- The loading example uses `trust_remote_code=True`; inspect the exact source, pin an immutable revision and review the software supply chain before execution.
- Result: **MODEL LICENSE SCREEN — PASS (provisional); TRAINING-DATA RIGHTS / PROVENANCE — HOLD; CUSTOM-CODE SECURITY REVIEW — PENDING.**
- Do not execute unreviewed remote code or treat model-generated captions/detections as ground truth.

Sources:
- https://huggingface.co/microsoft/Florence-2-base
- https://huggingface.co/microsoft/Florence-2-base/blob/main/LICENSE

### C. qualcomm/YamNet

- Repository-listed license: MIT; Qualcomm model listing also states MIT.
- The repository says the model was trained on Google's AudioSet dataset.
- AudioSet describes 2,084,320 human-labeled 10-second clips drawn from YouTube videos. Google's download page states the dataset is made available under CC BY 4.0, and the ontology under CC BY-SA 4.0.
- AudioSet provides video IDs, timestamps, labels and extracted features; the original recordings remain YouTube-origin content. The public dataset license statement alone does not prove that every underlying recording has commercial AI-training rights compatible with PUI89's file-level policy.
- Qualcomm's model repository explicitly points to the original trained model license and a separate deployment-model license document; preserve and inspect both for the exact checkpoint/export used.
- Result: **MODEL LICENSE SCREEN — PASS (provisional); RECORDING-LEVEL COMMERCIAL RIGHTS — HOLD; EXACT DEPLOYMENT ARTIFACT LICENSE — PENDING.**
- Audio is optional for N02; do not enable always-on recording. If evaluated, use local processing, a physical microphone cutoff, no default retention/upload, and an explicit privacy assessment.

Sources:
- https://huggingface.co/qualcomm/YamNet
- https://huggingface.co/qualcomm/YamNet/blob/main/LICENSE
- https://research.google.com/audioset/download.html
- https://research.google.com/audioset/dataset/index.html

### D. AutonLab/MOMENT-1-small

- Repository-listed model license: MIT.
- Model card describes a general-purpose time-series foundation model for forecasting, classification, anomaly detection and imputation.
- The associated Timeseries-PILE dataset card also lists MIT and describes a collection of more than five publicly available time-series databases, across 13 domains.
- The high-level dataset card does not, by itself, provide a complete per-source rights ledger for all constituent databases, nor demonstrate that every underlying record is cleared for commercial AI training.
- Result: **MODEL LICENSE SCREEN — PASS (provisional); CONSTITUENT-DATASET RIGHTS / PROVENANCE — HOLD.**
- This is a useful candidate for IMU and sensor time-series research, but not a safety-certified sensor-fault detector.

Sources:
- https://huggingface.co/AutonLab/MOMENT-1-small
- https://huggingface.co/datasets/AutonLab/Timeseries-PILE

## 3. Comparative decision

| Candidate | Listed checkpoint license | Disclosed training source | Commercial training-data rights | Current decision |
|---|---|---|---|---|
| DETR ResNet-50 | Apache-2.0 | COCO 2017; ResNet backbone lineage also requires checking | Not established for all image files | HOLD |
| Florence-2-base | MIT | FLD-5B | File-level source rights not established in reviewed materials | HOLD |
| YamNet | MIT (repository); deployment export has separate license notice | AudioSet / YouTube-origin clips | Recording-level rights not established by dataset label license alone | HOLD |
| MOMENT-1-small | MIT | Timeseries-PILE | Per-constituent dataset rights not fully established | HOLD |

No candidate has passed the complete PUI89 commercial-rights and provenance gate. This is not a legal conclusion that use is prohibited; it is an evidence-based decision that approval has not been demonstrated.

## 4. PUI89 approval gate for pretrained models

Before any candidate is approved:

1. Record exact repository, immutable commit/revision, file names, file sizes and SHA-256.
2. Save the exact LICENSE and model card at that revision.
3. Trace upstream model, backbone, adapters, tokenizer, processor, label map and exported deployment files.
4. Obtain the training-data statement and source-level rights evidence; record unknown or excluded sources explicitly.
5. Confirm commercial-use and AI-training rights for every required source artifact; do not substitute a generic dataset license for source-image/audio/video rights.
6. Check privacy, personal data, consent, sensitive content and retention restrictions.
7. Verify non-China origin/control of the model, weights, upstream dependencies, platform and infrastructure under PUI89 policy.
8. Inspect code and dependencies, especially custom remote code; pin versions and disable network access for inference.
9. Only then download into quarantine, verify SHA-256 and run an offline CPU smoke test.
10. Evaluate each model independently on deterministic synthetic N02 scenarios. Keep synthetic ground truth separate from measured physical ground truth. No human annotation, manual correction or pseudo-labels.

## 5. Current stage status

- Candidate discovery: **DISCOVERED**
- Repository license screen: **PRELIMINARY PASS** for listed permissive licenses
- Upstream code/weight lineage: **PARTIAL**
- Training-data commercial rights: **HOLD / NOT ESTABLISHED**
- China-origin/control review: **PENDING per exact artifact and dependency**
- Security review: **PENDING**
- Download / SHA-256: **NOT DONE**
- Offline runtime test: **NOT DONE**
- N02 benchmark: **NOT DONE**
- Model approval: **HOLD**
- Product integration: **NOT IMPLEMENTED**

**Conclusion:** Continue with synthetic-only evaluation planning and source-rights verification. Do not designate a production model yet.
