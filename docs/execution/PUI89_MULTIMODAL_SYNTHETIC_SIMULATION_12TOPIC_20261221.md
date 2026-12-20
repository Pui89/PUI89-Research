# PUI89 Multimodal Synthetic Simulation — 12 Topics × 6 Products

Status: IMPLEMENTED IN REPOSITORY (pending review and execution); not tested or validated.

## Purpose

Add a deterministic, zero-dependency procedural simulation layer above the existing structured synthetic records. It emits:
- RGB images as portable PPM files.
- Ordered temporal frame sequences suitable for video encoding.
- Simple scene geometry as Wavefront OBJ meshes, in metres.
- Topic-specific sensor traces as JSONL with declared units.
- SHA-256 inventory and a 72-cell product/topic evidence registry.

## Run

```bash
python -m research_tools.generate_multimodal_12topic --output-dir runs/pui89_multimodal_12topic --count 2 --workers 12 --frames-per-scene 4 --seed 8901
```

This creates 24 scenes, 96 RGB frames, 96 semantic masks, 96 depth previews, 24 OBJ meshes, and 24 sensor traces. The exact count scales with `--count` and `--frames-per-scene`. The output directory must be empty or absent.

Optional video encoding:

```bash
python -m research_tools.generate_multimodal_12topic --output-dir runs/pui89_multimodal_video --count 2 --workers 12 --frames-per-scene 12 --encode-video
```

Video encoding uses an already-installed local `ffmpeg` only. It is not downloaded or installed. If unavailable, the frame sequence is retained and marked `FFMPEG_NOT_AVAILABLE` / `FRAME_SEQUENCE_ONLY_NOT_ENCODED`.

Audit the generated output without training or modifying it:\n\n```bash\npython -m research_tools.audit_multimodal_12topic --input-dir runs/pui89_multimodal_12topic\n```\n\nThe audit checks SHA-256/byte counts, artifact inventory, topic/product ownership, workstream lane counts, and sensor-channel/unit consistency. A PASS is an artifact-integrity result only.\n\n## Evidence boundaries

- One canonical topic dataset belongs to its declared owner product: two topics per product.
- The 72 workstream matrix contains 12 owner-evidence lanes and 60 transfer-review HOLD lanes. No cross-product evidence inheritance.
- All labels originate from deterministic procedural scene state. No human annotation, manual correction, pseudo-labels, or AI predictions as ground truth.
- RGB rasterization, semantic masks, depth previews and OBJ geometry are intentionally simple procedural proxies. The mask is exact only for the generator's own 2D silhouette function; the depth PGM is an 8-bit visualization encoding, not a calibrated metric depth product. Sensor traces are synthetic channels with declared units/noise, not calibrated physical sensors.
- Video is an ordered frame sequence unless optional local ffmpeg encoding succeeds.
- This does not establish photorealism, physical realism, simulator fidelity, model accuracy, safety, novelty, product readiness, or Q1 readiness.
- Training and physical validation remain NOT PERFORMED. Real data rights/provenance approval is a separate gate.

## Outputs

`multimodal_manifest.json` records owner product, topic, per-file SHA-256, modality paths, channel units, product-scoped evidence, and cross-product HOLD states.
