"""Run a tiny synthetic CAD-only PUI89 3D inspection example."""
import json
from single_image_3d import (
    audit_split_leakage, evaluate_dimensions, generate_box_ground_truth,
    reliability_report,
)

train = generate_box_ground_truth(
    cad_id="demo-box-001", family_id="box-family-A",
    dimensions_mm={"x": 30.0, "y": 20.0, "z": 10.0},
    visible_axes=("x", "y", "z"), split="train",
)
metrics = evaluate_dimensions(
    {"x": 30.0, "y": 20.0, "z": 10.0},
    {"x": 30.08, "y": 19.96, "z": 10.04},
    tolerance_mm=0.10,
)
reliability = reliability_report([0.12, 0.08], [0.08, 0.04])
leakage = audit_split_leakage([
    {"sample_id": train["sample_id"], "split": "train", "cad_family_id": "box-family-A"}
])
print(json.dumps({
    "notice": "synthetic software demonstration only; no image reconstruction or physical metrology",
    "cad_ground_truth": train,
    "dimension_metrics": metrics,
    "reliability_example": reliability,
    "split_audit": leakage,
}, indent=2, sort_keys=True))
