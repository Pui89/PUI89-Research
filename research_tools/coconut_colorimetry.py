#!/usr/bin/env python3
"""Deterministic, CPU-only coconut appearance colorimetry baseline.

Measures image pixels; it does not train a model, infer biological maturity,
create pseudo-labels, or establish harvest readiness. A stage is emitted only
when calibration and all four non-overlapping CIELAB bands are independently
approved. Otherwise the output is UNKNOWN.

The ROI is a fixed normalized camera-geometry crop, not a hand-drawn annotation.
Use a repeatable capture fixture; do not tune ROI or bands on held-out samples.
Image rights and experiment approval are separate gates.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path
from typing import Sequence

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    Image = None

STAGES = ("YOUNG_GREEN", "MATURE_GREEN", "YELLOW", "BROWN")
D65 = (0.95047, 1.00000, 1.08883)


def _solve_linear(matrix: list[list[float]], vector: list[float]) -> list[float]:
    """Solve a square linear system with Gaussian elimination and pivoting."""
    n = len(vector)
    a = [list(map(float, row)) + [float(vector[i])] for i, row in enumerate(matrix)]
    if any(len(row) != n + 1 for row in a):
        raise ValueError("calibration_system_must_be_square")
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(a[row][col]))
        if abs(a[pivot][col]) < 1e-10:
            raise ValueError("calibration_patches_are_singular_or_insufficient")
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [value / scale for value in a[col]]
        for row in range(n):
            if row == col:
                continue
            factor = a[row][col]
            a[row] = [a[row][k] - factor * a[col][k] for k in range(n + 1)]
    return [a[i][-1] for i in range(n)]


def fit_rgb_affine(pairs: Sequence[dict]) -> list[list[float]]:
    """Fit observed RGB -> reference RGB affine matrix from >=4 patch pairs.

    Each pair contains observed_rgb and reference_rgb triplets. Input channels
    are normalized before fitting to improve numerical conditioning.
    """
    if len(pairs) < 4:
        raise ValueError("at_least_four_color_patch_pairs_required")
    xs: list[list[float]] = []
    ys: list[list[float]] = [[], [], []]
    for pair in pairs:
        x, y = pair.get("observed_rgb"), pair.get("reference_rgb")
        if (not isinstance(x, list) or not isinstance(y, list)
                or len(x) != 3 or len(y) != 3):
            raise ValueError("each_patch_pair_needs_observed_and_reference_rgb_triplets")
        if any(not isinstance(v, (int, float)) or not math.isfinite(v) or v < 0 or v > 255 for v in x + y):
            raise ValueError("patch_rgb_values_must_be_finite_0_to_255")
        xs.append([float(x[0]) / 255.0, float(x[1]) / 255.0, float(x[2]) / 255.0, 1.0])
        for channel in range(3):
            ys[channel].append(float(y[channel]))
    xtx = [[sum(row[i] * row[j] for row in xs) for j in range(4)] for i in range(4)]
    coefficients = [
        _solve_linear(
            xtx,
            [sum(xs[k][i] * ys[channel][k] for k in range(len(xs))) for i in range(4)],
        )
        for channel in range(3)
    ]
    return [[coefficients[channel][i] for i in range(4)] for channel in range(3)]


def apply_rgb_affine(rgb: Sequence[float], matrix: Sequence[Sequence[float]]) -> tuple[float, float, float]:
    if len(matrix) != 3 or any(len(row) != 4 for row in matrix):
        raise ValueError("rgb_affine_matrix_must_be_3_by_4")
    x = (float(rgb[0]) / 255.0, float(rgb[1]) / 255.0, float(rgb[2]) / 255.0, 1.0)
    return tuple(
        max(0.0, min(255.0, sum(row[i] * x[i] for i in range(4))))
        for row in matrix
    )  # type: ignore[return-value]


def _linearize_srgb(value: float) -> float:
    c = max(0.0, min(1.0, value / 255.0))
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def rgb_to_lab(rgb: Sequence[float]) -> tuple[float, float, float]:
    """Convert sRGB (D65) to CIE L*a*b*."""
    r, g, b = (_linearize_srgb(float(v)) for v in rgb)
    x = (0.4124564 * r + 0.3575761 * g + 0.1804375 * b) / D65[0]
    y = (0.2126729 * r + 0.7151522 * g + 0.0721750 * b) / D65[1]
    z = (0.0193339 * r + 0.1191920 * g + 0.9503041 * b) / D65[2]
    delta = 6 / 29

    def f(t: float) -> float:
        return t ** (1 / 3) if t > delta ** 3 else t / (3 * delta ** 2) + 4 / 29

    fx, fy, fz = f(x), f(y), f(z)
    return (116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz))


def percentile(values: Sequence[float], q: float) -> float:
    if not values:
        raise ValueError("empty_measurement")
    ordered = sorted(values)
    position = (len(ordered) - 1) * q
    lower, upper = int(math.floor(position)), int(math.ceil(position))
    if lower == upper:
        return ordered[lower]
    return ordered[lower] * (upper - position) + ordered[upper] * (position - lower)


def _pixels_rgb(image) -> list[tuple[int, int, int]]:
    raw = image.tobytes()
    return list(zip(raw[0::3], raw[1::3], raw[2::3]))


def mean_rgb_for_roi(image, roi: Sequence[float]) -> tuple[float, float, float]:
    """Measure mean RGB from a fixed normalized colour-card patch ROI."""
    if len(roi) != 4 or not (0 <= roi[0] < roi[2] <= 1 and 0 <= roi[1] < roi[3] <= 1):
        raise ValueError("patch_roi_must_be_normalized_x0_y0_x1_y1")
    width, height = image.size
    x0, y0, x1, y1 = roi
    crop = image.crop((
        int(width * x0), int(height * y0),
        max(int(width * x0) + 1, int(width * x1)),
        max(int(height * y0) + 1, int(height * y1)),
    ))
    pixels = _pixels_rgb(crop)
    if not pixels:
        raise ValueError("calibration_patch_contains_no_pixels")
    return tuple(sum(pixel[c] for pixel in pixels) / len(pixels) for c in range(3))


def fit_calibration_from_image(image_path: Path, patch_layout: dict) -> dict:
    """Fit camera correction from fixed-geometry chart patches.

    Patch ROIs must come from a fixed capture fixture/layout, not hand-drawn
    per-fruit annotations. Validate on independent patches/captures.
    """
    if Image is None:
        raise RuntimeError("Pillow_required_install_from_requirements_real_media_txt")
    patches = patch_layout.get("patches") if isinstance(patch_layout, dict) else None
    if not isinstance(patches, list) or len(patches) < 4:
        raise ValueError("patch_layout_needs_at_least_four_reference_patches")
    with Image.open(image_path) as opened:
        image = opened.convert("RGB")
        pairs = []
        for patch in patches:
            if not isinstance(patch, dict):
                raise ValueError("each_patch_definition_must_be_an_object")
            observed = mean_rgb_for_roi(image, patch.get("roi_normalized_xyxy", ()))
            reference = patch.get("reference_rgb")
            if not isinstance(reference, list) or len(reference) != 3:
                raise ValueError("each_patch_needs_traceable_reference_rgb")
            pairs.append({"observed_rgb": list(observed), "reference_rgb": reference})
    matrix = fit_rgb_affine(pairs)
    return {
        "schema_version": 1,
        "calibration_id": patch_layout.get("calibration_id", "UNNAMED-CALIBRATION"),
        "reference_chart_source": patch_layout.get("reference_chart_source"),
        "source_chart_image_sha256": hashlib.sha256(image_path.read_bytes()).hexdigest(),
        "patch_count": len(pairs),
        "rgb_affine_3x4": matrix,
        "lab_bands": patch_layout.get("lab_bands", {}),
        "approval_status": "PENDING_VALIDATION",
        "lab_bands_status": "PENDING_REFERENCE",
        "fit_notice": "Calibration fit only. Validate against independent reference patches/captures before approval; do not use fit patches as independent validation.",
    }


def stage_from_lab(lab: Sequence[float], bands: dict | None, calibrated: bool) -> tuple[str, str]:
    if not calibrated:
        return "UNKNOWN", "CALIBRATION_NOT_APPROVED"
    if not isinstance(bands, dict) or any(stage not in bands for stage in STAGES):
        return "UNKNOWN", "INCOMPLETE_PREAPPROVED_LAB_BANDS"
    matches = []
    for stage in STAGES:
        band = bands.get(stage)
        if not isinstance(band, dict):
            return "UNKNOWN", "INVALID_LAB_BAND_DEFINITION"
        low, high = band.get("min"), band.get("max")
        if (not isinstance(low, list) or not isinstance(high, list)
                or len(low) != 3 or len(high) != 3):
            return "UNKNOWN", "INVALID_LAB_BAND_DEFINITION"
        try:
            valid = all(
                math.isfinite(float(low[i])) and math.isfinite(float(high[i]))
                and float(low[i]) <= float(high[i]) for i in range(3)
            )
        except (TypeError, ValueError):
            valid = False
        if not valid:
            return "UNKNOWN", "INVALID_LAB_BAND_DEFINITION"
        if all(float(low[i]) <= float(lab[i]) <= float(high[i]) for i in range(3)):
            matches.append(stage)
    if len(matches) == 1:
        return matches[0], "WITHIN_ONE_PREDEFINED_LAB_BAND"
    if not matches:
        return "UNKNOWN", "OUTSIDE_ALL_PREDEFINED_LAB_BANDS"
    return "UNKNOWN", "OVERLAPPING_LAB_BANDS"


def load_calibration(path: Path | None) -> dict:
    if path is None:
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("calibration_root_must_be_object")
    matrix = data.get("rgb_affine_3x4")
    if matrix is not None and (
        not isinstance(matrix, list) or len(matrix) != 3
        or any(not isinstance(row, list) or len(row) != 4 for row in matrix)
    ):
        raise ValueError("rgb_affine_3x4_invalid")
    return data


def analyze_image(
    image_path: Path,
    calibration: dict | None = None,
    roi: Sequence[float] = (0.20, 0.20, 0.80, 0.80),
) -> dict:
    if Image is None:
        raise RuntimeError("Pillow_required_install_from_requirements_real_media_txt")
    if len(roi) != 4 or not (0 <= roi[0] < roi[2] <= 1 and 0 <= roi[1] < roi[3] <= 1):
        raise ValueError("roi_must_be_normalized_x0_y0_x1_y1")
    calibration = calibration or {}
    matrix = calibration.get("rgb_affine_3x4")
    calibrated = isinstance(matrix, list) and calibration.get("approval_status") == "APPROVED"
    with Image.open(image_path) as opened:
        image = opened.convert("RGB")
        width, height = image.size
        x0, y0, x1, y1 = roi
        crop = image.crop((
            int(width * x0), int(height * y0),
            max(int(width * x0) + 1, int(width * x1)),
            max(int(height * y0) + 1, int(height * y1)),
        ))
        pixels = _pixels_rgb(crop)
    if not pixels:
        raise ValueError("roi_contains_no_pixels")
    corrected = [
        apply_rgb_affine(pixel, matrix) if calibrated else tuple(map(float, pixel))
        for pixel in pixels
    ]
    labs = [rgb_to_lab(pixel) for pixel in corrected]
    channels = list(zip(*labs))
    lab_summary = {
        name: {
            "p10": round(percentile(channel, 0.10), 4),
            "median": round(percentile(channel, 0.50), 4),
            "p90": round(percentile(channel, 0.90), 4),
        }
        for name, channel in zip(("L_star", "a_star", "b_star"), channels)
    }
    median_lab = [lab_summary[name]["median"] for name in ("L_star", "a_star", "b_star")]
    if calibration.get("lab_bands_status") != "APPROVED":
        stage, reason = "UNKNOWN", "LAB_BANDS_NOT_APPROVED"
    else:
        stage, reason = stage_from_lab(median_lab, calibration.get("lab_bands"), calibrated)
    return {
        "schema_version": 1,
        "method": "deterministic_rgb_to_cielab_measurement",
        "asset_sha256": hashlib.sha256(image_path.read_bytes()).hexdigest(),
        "image_dimensions_px": {"width": width, "height": height},
        "roi_normalized_xyxy": list(roi),
        "pixel_count": len(pixels),
        "calibration_applied": calibrated,
        "calibration_id": calibration.get("calibration_id") if calibrated else None,
        "lab_summary": lab_summary,
        "appearance_stage": stage,
        "stage_reason": reason,
        "biological_maturity_inferred": False,
        "harvest_readiness_inferred": False,
        "pseudo_label_generated": False,
        "training_started": False,
        "notice": "Measurement output only. UNKNOWN is mandatory without approved calibration and all four non-overlapping pre-frozen appearance bands; appearance bins are not biological maturity ground truth.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--image", type=Path, help="Image to measure")
    mode.add_argument("--fit-calibration-image", type=Path, help="Image of a colour card under the calibration setup")
    parser.add_argument("--calibration", type=Path, help="Approved calibration JSON")
    parser.add_argument("--patch-layout", type=Path, help="Fixed normalized patch ROIs and traceable reference RGB values")
    parser.add_argument("--roi", nargs=4, type=float, default=(0.20, 0.20, 0.80, 0.80), metavar=("X0", "Y0", "X1", "Y1"))
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    try:
        if args.fit_calibration_image:
            if not args.patch_layout or not args.out:
                raise ValueError("calibration_fit_requires_patch_layout_and_out")
            layout = json.loads(args.patch_layout.read_text(encoding="utf-8"))
            report = fit_calibration_from_image(args.fit_calibration_image, layout)
        else:
            report = analyze_image(args.image, load_calibration(args.calibration), args.roi)
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as exc:
        print(json.dumps({"status": "BLOCKED", "error": str(exc), "training_started": False}, indent=2), file=sys.stderr)
        return 2
    rendered = json.dumps(report, indent=2, ensure_ascii=False)
    if args.out:
        args.out.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
