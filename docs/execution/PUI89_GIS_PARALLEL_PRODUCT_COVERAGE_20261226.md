# PUI89 GIS Parallel Product Coverage — Implementation Record
**Date:** 2026-12-26  
**Branch:** `research/site-accessibility-gis-mvp-20261222`  
**Delivery constraint:** Founder cannot sign in to GitHub. This branch is maintained through the connected integration only; it must not be treated as the user's accessible delivery location. No sign-in, merge, PR, or local command is required from the Founder.

## Implemented in this pass
- Corrected `research_tools/site_accessibility_report.py`: the product selector is now validated, emitted as `application_profile` in the JSON result, and exposed through the CLI as `--product`.
- Corrected `research_tools/test_site_accessibility_report.py`: CLI test now selects the Sentinel profile and asserts that the selected profile is returned in the report.
- This fixes a real integration defect: the prior function accepted a `product` argument but did not return/use the profile, while tests expected `application_profile`. The previous report therefore overstated what was actually wired.

## Parallel coverage matrix

| Product | GIS screening currently available | Required product-specific evidence still missing |
|---|---|---|
| Coconut Harvest AI | Nearest mapped road proximity + DEM slope summary + orchard/machine evidence checklist | Orchard boundary and row geometry; headland/turning geometry; machine width/length/clearance; ground bearing; local drainage, ditch and wet-season observations; field trial |
| PUI89 Sentinel | Nearest mapped road proximity + DEM slope summary + robot terrain evidence checklist | Robot footprint and stability envelope; local roughness/step/obstacle map; surface material; water depth; payload/battery limits; communications; instrumented field trial |
| PUI89 AI Global SUV | Nearest mapped road proximity + DEM slope summary + vehicle-route evidence checklist | Connected road graph; road class/width/surface; bridge and axle-load restrictions; legal access; clearance; flood depth/flow; vehicle-specific grade/wading limits; route validation |

## Shared pipeline and fail-closed gates
1. Road geometry is WGS84 GeoJSON and the present result is straight-line proximity only, not routing.
2. DEM slope calculation requires independently confirmed projected CRS with metre units.
3. The current combined report does not perform raster-vector overlay. DEM/site/corridor coverage remains NOT VERIFIED.
4. No profile calculates a safe operating threshold or returns a passability decision.
5. No real DEM is approved yet. NASADEM/SRTM/ASTER are candidates only; explicit AI-training/commercial deployment rights confirmation and granule-level metadata review remain open.
6. Synthetic fixtures are for software tests only; they are not physical ground truth or field evidence.

## Verification status
- Source update committed through GitHub integration: **COMMITTED**.
- Test update committed through GitHub integration: **COMMITTED**.
- GitHub Actions: **NOT RUN** (do not consume the user's exhausted Actions quota).
- Local test execution on the exact updated branch checkout: **NOT PERFORMED**.
- Real Thailand DEM download/processing: **NOT PERFORMED**.
- Spatial overlay/network routing/field validation: **NOT PERFORMED**.
- PR/merge: **NOT CREATED**.

## Next implementation gates
- Add independent metadata/rights manifest validation for each DEM granule before ingestion.
- Add coordinate-reference metadata to the input contract rather than relying only on a caller boolean.
- Add explicit spatial footprint checks and reprojection before enabling raster-vector overlay.
- Add road-network routing separately from straight-line proximity.
- Add product-specific geometry and field-measurement inputs before any operational suitability scoring.
