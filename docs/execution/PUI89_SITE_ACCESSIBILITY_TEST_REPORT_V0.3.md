# PUI89 Site Accessibility GIS — Local Test Report v0.3

**Result: 19 PASS / 0 FAIL**

- Execution: local isolated Python working copy reconstructed from the current branch source files.
- Test scope: road-proximity unit checks, DEM parsing/slope/NoData/CRS-gate checks, combined-report checks, product-profile checks and CLI JSON output.
- Fixtures: synthetic GeoJSON road/site and synthetic ESRI ASCII Grid DEM.
- External services: none.
- GitHub Actions: not run.
- Real GIS data: not tested.
- Field validation: not performed.

## Test command

```bash
python -m unittest discover -s research_tools -p 'test_*.py' -v
```

## Important evidence boundary

The 17 passing checks establish expected behavior on the synthetic fixtures only. They do not establish that any real DEM is correctly projected, covers the site or approach corridor, or has commercial/AI-training rights. The combined report intentionally labels spatial overlay, routing, legal/physical access and passability as not verified or not assessed.
