# PUI89 USDA Public-Domain Image Candidates — 2026-12-14

## Scope and decision

This is a source-level discovery register, not a dataset approval or download record. The USDA ARS states that Image Gallery photographs are free of charge and public domain unless otherwise indicated, and asks users to credit the Agricultural Research Service. Do not imply USDA endorsement.

- Official collection: https://www.ars.usda.gov/oc/images/image-gallery/
- Official copyright policy: https://www.ars.usda.gov/oc/images/copyright/
- Independent catalog record: https://catalog.data.gov/dataset/usda-ars-image-gallery
- Publisher/control country: United States (USDA ARS).
- Commercial-use basis: US public-domain statement, subject to exact-image exceptions and any third-party content shown in the photograph.
- Required attribution: photographer name, USDA Agricultural Research Service.
- China-origin/control: no China link identified in the reviewed official records; keep per-asset origin/control evidence in the asset manifest.
- Status: DISCOVERY_CANDIDATE — NOT DOWNLOADED — NOT TRAIN-READY.

## Exact candidate assets

| Candidate | Capture location / source caption | Exact image | Intended relevance | Current use decision |
|---|---|---|---|---|
| USDA-D1111-1 | Fiji Dwarf coconut trees at the Subtropical Horticulture Research Station, Miami, Florida; photo by Alan Meerow | https://www.ars.usda.gov/ARSUserFiles/oc/graphics/photos/may08/d1111-1.jpg | Coconut tree / orchard context | Reference-only; no visible fruit maturity labels |
| USDA-K5728-13 | Manila dwarf coconut palm, Tropical Agriculture Research Station, Mayaguez, Puerto Rico; photo by Scott Bauer | https://www.ars.usda.gov/ARSUserFiles/oc/graphics/photos/jan95/k5728-13.jpg | Coconut crown and visible bunch context | Reference-only; not a four-stage maturity dataset |
| USDA-D4035-1 | RHEX robot hexapod field test, Chihuahuan Desert, New Mexico; photo by R. Scott Van Pelt | https://www.ars.usda.gov/ARSUserFiles/oc/images/photos/sep19/D4035-1.jpg | General field robotics / terrain context | Reference-only; not a Sentinel quadruped dataset |

## Evidence

- USDA ARS Image Gallery page: https://www.ars.usda.gov/oc/images/image-gallery/
- USDA ARS copyright policy: https://www.ars.usda.gov/oc/images/copyright/
- D1111-1 image record: https://www.ars.usda.gov/oc/images/photos/may08/d1111-1/
- K5728-13 image record: https://www.ars.usda.gov/oc/images/photos/jan95/k5728-13/
- D4035-1 image record: https://www.ars.usda.gov/oc/images/photos/sep19/d4035-1/
- Data.gov catalog record: https://catalog.data.gov/dataset/usda-ars-image-gallery

## Mandatory limitations

1. A collection-level public-domain statement is not a substitute for checking each image page for an exception, embedded third-party material, privacy/personality rights, or provenance gaps.
2. These three individual photographs are not representative datasets and do not supply PUI89 labels or independent ground truth.
3. Do not map the coconut photographs to Young Green / Mature Green / Yellow / Brown. Use UNKNOWN for maturity unless independently supported by a valid reference.
4. Do not use model-generated labels or pseudo-labels as ground truth. No human image annotation is authorized.
5. These images cannot substantiate detector mAP, classification accuracy, robot capability, or product validation.
6. Before download, record the exact rights reviewer, evidence URL, timestamp, SHA-256 after download, and permitted purpose in the asset lifecycle register.
7. Keep all media in private research storage/quarantine; never commit raw media to public GitHub.

## Next action

After exact-file review is recorded, add each approved asset to `datasets/sources/internal_media_manifest.json`, run the approved intake workflow, inspect downloaded bytes and hashes, and keep the dataset at QUARANTINE / REFERENCE_ONLY until task-fit and evaluation protocol are independently established.
