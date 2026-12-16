"""Generate a deterministic CAD-box image benchmark without dependencies.

All labels are generated analytically from known parameters. Multiple views of
one CAD family always remain in one split. Output images are ASCII PPM files.
"""
import argparse
import hashlib
import json
import random
from pathlib import Path

from single_image_3d import generate_box_ground_truth, render_box_ppm, sha256_json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", default="synthetic_box_benchmark")
    parser.add_argument("--families", type=int, default=30)
    parser.add_argument("--views-per-family", type=int, default=3)
    parser.add_argument("--seed", type=int, default=8901)
    parser.add_argument("--size", type=int, default=192)
    args = parser.parse_args()
    if args.families < 4 or args.views_per_family < 1 or args.size < 32:
        parser.error("families >= 4, views-per-family >= 1, and size >= 32 are required")

    rng = random.Random(args.seed)
    family_order = list(range(args.families))
    rng.shuffle(family_order)
    train_end = max(1, int(args.families * 0.70))
    validation_end = max(train_end + 1, int(args.families * 0.85))
    validation_end = min(validation_end, args.families - 1)
    split_by_family = {}
    for rank, family_index in enumerate(family_order):
        split_by_family[family_index] = "train" if rank < train_end else (
            "validation" if rank < validation_end else "test"
        )

    root = Path(args.out)
    image_dir, label_dir = root / "images", root / "labels"
    image_dir.mkdir(parents=True, exist_ok=True)
    label_dir.mkdir(parents=True, exist_ok=True)
    manifest_path = root / "manifest.jsonl"
    records = []
    for family_index in range(args.families):
        family_id = f"cad-family-{family_index:05d}"
        dimensions = {
            "x": round(rng.uniform(12.0, 80.0), 3),
            "y": round(rng.uniform(12.0, 80.0), 3),
            "z": round(rng.uniform(8.0, 60.0), 3),
        }
        split = split_by_family[family_index]
        for view_index in range(args.views_per_family):
            azimuth, elevation = 20.0 + 25.0 * view_index, 15.0 + 8.0 * (view_index % 3)
            cad_id = f"{family_id}-view-{view_index:02d}"
            gt = generate_box_ground_truth(
                cad_id=cad_id, family_id=family_id, dimensions_mm=dimensions,
                visible_axes=("x", "y", "z"), split=split,
            )
            ppm = render_box_ppm(
                dimensions, width=args.size, height=args.size,
                azimuth_degrees=azimuth, elevation_degrees=elevation,
            )
            stem = gt["sample_id"].replace(":", "_")
            image_name, label_name = f"{stem}.ppm", f"{stem}.json"
            image_bytes = ppm.encode("ascii")
            image_hash = hashlib.sha256(image_bytes).hexdigest()
            (image_dir / image_name).write_bytes(image_bytes)
            label = {
                **gt, "image_file": f"images/{image_name}", "image_sha256": image_hash,
                "camera_model": "orthographic_synthetic",
                "camera_azimuth_degrees": azimuth, "camera_elevation_degrees": elevation,
                "rights_status": "SELF_GENERATED_SYNTHETIC",
                "human_annotation_used": False, "pseudo_labels_used": False,
            }
            label["record_sha256"] = sha256_json(label)
            (label_dir / label_name).write_text(
                json.dumps(label, indent=2, sort_keys=True) + "\n", encoding="utf-8"
            )
            records.append({
                "sample_id": gt["sample_id"], "split": split,
                "cad_family_id": family_id, "sha256": image_hash,
                "source_id": family_id, "image_file": f"images/{image_name}",
                "label_file": f"labels/{label_name}",
            })

    with manifest_path.open("w", encoding="utf-8") as stream:
        for record in records:
            stream.write(json.dumps(record, sort_keys=True) + "\n")
    summary = {
        "schema_version": "pui89.synthetic-box-benchmark.v0.1",
        "families": args.families, "views_per_family": args.views_per_family,
        "samples": len(records),
        "split_family_counts": {
            split: len({r["cad_family_id"] for r in records if r["split"] == split})
            for split in ("train", "validation", "test")
        },
        "seed": args.seed, "image_format": "ASCII PPM P3",
        "ground_truth": "analytic parametric CAD; no human annotation or pseudo-labels",
        "limitations": [
            "box primitives only; not general CAD import",
            "orthographic synthetic renderer; not photorealistic or smartphone camera simulation",
            "no learned image-to-3D reconstruction model",
            "not physical metrology validation",
        ],
        "manifest": "manifest.jsonl",
    }
    (root / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
