# DEM Terrain Slope Module v0.2

**Implemented on branch only; not merged.** Dependency-free ESRI ASCII Grid parser and Horn 3x3 slope in degrees.

## Run
`python -m unittest discover -s research_tools -p 'test_dem_slope.py' -v`

## Use
```python
from research_tools.dem_slope import analyze_dem
result = analyze_dem("dem.asc", projected_metric_crs_confirmed=True)
```

Set the CRS flag only after verifying the DEM uses a projected coordinate reference system with metre units. ASCII Grid headers do not provide reliable CRS proof.

## Evidence boundary
Synthetic unit tests only. No real DEM has been acquired, rights-screened or analyzed. Slope classes (LOW <5°, MODERATE 5–<15°, STEEP 15–<30°, VERY_STEEP >=30°) are descriptive screening bands, not vehicle/robot passability labels. No routing, flooding, soil, vegetation, obstacle or field validation is included.
