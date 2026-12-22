# DEM Terrain Slope Module v0.2

**Implemented on branch only; not merged.** Dependency-free ESRI ASCII Grid parser and Horn 3x3 slope in degrees, with a command-line interface and fail-closed CRS confirmation.

## Run

```bash
python -m unittest discover -s research_tools -p 'test_dem_slope.py' -v
```

## CLI

First verify independently that the DEM is in a projected coordinate reference system whose horizontal units are metres. The ASCII Grid header does not prove its CRS.

```bash
python -m research_tools.dem_slope path/to/dem.asc --confirm-projected-metre-crs --output slope_report.json
```

The confirmation flag is mandatory. Do not use it for geographic longitude/latitude grids or grids with unknown units. Output includes slope degrees, descriptive slope classes, valid-cell summary and explicit limitations.

## Python API

```python
from research_tools.dem_slope import analyze_dem
result = analyze_dem("dem.asc", projected_metric_crs_confirmed=True)
```

Set the CRS flag only after verifying the source metadata independently.

## Evidence boundary

Synthetic unit-test fixtures only; execution status must be recorded separately from implementation. No real DEM has been acquired, rights-screened or analyzed. Slope classes (LOW <5°, MODERATE 5–<15°, STEEP 15–<30°, VERY_STEEP >=30°) are descriptive screening bands, not vehicle/robot passability labels. No routing, flooding, soil, vegetation, obstacle or field validation is included.
