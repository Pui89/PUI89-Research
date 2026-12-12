# PUI89 Annotation & Preparation Protocol Template

Status: TEMPLATE — requires topic owner approval before annotation.
Use one protocol per topic, dataset release and annotation task.

## Identity and scope
- Protocol ID / version:
- Product and topic (P01–P12):
- Dataset ID / release / subset IDs:
- Asset classes: REAL_CAPTURE / SIMULATED_RENDER / SYNTHETIC_GENERATED (keep separate):
- Permitted processing and intended use:
- Rights/privacy gate references:

## Annotation ontology
- Label names and definitions:
- Inclusion / exclusion rules:
- Boundary and ambiguity rules:
- Temporal event start/end convention (video):
- Coordinate frame, units and reference origin (spatial/sensor):
- Unknown / not-visible / not-applicable labels:
- Prohibited inference (do not infer from filename or context):

## Modality preparation
- Images: resolution, orientation, color space, EXIF policy, duplicate policy.
- Video: original file ID, codec, FPS, timestamps, frame sampling rule, clip boundaries; sampled frames remain linked to source video and are not independent capture events.
- Sensor: sensor model, units, sample rate, calibration version, coordinate frame, clock source, synchronization offset and missing-data policy.
- Depth/LiDAR/thermal: units, scale, validity mask, calibration and transformation provenance.
- Every transformation must record input asset IDs, tool/version, parameters and output hash.

## Annotation quality
- Annotator qualification and instructions:
- Double-label percentage / adjudication:
- Inter-annotator agreement metric and acceptance threshold:
- Expert ground-truth method:
- Disagreement and uncertainty policy:
- Audit sample and correction log:

## Data splitting and leakage control
- Group key (orchard/site/person/vehicle/route/session/device/date as appropriate):
- Train / validation / test assignment:
- Duplicate and near-duplicate checks:
- Temporal leakage prevention:
- Cross-site / cross-domain external evaluation plan:

## Sign-off
- Rights/privacy gate reviewer:
- Technical reviewer:
- Topic owner:
- Founder approval:
- Date / version:
