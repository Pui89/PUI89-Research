#!/usr/bin/env python3
"""Dependency-free first-pass GIS site-to-road proximity screening.

Input: a GeoJSON FeatureCollection containing one Point feature with
properties.role == "site" and one or more LineString/MultiLineString road
features (properties.kind == "road", or any line feature when no kind exists).
Distances are local equirectangular point-to-segment estimates in metres.
This is NOT road-network routing, legal access verification, slope analysis,
or proof that a road is physically passable.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
from typing import Iterable

EARTH_RADIUS_M = 6_371_008.8


def project_local(lon: float, lat: float, lat0: float) -> tuple[float, float]:
    """Project lon/lat to a local equirectangular metre plane."""
    x = math.radians(lon) * EARTH_RADIUS_M * math.cos(math.radians(lat0))
    y = math.radians(lat) * EARTH_RADIUS_M
    return x, y


def point_segment_distance(p, a, b) -> float:
    px, py = p
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    denom = dx * dx + dy * dy
    if denom == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / denom))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def line_parts(geometry: dict) -> Iterable[list]:
    kind = geometry.get("type")
    coords = geometry.get("coordinates", [])
    if kind == "LineString":
        yield coords
    elif kind == "MultiLineString":
        yield from coords


def access_band(distance_m: float) -> str:
    if distance_m <= 50:
        return "VERY_NEAR"
    if distance_m <= 250:
        return "NEAR"
    if distance_m <= 1000:
        return "MODERATE"
    return "FAR"


def analyse(data: dict) -> dict:
    if data.get("type") != "FeatureCollection":
        raise ValueError("Input must be a GeoJSON FeatureCollection")
    features = data.get("features", [])
    sites = [f for f in features if f.get("properties", {}).get("role") == "site"]
    if len(sites) != 1:
        raise ValueError("Provide exactly one Point feature with properties.role='site'")
    site = sites[0]
    if site.get("geometry", {}).get("type") != "Point":
        raise ValueError("The site feature geometry must be Point")
    lon, lat = site["geometry"]["coordinates"][:2]
    if not (-180 <= lon <= 180 and -90 <= lat <= 90):
        raise ValueError("Site coordinates must be longitude, latitude in WGS84")
    roads = []
    for idx, feature in enumerate(features):
        geom = feature.get("geometry") or {}
        props = feature.get("properties") or {}
        if geom.get("type") not in ("LineString", "MultiLineString"):
            continue
        if any(p.get("properties", {}).get("kind") == "road" for p in features) and props.get("kind") != "road":
            continue
        roads.append((idx, feature))
    if not roads:
        raise ValueError("No road LineString/MultiLineString features found")
    lat0 = lat
    p = project_local(lon, lat, lat0)
    best = None
    for idx, feature in roads:
        for part in line_parts(feature["geometry"]):
            if len(part) < 2:
                continue
            projected = [project_local(c[0], c[1], lat0) for c in part]
            for seg_i, (a, b) in enumerate(zip(projected, projected[1:])):
                d = point_segment_distance(p, a, b)
                if best is None or d < best["distance_m"]:
                    best = {"feature_index": idx, "segment_index": seg_i,
                            "distance_m": d,
                            "road_name": (feature.get("properties") or {}).get("name")}
    if best is None:
        raise ValueError("Road geometries contain no valid segments")
    best["distance_m"] = round(best["distance_m"], 2)
    return {
        "status": "SCREENING_ONLY",
        "method": "local_equirectangular_point_to_road_segment_distance",
        "crs_assumption": "WGS84 longitude/latitude (EPSG:4326)",
        "site": {"longitude": lon, "latitude": lat},
        "nearest_road": best,
        "proximity_band": access_band(best["distance_m"]),
        "interpretation": "Straight-line proximity only; not drivable distance or confirmed physical/legal access.",
        "not_assessed": ["network connectivity", "travel time", "road condition",
                         "road permissions", "terrain slope", "flooding", "seasonality",
                         "vehicle clearance", "field passability"]
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("geojson", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = analyse(json.loads(args.geojson.read_text(encoding="utf-8")))
    rendered = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)


if __name__ == "__main__":
    main()
