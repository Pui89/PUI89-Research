"""Analytic synthetic-CAD ground truth for additional 3D primitive families.

Research-only geometry utilities. No image inference, human annotation, or
pseudo-labeling is performed here. Dimensions are in millimetres.
"""
from __future__ import annotations

import hashlib
import json
import math
from typing import Any, Dict

from single_image_3d import EvidenceError, ALLOWED_SPLITS

SCHEMA_VERSION = "pui89.single-image-3d.primitives.v0.1"


def _positive(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise EvidenceError(f"{name} must be a finite positive number")
    value = float(value)
    if not math.isfinite(value) or value <= 0:
        raise EvidenceError(f"{name} must be a finite positive number")
    return value


def _identity(cad_id: str, family_id: str, split: str) -> None:
    if not isinstance(cad_id, str) or not cad_id.strip():
        raise EvidenceError("cad_id is required")
    if not isinstance(family_id, str) or not family_id.strip():
        raise EvidenceError("family_id is required")
    if split not in ALLOWED_SPLITS:
        raise EvidenceError("split must be train, validation, or test")


def _seal(payload: Dict[str, Any]) -> Dict[str, Any]:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    payload["ground_truth_sha256"] = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    return payload


def generate_cylinder_ground_truth(
    *, cad_id: str, family_id: str, radius_mm: float, height_mm: float,
    split: str = "train", source_kind: str = "synthetic_cad",
) -> Dict[str, Any]:
    """Return analytic labels for a right circular cylinder."""
    _identity(cad_id, family_id, split)
    if source_kind != "synthetic_cad":
        raise EvidenceError("only synthetic_cad ground truth is accepted")
    radius = _positive(radius_mm, "radius_mm")
    height = _positive(height_mm, "height_mm")
    volume = math.pi * radius ** 2 * height
    surface = 2.0 * math.pi * radius * (radius + height)
    return _seal({
        "schema_version": SCHEMA_VERSION,
        "sample_id": f"{cad_id}:{hashlib.sha256(f'{radius:.12g}|{height:.12g}'.encode()).hexdigest()[:12]}",
        "cad_id": cad_id, "cad_family_id": family_id, "split": split,
        "source_kind": source_kind, "units": "mm",
        "ground_truth_method": "analytic_right_circular_cylinder_geometry",
        "primitive": "right_circular_cylinder",
        "dimensions_mm": {"radius": radius, "diameter": 2.0 * radius, "height": height},
        "volume_mm3": volume, "surface_area_mm2": surface,
        "unknown_policy": "camera_view_does_not_make_hidden_geometry_observable",
    })


def generate_stepped_prism_ground_truth(
    *, cad_id: str, family_id: str,
    base_x_mm: float, base_y_mm: float, base_height_mm: float,
    upper_x_mm: float, upper_y_mm: float, upper_height_mm: float,
    upper_offset_x_mm: float = 0.0, upper_offset_y_mm: float = 0.0,
    split: str = "train", source_kind: str = "synthetic_cad",
) -> Dict[str, Any]:
    """Return analytic labels for a two-level, axis-aligned stepped prism.

    The upper block sits on the base block. Offsets are measured from the
    base's lower-left corner; overhangs and non-contact geometry are rejected.
    Surface area subtracts twice the shared contact footprint.
    """
    _identity(cad_id, family_id, split)
    if source_kind != "synthetic_cad":
        raise EvidenceError("only synthetic_cad ground truth is accepted")
    bx, by, bh = (_positive(v, n) for v, n in (
        (base_x_mm, "base_x_mm"), (base_y_mm, "base_y_mm"), (base_height_mm, "base_height_mm")))
    ux, uy, uh = (_positive(v, n) for v, n in (
        (upper_x_mm, "upper_x_mm"), (upper_y_mm, "upper_y_mm"), (upper_height_mm, "upper_height_mm")))
    if isinstance(upper_offset_x_mm, bool) or isinstance(upper_offset_y_mm, bool):
        raise EvidenceError("upper offsets must be numeric, not boolean")
    if not isinstance(upper_offset_x_mm, (int, float)) or not isinstance(upper_offset_y_mm, (int, float)):
        raise EvidenceError("upper offsets must be numeric")
    ox, oy = float(upper_offset_x_mm), float(upper_offset_y_mm)
    if not math.isfinite(ox) or not math.isfinite(oy) or ox < 0 or oy < 0:
        raise EvidenceError("upper offsets must be finite and non-negative")
    if ux > bx or uy > by or ox + ux > bx or oy + uy > by:
        raise EvidenceError("upper block must fit entirely on the base footprint")
    base_volume, upper_volume = bx * by * bh, ux * uy * uh
    base_area = 2.0 * (bx * by + bx * bh + by * bh)
    upper_area = 2.0 * (ux * uy + ux * uh + uy * uh)
    contact_area = ux * uy
    return _seal({
        "schema_version": SCHEMA_VERSION,
        "sample_id": f"{cad_id}:{hashlib.sha256(f'{bx}|{by}|{bh}|{ux}|{uy}|{uh}|{ox}|{oy}'.encode()).hexdigest()[:12]}",
        "cad_id": cad_id, "cad_family_id": family_id, "split": split,
        "source_kind": source_kind, "units": "mm",
        "ground_truth_method": "analytic_union_of_two_axis_aligned_cuboids",
        "primitive": "two_level_stepped_prism",
        "dimensions_mm": {
            "base": {"x": bx, "y": by, "height": bh},
            "upper": {"x": ux, "y": uy, "height": uh,
                      "offset_x": ox, "offset_y": oy},
        },
        "volume_mm3": base_volume + upper_volume,
        "surface_area_mm2": base_area + upper_area - 2.0 * contact_area,
        "contact_area_mm2": contact_area,
        "unknown_policy": "camera_view_does_not_make_hidden_geometry_observable",
    })
