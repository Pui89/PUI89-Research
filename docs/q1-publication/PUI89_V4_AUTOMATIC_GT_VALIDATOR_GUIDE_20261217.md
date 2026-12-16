# PUI89 V4 — Automatic Ground-Truth Manifest and Validator Guide

## 1. Purpose

The offline validator in `tools/validate_gt_manifest.py` checks structural and file-integrity requirements for automatic/synthetic GT manifests. It uses only the Python standard library and does not invoke GitHub Actions, external APIs or paid services.

## 2. JSONL record contract

One JSON object per line:

```json
{
  "sample_id": "C01-scene0001-view00",
  "topic_id": "C01",
  "group_id": "tree-or-scene-0001",
  "split": "train",
  "seed": 17,
  "generator_version": "generator-v0.1",
  "gt_source": "procedural_scene_state",
  "gt_rule_version": "c01-appearance-rule-v1",
  "label_status": "known",
  "labels": {"appearance_group": "group_a"},
  "asset_path": "images/C01-scene0001-view00.png",
  "sha256": "REPLACE_WITH_64_CHARACTER_SHA256"
}
```

For insufficient evidence, use `"label_status": "unknown", "labels": {}`. Never convert UNKNOWN to a negative class.

Required fields are checked by the script. Add topic-specific provenance fields where relevant: units, coordinate_frame, camera_intrinsics, camera_extrinsics, simulator_config_hash, source_state_ref, calibration_id, sensor_model_version and rights_record_id.

## 3. Run locally

```bash
python tools/validate_gt_manifest.py data/manifest.jsonl --root data
```

Exit code 0 means schema, path, SHA-256 and group-split checks passed. Exit code 1 means at least one check failed.

## 4. What the validator does not prove

A PASS does not prove:
- The simulator or physical model is valid.
- The GT rule correctly represents the research construct.
- Sensor calibration is correct.
- Dataset licenses permit commercial use or AI training.
- Privacy obligations are satisfied.
- The data are representative or free of all leakage.
- The model is accurate, safe or validated in the physical world.

A separate topic-specific validator must check equations, units, coordinate frames, projection consistency, physically valid ranges and deterministic label rules. Human annotation and pseudo-labels remain prohibited as GT.

## 5. Release gate

Do not train until all required data have provenance and rights approval, manifest validation passes, group-level splits are frozen, and the topic-specific GT validator has passed. Retain command, Python version, stdout/stderr, manifest hash and asset hashes.
