# PUI89 Operational Real-Media Intake Kit
**Version:** 1.0  
**Date:** 2026-12-12  
**Scope:** Six products × 12 Q1 topics total (two topics per product); 120 lower-level perception tasks are specified (20 per product, 10 per topic).

## Purpose
This kit turns the global acquisition pathways into a repeatable intake operation. It accepts real images, real video, depth, LiDAR, thermal, IMU, GNSS, CAN/vehicle telemetry, robot state, force/contact, agricultural and environmental sensor records.

**This is an intake specification, not a public upload endpoint.** Do not upload sensitive or restricted media to a public Git repository. Transfer media only through a separately approved private, access-controlled route. Do not put raw media, personal data, credentials or signed permissions in Git history.

## 1. Accepted submission types
- **Images:** original JPEG/PNG/TIFF/RAW, with capture time, camera and calibration metadata where available.
- **Video:** original MP4/MOV/MKV or publisher-native format; preserve original frame rate, timestamps and audio only when necessary and lawful.
- **Depth / 3D:** depth maps, stereo pairs, point clouds, meshes and calibration files.
- **Time series:** IMU, GNSS, wheel odometry, CAN/vehicle telemetry, robot joint/state, force/contact, temperature, humidity and other sensor streams.
- **Documents:** source licence, permission grant, consent record, data dictionary, sensor specification and annotation guide. Store restricted documents privately; record evidence references in the manifest.

Never convert/re-encode originals before hashing. Derived files receive new asset IDs and retain a link to the source asset.

## 2. Minimum intake sequence
1. **Register source:** assign an intake ID and source owner/publisher.
2. **Map scope:** select one or more products and P01–P12 topics; do not leave the mapping implicit.
3. **Record rights before copying:** attach exact licence/permission evidence and state whether commercial AI training, evaluation, derivatives, retention and deployment are allowed.
4. **Privacy and safety screen:** identify people, faces, plates, voices, precise locations, private spaces, minors, sensitive activities and hazardous capture conditions.
5. **Inventory first:** record filenames, sizes, formats, modalities, timestamps, sensor rates, calibration and published checksums without downloading large collections.
6. **Sample only if permitted:** choose the smallest representative sample; quarantine it; do not annotate or train while conditional/held.
7. **Verify bytes:** calculate SHA-256 after lawful acquisition; retain original files read-only.
8. **Approve annotations and splits:** document ontology, annotator QA, group-level split and frozen test set.
9. **Train only from a signed-off manifest:** asset-level approval, exact purpose, model, code/config and reproducible run record required.

## 3. Product-specific capture checklist
| Product | Real-world capture checklist |
|---|---|
| Coconut Harvest AI | Whole palm and canopy; bunch close/mid/wide views; four expert colour classes (Young Green, Mature Green, Yellow, Brown); bunch mask; peduncle/cut-point; depth/stereo/LiDAR if available; tree and arm pose; reach/geometry; wind, rain, light and occlusion; cut result, damage and harvest outcome. Other crops are transfer data only, not coconut maturity ground truth. |
| PUI89 Sentinel | RGB/depth/thermal; LiDAR; IMU; joint/leg state; foot contact/force; terrain type, slope, steps, mud, grass and wetness; obstacle clearance; slip, localization drift, recovery, operator intervention and task outcome. |
| AI HOME | Consented common-area RGB/depth/thermal; room geometry; doors, stairs and obstacles; people-presence without identity; event timestamps; sensor failures, near-misses and human override. Exclude bedrooms, bathrooms and private conversations. |
| AI NOMAD | Suitcase-mounted/external RGB/depth; IMU; wheel odometry; localization; curb, ramp, lift/elevator and door transitions; crowds/obstacles; surface/weather; luggage stability; human-aware distance; alert and intervention outcomes. |
| PUI89 AI Global SUV | Surround/forward RGB video; depth/LiDAR/radar if available; IMU/GNSS; road-user labels and tracks; lane/road geometry; weather/night/glare; measured water depth and wading conditions; vehicle telemetry; advisory decisions and safety outcomes. |
| PUI89 AI Step-Through Scooter | Rider/vehicle-mounted video; road users and interactions; road surface/potholes; measured water depth; visibility/weather; IMU, speed, braking and steering signals where available; alert timing and controlled-test outcomes. |

## 4. P01–P12 mapping
P01 Detection/recognition · P02 Segmentation/boundaries · P03 Metric geometry/3D · P04 Spatial reasoning/localization · P05 Temporal perception/tracking · P06 Sensor fusion · P07 Uncertainty/OOD/failure detection · P08 Adverse conditions/robustness · P09 Physical interaction/action context · P10 Safety/privacy/human-aware operation · P11 Generalisation/data integrity/provenance · P12 Decision quality/system outcomes.

Each submitted asset can map to multiple topics. Record only topics genuinely supported by its modality and labels.

## 5. Rights and gate fields
Allowed gate values: D0, D0.5, D1-L, D1-M, D1-S, D2, D3, D4, D5, D6, D7, D8.  
Allowed decision values: PASS, CONDITIONAL, HOLD, REJECT.

- CONDITIONAL/HOLD/REJECT assets must not enter training.
- Public availability does not establish commercial AI-training rights.
- A licence for source code or a paper does not automatically cover media files.
- China-origin media may be assessed as data under the same rights/privacy/quality gates; this does not authorize China-origin or China-controlled technology dependencies.
- No scraping personal cloud drives/social accounts; no assumed permission from press kits or product marketing.
- No paid cloud/GPU/API/storage; no unapproved Actions; no external outreach or agreements without Founder approval.

## 6. Suggested private storage layout
```text
/intake/<INT-ID>/
  source-record/
    source-metadata.json
    rights-evidence/
    consent-evidence/
  inventory/
    files.csv
    checksums.sha256
  quarantine/
    originals-read-only/
  annotations/
  splits/
  approvals/
  run-records/
```
Keep raw data out of Git. Put only non-sensitive templates, schemas and status summaries in the repository.

## 7. Before any model run
Require all of the following:
- Asset-level D2 rights PASS and D3 privacy PASS.
- D4 integrity/quality PASS.
- D5 annotation approval where labels are required.
- D6 leakage-resistant split approval.
- A frozen manifest containing exact asset IDs and SHA-256 values.
- Explicit training authorization for the stated model, purpose and product.
- A run record with code/model versions, configuration, compute environment, seed, logs, metrics and evaluation split.

A dataset candidate, download link, quarantine copy or draft annotation is not a training-ready dataset.
