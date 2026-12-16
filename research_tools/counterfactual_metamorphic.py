#!/usr/bin/env python3
"""Counterfactual/metamorphic tests for C01 appearance measurements."""
from __future__ import annotations
import hashlib, json, random
from pathlib import Path
from typing import Any
try:
    from PIL import Image
except ImportError:
    Image = None

ALLOWED_MASK_PROVENANCE = {"SIMULATOR_GEOMETRY", "INDEPENDENT_VERIFIED_SOURCE"}

def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()

def make_counterfactual_pair(image_path: Path, object_mask_path: Path, output_dir: Path,
                             *, mask_provenance: str,
                             gains=(1.04, 0.97, 1.02), offsets=(2.0, -1.0, 1.0),
                             texture_seed=89, max_roundtrip_error=2.0) -> dict[str, Any]:
    """Apply reversible illumination changes and a background-only pixel permutation."""
    if Image is None:
        raise RuntimeError("Pillow_required")
    if mask_provenance not in ALLOWED_MASK_PROVENANCE:
        raise ValueError("explicit_verified_mask_provenance_required")
    if len(gains) != 3 or len(offsets) != 3:
        raise ValueError("three_channel_gains_and_offsets_required")
    if any(not 0.5 <= float(g) <= 1.5 for g in gains):
        raise ValueError("gain_out_of_supported_range")
    if any(not -20 <= float(o) <= 20 for o in offsets):
        raise ValueError("offset_out_of_supported_range")
    with Image.open(image_path) as opened:
        source = opened.convert("RGB")
    with Image.open(object_mask_path) as opened:
        mask = opened.convert("L")
    if mask.size != source.size:
        raise ValueError("object_mask_dimensions_must_match_image")
    mask_pixels = [1 if value >= 128 else 0 for value in mask.getdata()]
    pixels = list(source.getdata())
    transformed, clipped = [], 0
    for pixel in pixels:
        out = []
        for c in range(3):
            raw = float(pixel[c]) * float(gains[c]) + float(offsets[c])
            clipped += int(raw < 0 or raw > 255)
            out.append(max(0, min(255, int(round(raw)))))
        transformed.append(tuple(out))
    bg = [i for i, is_object in enumerate(mask_pixels) if not is_object]
    shuffled = list(range(len(bg)))
    random.Random(int(texture_seed)).shuffle(shuffled)
    original_bg = [transformed[i] for i in bg]
    for target, source_index in enumerate(shuffled):
        transformed[bg[target]] = original_bg[source_index]
    variant = Image.new("RGB", source.size)
    variant.putdata(transformed)
    output_dir.mkdir(parents=True, exist_ok=True)
    canonical_path, variant_path = output_dir / "canonical.png", output_dir / "counterfactual.png"
    source.save(canonical_path, format="PNG")
    variant.save(variant_path, format="PNG")
    errors = []
    for i, is_object in enumerate(mask_pixels):
        if is_object:
            for c in range(3):
                restored = (transformed[i][c] - float(offsets[c])) / float(gains[c])
                errors.append(abs(restored - pixels[i][c]))
    max_error = max(errors, default=0.0)
    status = "PASS" if clipped == 0 and max_error <= float(max_roundtrip_error) else "HOLD"
    return {
        "schema_version": 1, "topic_id": "C01",
        "method": "reversible_channel_affine_plus_background_pixel_permutation",
        "canonical_sha256": sha256(canonical_path), "counterfactual_sha256": sha256(variant_path),
        "source_sha256": sha256(image_path), "simulator_mask_sha256": sha256(object_mask_path),
        "mask_provenance": mask_provenance,
        "transform": {"gains": list(gains), "offsets": list(offsets), "texture_seed": int(texture_seed)},
        "clipped_channel_values": clipped, "object_region_max_roundtrip_error": max_error,
        "counterfactual_pair_status": status,
        "ground_truth_policy": "canonical_pixels_plus_preapproved_deterministic_rules_only",
        "pseudo_label_generated": False, "biological_maturity_inferred": False,
        "harvest_readiness_inferred": False, "training_started": False,
        "limitations": ["Synthetic pairs test controlled invariance, not real-world generalisation.",
                        "Mask provenance is caller-declared and must be independently audited.",
                        "No biological maturity or harvest-readiness inference is made."]
    }

def metamorphic_check(canonical_report: dict, counterfactual_report: dict, *, allowed_delta: float = 1.0) -> dict:
    """Compare deterministic Lab summaries; UNKNOWN must remain UNKNOWN."""
    stage_a, stage_b = canonical_report.get("appearance_stage"), counterfactual_report.get("appearance_stage")
    if stage_a == "UNKNOWN":
        passed = stage_b == "UNKNOWN"
        deltas, reason = {}, "unknown_must_remain_unknown"
    else:
        if stage_a != stage_b:
            return {"status":"FAIL","reason":"appearance_stage_changed",
                    "canonical_stage":stage_a,"counterfactual_stage":stage_b,
                    "pseudo_label_generated":False}
        a, b = canonical_report.get("lab_summary"), counterfactual_report.get("lab_summary")
        if not isinstance(a, dict) or not isinstance(b, dict):
            return {"status":"HOLD","reason":"missing_lab_summary"}
        deltas = {}
        for channel in ("L_star","a_star","b_star"):
            if channel not in a or channel not in b:
                return {"status":"HOLD","reason":"missing_lab_channel"}
            deltas[channel] = abs(float(a[channel]["median"])-float(b[channel]["median"]))
        passed = max(deltas.values(),default=0.0) <= allowed_delta
        reason = "lab_measurement_invariance" if passed else "lab_measurement_changed_beyond_tolerance"
    return {"status":"PASS" if passed else "FAIL","reason":reason,
            "canonical_stage":stage_a,"counterfactual_stage":stage_b,
            "lab_median_deltas":deltas,"allowed_lab_median_delta":allowed_delta,
            "pseudo_label_generated":False}

def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--image",type=Path,required=True)
    parser.add_argument("--simulator-mask",type=Path,required=True)
    parser.add_argument("--mask-provenance",choices=sorted(ALLOWED_MASK_PROVENANCE),required=True)
    parser.add_argument("--out",type=Path,required=True)
    args=parser.parse_args()
    report=make_counterfactual_pair(args.image,args.simulator_mask,args.out,mask_provenance=args.mask_provenance)
    print(json.dumps(report,indent=2))
    return 0 if report["counterfactual_pair_status"]=="PASS" else 2

if __name__=="__main__":
    raise SystemExit(main())
