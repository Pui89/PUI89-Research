# PUI89 Project Site Accessibility Intelligence — MVP v0.1

**Status: IMPLEMENTED (code committed); NOT YET TESTED on project GIS data; NOT FIELD-VALIDATED.**

## Objective
Create a zero-cost, local-first first stage for screening how close a proposed project site is to mapped road geometry. ChatGPT can help interpret supplied maps and explain results; deterministic GIS calculations must remain explicit and reproducible.

## MVP input
A GeoJSON FeatureCollection in WGS84 (EPSG:4326):
- exactly one Point feature with `properties.role = "site"`;
- one or more LineString/MultiLineString road features. Prefer `properties.kind = "road"`; if no feature has that property, all line features are treated as candidate roads.
- optional road `properties.name`.

Example:
```json
{
  "type": "FeatureCollection",
  "features": [
    {"type":"Feature","properties":{"role":"site"},"geometry":{"type":"Point","coordinates":[100.5,13.7]}},
    {"type":"Feature","properties":{"kind":"road","name":"Road A"},"geometry":{"type":"LineString","coordinates":[[100.5001,13.7],[100.51,13.7]]}}
  ]
}
```

## Implemented calculation
- Local equirectangular projection centred on the site latitude.
- Minimum point-to-segment distance to supplied road linework.
- Transparent proximity bands: VERY_NEAR (≤50 m), NEAR (≤250 m), MODERATE (≤1,000 m), FAR (>1,000 m).
- JSON output records the nearest feature/segment, distance, method and limitations.

## Run locally
```bash
python research_tools/site_accessibility_gis.py input.geojson --output screening.json
```
Python standard library only. No API key, paid service, GPU, network call or GitHub Actions required.

## Evidence and limitations
This MVP measures **straight-line proximity to mapped road geometry**, not route distance. It does not establish whether a road is connected, public, legally accessible, passable, safe, maintained, flood-free or suitable for a specific vehicle/robot. It does not analyse slope, elevation, land cover, bridges, gates or seasonal conditions. GeoJSON coordinates and source provenance must be checked. The local projection is intended for small areas, not regional-scale measurement.

## Next implementation stages
1. Add provenance manifest: source/provider, dataset version/date, licence, retrieval date, CRS and SHA-256.
2. Add DEM-derived slope/elevation only after an authorized raster is supplied and its CRS/resolution/nodata are validated.
3. Add network routing only with a documented, permitted road-network source; distinguish routable paths from simple proximity.
4. Add flood/land-cover constraints and uncertainty/coverage reporting.
5. Validate against manually surveyed control distances and field observations before making operational claims.

## PUI89 product relevance
- Coconut Harvest AI: orchard approach-road proximity; later assess machine access, slope and turning constraints.
- PUI89 Sentinel: robot deployment-site access; later assess terrain traversability from independent sensor/DEM evidence.
- PUI89 AI Global SUV: route and vehicle-access screening; later add vehicle-specific clearance and water-crossing constraints.

## Safety and decision boundary
The output is a planning aid only. Do not use it as the sole basis for land purchase, construction, emergency response, dispatch, vehicle routing or robot deployment. Unknown or unavailable evidence must remain UNKNOWN, not inferred as safe.
