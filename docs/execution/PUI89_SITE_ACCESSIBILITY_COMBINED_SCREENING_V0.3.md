# PUI89 Site Accessibility Intelligence — Combined Screening v0.3

**Implementation status: committed to research branch; not merged.** This zero-dependency standard-library runner combines two independent screening outputs:

1. WGS84 GeoJSON site-to-road straight-line proximity.
2. ESRI ASCII Grid DEM terrain slope using Horn 3×3.

It produces one JSON report with an optional application profile for **Coconut Harvest AI**, **PUI89 Sentinel**, or **PUI89 AI Global SUV**. Product profiles list evidence still required; they do not invent operating thresholds. The runner deliberately does **not** perform a spatial overlay or assert that the DEM covers the site/road corridor.

## Run

```bash
python -m unittest discover -s research_tools -p 'test_site_accessibility_report.py' -v
python -m research_tools.site_accessibility_report roads.geojson terrain.asc --confirm-projected-metre-crs --product coconut_harvest_ai --output site_report.json
```

Only pass the CRS flag after checking the DEM metadata independently. GeoJSON road coordinates are assumed WGS84 longitude/latitude. The DEM must use a projected CRS with metre units.

## Report contents

- Nearest mapped road segment and proximity band.
- DEM slope min/mean/max and slope-class cell counts.
- Known-cell fraction.
- Explicit integration limits and next evidence requirements.

## Test evidence

A local isolated working copy reconstructed from the branch source files was exercised with 19 synthetic unit/CLI checks: **19 passed, 0 failed**. This is local verification, not a GitHub Actions run or independent review. The test report is [PUI89_SITE_ACCESSIBILITY_TEST_REPORT_V0.3.md](PUI89_SITE_ACCESSIBILITY_TEST_REPORT_V0.3.md).

## Evidence and safety boundary

This is **SCREENING_ONLY**. Straight-line road proximity is not network travel distance, legal access or road passability. DEM slope is not a vehicle/robot capability model. No coordinate transformation, spatial overlay, DEM footprint check, routing, flood/soil/vegetation assessment or field validation is performed. The tool does not produce a single accessibility score or deployment recommendation. Do not use it as an operational safety decision.

No real dataset is bundled. The included fixtures are synthetic; dataset rights, provenance, privacy, resolution, CRS and coverage must be screened before real-world analysis.
