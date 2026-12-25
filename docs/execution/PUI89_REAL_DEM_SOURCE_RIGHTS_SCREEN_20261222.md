# PUI89 Real DEM Source and Rights Screen — updated 2026-12-26

## Decision

**Copernicus DEM GLO-30 Public: CONDITIONAL / HOLD — do not yet approve for AI-training ingestion.**

The official Copernicus sources identify GLO-30 as a nominal 30 m Digital Surface Model (DSM). Its licence grants worldwide, perpetual, no-fee rights to reproduce, distribute, communicate to the public, adapt, modify, and combine the data, subject to attribution, disclaimer, and non-endorsement requirements. **Access eligibility is separate from licence permission:** current Copernicus documentation says GLO-30 access requires registration for Copernicus Contributing Missions (CCM) data; the 30 m view service became restricted to authorised user categories from 28 July 2026. Do not assume an ordinary public account can retrieve it.

**Unresolved gate:** the reviewed licence does not expressly name machine-learning or AI training. Broad adaptation and combination rights are promising, but PUI89's file-level policy requires explicit commercial-use AND AI-training rights. Therefore the source is not yet RIGHTS-APPROVED for training. Obtain authoritative written clarification or an applicable explicit policy interpretation before downloading it into the training pipeline.

## Source facts verified

- Source: Copernicus Data Space Ecosystem, Copernicus DEM collection page.
- Product: COP-DEM GLO-30 Public.
- Data type: DSM, not bare-earth DTM; buildings, infrastructure, and vegetation can affect elevations.
- Nominal horizontal sampling: 30 m.
- Coverage: global landmasses, subject to public-tile availability.
- Access: GLO-30 is free of charge, but current access requires CCM registration/authorised user-category eligibility. Copernicus announced that the 30 m view service became restricted from 28 July 2026. Access for this project is NOT VERIFIED.
- Licence: Licence for Copernicus WorldDEM-30, worldwide and without time limit; reproduction, distribution, public communication, adaptation, modification, and combination rights; free of charge.
- Attribution for distributed/communicated original data: © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
- Attribution for adapted/modified data: produced using Copernicus WorldDEM-30 followed by the same source notice.
- Redistribution also requires a liability disclaimer and must not imply official endorsement.
- Data vintage: TanDEM-X acquisition 2011–2015; source page says the datasets were made available in 2019 and maintained until 2026. Confirm current product maintenance/status before acquisition.

## PUI89 gate assessment

| Gate | Result | Evidence / limitation |
|---|---|---|
| Zero-cost price | PASS | Licence and official documentation describe access as free of charge. |
| User access eligibility | HOLD | Current documentation requires CCM registration/authorised user category for GLO-30; PUI89 account eligibility has not been checked. |
| Commercial-use permission | CONDITIONAL | Broad rights are granted, but the licence does not use the explicit phrase “commercial use”; obtain a documented interpretation/clarification. |
| AI-training permission | HOLD | AI/ML training is not expressly named in the reviewed licence. |
| Worldwide rights | PASS | Licence rights are worldwide and without time limit. |
| Adaptation / combination | PASS | Expressly granted by Article 4. |
| Attribution / redistribution obligations | ADD | Must preserve source notices, liability disclaimer, and non-endorsement conditions. |
| Thailand tile availability | NOT YET VERIFIED | Global product description does not prove that each requested tile is publicly released. |
| File provenance / SHA-256 | NOT YET VERIFIED | No tile downloaded or hashed. |
| CRS / vertical datum / tile metadata | NOT YET VERIFIED | Must inspect the exact tile metadata before reprojection or slope calculation. |
| Spatial coverage / alignment to a real site | NOT YET VERIFIED | No site AOI has been specified and no tile acquired. |
| Terrain suitability | CONDITIONAL | 30 m DSM is useful for regional screening, not fine-scale orchard/robot/vehicle passability or obstacle detection. |

## Next execution sequence

1. Obtain written clarification or authoritative policy confirmation that the GLO-30 licence permits commercial AI/ML training and model development.
2. Confirm the current public tile list and availability for the selected area of interest.
3. Only after the rights gate passes, download the minimum required tile(s) from the official Copernicus access route.
4. Preserve original files and licence/metadata snapshots in quarantine; compute SHA-256; record source URL, retrieval date, tile ID, CRS, horizontal/vertical units and datum.
5. Inspect raster metadata and footprint; transform site and road geometries using declared CRS definitions; reject guessed CRS or unverified datum transformations.
6. Compare DSM limitations against product-specific requirements. Do not infer physical passability from 30 m slope alone.

## Alternative source screened

USGS 3DEP is explicitly described by USGS as free of charge and without use restrictions, and its products are public domain. It is a strong rights candidate for AI training, but its geographic coverage is the United States and its territories; it is not a substitute for Thailand/global site coverage.

## Sources

- Copernicus DEM official collection page: https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM
- Copernicus WorldDEM-30 licence (official current licence reference): https://dataspace.copernicus.eu/sites/default/files/media/files/2025-06/copernicus_contributing_mission_data_access_v2_cop_dem_licenses.pdf\n- Copernicus DEM technical/access documentation (CCM registration for 30 m): https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM.html\n- Copernicus announcement, 30 m view service access restriction effective 28 July 2026: https://dataspace.copernicus.eu/news/2026-7-17-copernicus-dem-30m-view-service-license-acceptance
- AWS Open Data Registry (distribution metadata and public S3/STAC endpoints): https://github.com/awslabs/open-data-registry/blob/main/datasets/copernicus-dem.yaml
- USGS 3DEP products and services: https://www.usgs.gov/3d-elevation-program/about-3dep-products-services

## Evidence status

**DOCUMENTED:** official source facts, licence screen, and current access restriction review (2026-12-26).
**NOT IMPLEMENTED:** no real-data download, no dataset registration, no raster processing, no coordinate transformation, no spatial overlay.
**NOT TESTED:** no real tile or site has been processed.
**NOT VALIDATED:** no physical terrain/accessibility validation.
