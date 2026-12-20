# PUI89 Multimodal Synthetic Simulation — 12 Topics × 6 Products

Status: IMPLEMENTED IN REPOSITORY (pending review and execution); tests are authored but not executed.

## Purpose

Add a deterministic, zero-dependency procedural simulation layer above the existing structured synthetic records. It emits:
- RGB images as portable PPM files.
- Ordered temporal frame sequences suitable for video encoding.
- Topic-specific procedural scene geometry as Wavefront OBJ meshes, in metres (12 distinct topic profiles).
- Topic-specific sensor traces as JSONL with declared units, a 0.1 s timebase, deterministic equation-driven state updates, and 12 explicitly uncalibrated profiles.
- SHA-256 inventory and a 72-cell product/topic evidence registry.

## Run

```bash
python -m research_tools.generate_multimodal_12topic --output-dir runs/pui89_multimodal_12topic --count 2 --workers 12 --frames-per-scene 4 --seed 8901
```

This creates 24 scenes, 96 RGB frames, 96 semantic masks, 96 depth-preview maps, 24 OBJ meshes, and 24 sensor traces. The exact count scales with `--count` and `--frames-per-scene`. The output directory must be empty or absent.

Optional video encoding:

```bash
python -m research_tools.generate_multimodal_12topic --output-dir runs/pui89_multimodal_video --count 2 --workers 12 --frames-per-scene 12 --encode-video
```

Video encoding uses an already-installed local `ffmpeg` only. It is not downloaded or installed. If unavailable, the frame sequence is retained and marked `FFMPEG_NOT_AVAILABLE` / `FRAME_SEQUENCE_ONLY_NOT_ENCODED`.

Audit generated artifacts without training or modifying them:

```bash
python -m research_tools.audit_multimodal_12topic --input-dir runs/pui89_multimodal_12topic
```

A PASS covers file hashes/byte counts, modality inventory, topic/product ownership, workstream lane counts, OBJ face-index integrity, sensor-channel/unit consistency, profile/timebase identity, finite numeric values, and monotonic sensor timebases only; it is not physical or simulator-fidelity validation.

## Evidence boundaries

- One canonical topic dataset belongs to its declared owner product: two topics per product.
- The 72 workstream matrix contains 12 owner-evidence lanes and 60 transfer-review HOLD lanes. No cross-product evidence inheritance.
- All labels originate from deterministic procedural scene state. No human annotation, manual correction, pseudo-labels, or AI predictions as ground truth.
- RGB rasterization, masks, depth previews, and all 12 topic-specific OBJ geometry profiles are intentionally simple procedural proxies. The geometry is not CAD, a calibrated digital twin, or a physically validated model. Masks are exact only for the generator's own 2D silhouette function; depth PGM files are 8-bit previews, not calibrated metric depth products. Sensor traces are synthetic channels with declared units/noise, not calibrated physical sensors.
- Sensor traces now use deterministic time-series equations (including stereo disparity/depth, terrain vibration/contact, luggage impact pulses, a lumped thermal/fan recurrence, flood-dependent vehicle/scooter states, and steering/friction coupling). These are illustrative proxy dynamics with declared assumptions, not calibration, validated physics, or hardware characterization. A 0.1 s sample interval is used across profiles.
- Video is an ordered frame sequence unless optional local ffmpeg encoding succeeds.
- This does not establish photorealism, physical realism, simulator fidelity, model accuracy, safety, novelty, product readiness, or Q1 readiness.
- Sensor trace audits additionally check profile identity, 0.1 s sample interval, and finite numeric values. Training and physical validation remain NOT PERFORMED. Real data rights/provenance approval is a separate gate.

## Outputs

`multimodal_manifest.json` records owner product, topic, per-file SHA-256, modality paths, channel units, product-scoped evidence, and cross-product HOLD states.
