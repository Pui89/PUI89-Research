# PUI89 Real DEM Source and Rights Screen — 2026-12-22

## Decision

**Copernicus DEM GLO-30 Public: CONDITIONAL / HOLD — do not yet approve for AI-training ingestion.**

The official Copernicus Data Space page identifies GLO-30 as a worldwide 30 m Digital Surface Model (DSM), freely accessible to registered members of the general public. Its licence grants worldwide, perpetual, no-fee rights to reproduce, distribute, communicate to the public, adapt, modify, and combine the data. The licence also imposes attribution, disclaimer, and non-endorsement requirements.

**Unresolved gate:** the reviewed licence does not expressly name machine-learning or AI training. Broad adaptation and combination rights are promising, but PUI89's file-level policy requires explicit commercial-use AND AI-training rights. Therefore the source is not yet RIGHTS-APPROVED for training. Obtain authoritative written clarification or an applicable explicit policy interpretation before downloading it into the training pipeline.

## Source facts verified

- Source: Copernicus Data Space Ecosystem, Copernicus DEM collection page.
- Product: COP-DEM GLO-30 Public.
- Data type: DSM, not bare-earth DTM; buildings, infrastructure, and vegetation can affect elevations.
- Nominal horizontal sampling: 30 m.
- Coverage: global landmasses, subject to public-tile availability.
- Access: general public can download GLO-30 after registration; download access is free.
- Licence: Licence for Copernicus WorldDEM-30, worldwide and without time limit; reproduction, distribution, public communication, adaptation, modification, and combination rights; free of charge.
- Attribution for distributed/communicated original data: © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved.
- Attribution for adapted/modified data: produced using Copernicus WorldDEM-30 followed by the same source notice.
- Redistribution also requires a liability disclaimer and must not imply official endorsement.
- Data vintage: TanDEM-X acquisition 2011–2015; source page says the datasets were made available in 2019 and maintained until 2026. Confirm current product maintenance/status before acquisition.

## PUI89 gate assessment

| Gate | Result | Evidence / limitation |
|---|---|---|
| Zero-cost access | PASS | Official page says general public can freely access GLO-30; licence says free of charge. |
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
- Copernicus WorldDEM-30 licence: https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/Data/DEM/resources/license/License-COPDEM-30.pdf
- AWS Open Data Registry (distribution metadata and public S3/STAC endpoints): https://github.com/awslabs/open-data-registry/blob/main/datasets/copernicus-dem.yaml
- USGS 3DEP products and services: https://www.usgs.gov/3d-elevation-program/about-3dep-products-services

## Evidence status

**DOCUMENTED:** official source facts and initial licence screen.
**NOT IMPLEMENTED:** no real-data download, no dataset registration, no raster processing, no coordinate transformation, no spatial overlay.
**NOT TESTED:** no real tile or site has been processed.
**NOT VALIDATED:** no physical terrain/accessibility validation.
