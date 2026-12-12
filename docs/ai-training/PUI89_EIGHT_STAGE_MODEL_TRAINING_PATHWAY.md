# PUI89 Eight-Stage Model Training Pathway

Status: IMPLEMENTED AS AN EXECUTION STANDARD; real-data execution remains gated.
Scope: all 12 canonical PUI89 research topics (P01-P12), six products, Shared AI Core.
Branch: `feature/global-real-media-intake-policy-v2`. Main branch is not changed. No merge or deployment is authorized.

## Mandatory eight-stage path

1. **Discover** — search globally for real images, video, RGB-D, depth, LiDAR, robotics telemetry and sensor datasets. Record the publisher, canonical item page, modality, capture conditions, country of origin, owner/controller and processing jurisdiction. Candidate sources are leads, not approved assets.
2. **Preview** — inspect the dataset landing page, sample files, metadata, schema, class distribution, file counts, timestamps, calibration, subject/source identifiers and quality. Do not download bulk data during preview. Record a preview evidence URL and reviewer decision.
3. **Rights Gate** — require item-level provenance and explicit permission for commercial use, machine-learning/AI training and adaptation. Review attribution/share-alike obligations, third-party embedded media, privacy/consent, ownership, controller and processing locations. Free access is not a license. China-origin real media may be considered under the Founder-approved media exception; China-controlled ownership, control or processing remains excluded. This exception does not apply to hardware, models, software, cloud or other technology resources. PASS is asset- and use-specific; CONDITIONAL/HOLD/REJECT cannot proceed.
4. **Intake** — only after Rights Gate PASS and recorded Founder download approval, download through the allowlisted HTTPS intake tool into private quarantine. Record SHA-256, source URL, retrieval time, license evidence and chain of custody. Never train directly from quarantine.
5. **Annotation** — map labels to the canonical topic schema; document label guide, annotator, expert adjudication, uncertainty, class balance and quality checks. Split by source/subject/group; keep near-duplicate frames together; use temporal holdout for video/sensor sequences. Freeze test split before model selection.
6. **Train** — require a TRAIN-READY manifest, Founder training approval and an approved zero-cost compute backend. Start with CPU-compatible baseline and small subsets. Record code/model/data hashes, configuration, hardware, runtime and compute cost. Do not imply production readiness from a smoke test.
7. **Inference** — run on a frozen, unseen test set and separately tracked out-of-distribution cases. Store predictions, confidence, abstentions, latency, errors and evidence references. No safety-critical actuation; product outputs remain advisory until separately validated.
8. **Evaluation** — publish a per-topic report with sample counts, split integrity, class metrics, confidence intervals where feasible, calibration, latency, failure/OOD cases, subgroup/environment breakdown, reproducibility hashes and explicit limitations. Human expert review is required before VALIDATED status.

## Shared controls

- Commercial use + AI training + adaptation rights are all required.
- No paid APIs, subscriptions, cloud GPU, purchases or paid services. CPU is the first engineering baseline; a CPU machine must still have adequate RAM/storage and acceptable runtime.
- Private quarantine must not be treated as a training dataset.
- No model is called trained until an actual training run on approved real data is recorded.
- No inference or evaluation result is called real-world validation unless the input data, split, protocol and evidence are recorded.
- Never use Kaggle. No unapproved GitHub Actions. No edits to main, merge or deployment without explicit Founder approval.
- All 60 cross-product transfer candidates remain HOLD until product adapter, label mapping and safety review are approved.

## P01-P12 execution lanes

| Topic | Product / work | Initial data focus | Evaluation emphasis |
|---|---|---|---|
| P01 | Coconut maturity / bunch-state | Real coconut RGB images and video; stage labels | Macro-F1, balanced accuracy, per-stage recall, calibration |
| P02 | Coconut bunch 3D localization | RGB-D, depth, LiDAR, calibrated orchard captures | XYZ error, 3D position error, PCK at approved tolerance |
| P03 | HOME identity-free indoor hazards | Indoor RGB/depth/thermal; privacy-safe hazard labels | mAP/mIoU, false alarms, privacy leakage review |
| P04 | HOME indoor navigation state | RGB-D, odometry, IMU and navigation sequences | Macro-F1, transition confusion, change latency |
| P05 | Sentinel terrain classification | Outdoor/off-road RGB, video, depth and point clouds | Macro-F1, per-terrain recall, calibration |
| P06 | Sentinel stability/recovery events | Synchronized robot video, IMU, joint/odometry telemetry | Event-F1, detection latency, missed events, false alarms/hour |
| P07 | NOMAD traversability | Wheeled-robot RGB-D, surface and slope data | Per-surface precision/recall, false-safe rate |
| P08 | NOMAD wheel/terrain failure events | Wheel odometry/current, IMU, video, failure sequences | Event-F1, latency, false alarms/hour |
| P09 | SUV temporal road hazards | Road video, camera/radar/LiDAR where rights permit | mAP, time-to-detection, tracking IDF1 if labels exist |
| P10 | SUV evidence-conditioned risk | Road scenes with verified hazard/risk outcomes | Brier score, calibration, false reassurance, abstention |
| P11 | Scooter flood-depth estimation | Video/depth with measured water-depth ground truth | MAE, RMSE, bias, error by depth band |
| P12 | Scooter action-conditioned future state | Synchronized video, IMU, speed, braking/throttle/steering and outcomes | State accuracy, ADE/FDE if trajectories exist, unsafe prediction rate |

## Current known baseline (must be refreshed from evidence)

- 12 discovery plans exist.
- Four candidate source leads were recorded in the discovery register; they are not yet verified assets.
- Assets with Rights Gate PASS: 0.
- Real media downloaded to quarantine: 0.
- Train-ready real datasets: 0.
- Real-data training runs: 0.
- Real-data unseen inference runs: 0.
- Real-data evaluation reports: 0.
- Synthetic CPU verification has passed previously; it is not real-data training or product validation.

## Definition of done for each topic

A topic is **DISCOVERY-COMPLETE** only when source leads and preview evidence are recorded.
A dataset is **RIGHTS-PASS** only when item-level commercial/AI-training/adaptation permissions and privacy/jurisdiction evidence are reviewed.
An asset is **INTAKED** only when approved, quarantined and SHA-256 hashed.
A dataset is **ANNOTATION-READY** only when label schema, expert QC and split policy are recorded.
A topic is **TRAINED** only with an actual run on approved data and an approved backend.
A topic is **INFERENCE-TESTED** only with predictions on a frozen unseen split.
A topic is **EVALUATED** only with a reproducible report and expert review.
A topic is **VALIDATED** only after Founder-approved product-specific acceptance criteria and real-world test evidence.

Do not convert missing evidence into PASS. Report blockers and next actions explicitly.
