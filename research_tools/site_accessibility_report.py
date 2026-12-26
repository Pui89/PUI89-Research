"""Combine road-proximity and DEM-slope summaries without false spatial overlay.

Both input analyses are reported side-by-side. This module does not claim that
the DEM covers the site or road corridor, and does not infer passability.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path

from research_tools.site_accessibility_gis import analyse as analyze_roads
from research_tools.dem_slope import analyze_dem

PRODUCT_PROFILES = {
    "general": {
        "name": "General site screening",
        "focus": "Initial mapped road proximity and DEM slope context.",
        "additional_evidence": ["Site boundary and intended operating area.", "Ground truth for access and terrain conditions."],
    },
    "coconut_harvest_ai": {
        "name": "Coconut Harvest AI",
        "focus": "Orchard and machine approach accessibility.",
        "additional_evidence": ["Orchard row spacing and headland turning area.", "Machine footprint, ground bearing capacity and local grade.", "Ditches, drainage, wet ground, obstacles and seasonal access.", "Verified machine operating envelope and field trials."],
    },
    "sentinel": {
        "name": "PUI89 Sentinel",
        "focus": "Quadruped robot deployment terrain context.",
        "additional_evidence": ["Local roughness, steps, loose surfaces and obstacle geometry.", "Water depth, temperature, vibration and communications conditions.", "Robot footprint, stability envelope, payload and battery limits.", "Instrumented field trials across representative terrain."],
    },
    "global_suv": {
        "name": "PUI89 AI Global SUV",
        "focus": "Vehicle route and site approach context.",
        "additional_evidence": ["Connected drivable road network, road width and surface condition.", "Gradient, turning radius, bridge/load limits and legal restrictions.", "Flood depth, water flow, clearance and seasonal closures.", "Vehicle-specific limits and controlled route validation."],
    },
}


def build_site_report(geojson_path, dem_path, *, projected_metric_crs_confirmed=False, product="general"):
    if product not in PRODUCT_PROFILES:
        raise ValueError(f"Unknown product profile: {product}")
    if not projected_metric_crs_confirmed:
        raise ValueError(
            "Confirm the DEM uses a projected CRS with metre units before running combined screening."
        )
    road_data = json.loads(Path(geojson_path).read_text(encoding="utf-8"))
    road = analyze_roads(road_data)
    terrain = analyze_dem(dem_path, projected_metric_crs_confirmed=True)
    classes = [value for row in terrain["slope_classes"] for value in row]
    counts = {name: classes.count(name) for name in
              ("LOW", "MODERATE", "STEEP", "VERY_STEEP", "UNKNOWN")}
    total = len(classes)
    known = total - counts["UNKNOWN"]
    report = {
        "schema_version": "1.0",
        "status": "SCREENING_ONLY",
        "application_profile": {"id": product, **PRODUCT_PROFILES[product]},
        "site": road["site"],
        "road_access": {
            "nearest_road": road["nearest_road"],
            "proximity_band": road["proximity_band"],
            "method": road["method"],
            "interpretation": road["interpretation"],
        },
        "terrain": {
            "method": terrain["method"],
            "grid": terrain["grid"],
            "valid_cells": terrain["valid_cells"],
            "slope_min_degrees": terrain["min_slope_degrees"],
            "slope_mean_degrees": terrain["mean_slope_degrees"],
            "slope_max_degrees": terrain["max_slope_degrees"],
            "slope_class_cell_counts": counts,
            "known_cell_fraction": known / total if total else 0.0,
        },
        "integration_limits": {
            "spatial_overlay": "NOT_PERFORMED",
            "dem_crs": "Caller-confirmed projected coordinate system with metre units",
            "road_crs": road["crs_assumption"],
            "dem_site_coverage": "NOT_VERIFIED",
            "road_corridor_terrain_match": "NOT_VERIFIED",
            "network_routing": "NOT_PERFORMED",
            "physical_or_legal_access": "NOT_VERIFIED",
            "passability": "NOT_ASSESSED",
            "field_validation": "NOT_PERFORMED",
        },
        "required_next_evidence": [
            "Verify DEM provenance, licence, acquisition date, resolution and CRS.",
            "Verify DEM footprint covers the site and relevant approach corridor.",
            "Transform road and DEM data into a common documented CRS before any spatial overlay.",
            "Add network connectivity, road condition, water/flood and seasonal evidence.",
            "Validate with independent field observations before vehicle or robot deployment decisions.",
        ],
    }
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roads_geojson", type=Path)
    parser.add_argument("dem_ascii_grid", type=Path)
    parser.add_argument("--confirm-projected-metre-crs", action="store_true",
                        help="Required after independently verifying the DEM CRS and metre units.")
    parser.add_argument("--product", choices=sorted(PRODUCT_PROFILES), default="general",
                        help="Product-specific evidence profile; does not decide passability.")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args(argv)
    if not args.confirm_projected_metre_crs:
        parser.error("Verify the DEM CRS and metre units, then pass --confirm-projected-metre-crs.")
    result = build_site_report(
        args.roads_geojson, args.dem_ascii_grid,
        projected_metric_crs_confirmed=True, product=args.product
    )
    rendered = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
