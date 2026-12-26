# PUI89 Thailand DEM Alternative Source Rights Screen
**Assessment date:** 2026-12-26  
**Status:** DESK SCREEN ONLY — no DEM files downloaded, processed, or trained.

## Decision summary
The strongest zero-cost candidates for a Thailand-wide terrain-screening pilot are NASA LP DAAC's **NASADEM_HGT** and **SRTMGL1.003**, with **ASTER GDEM V003** as a secondary comparison dataset. NASA LP DAAC User Services states that current LP DAAC products have no restrictions on reuse, sale, or redistribution; an LP DAAC response specifically confirms NASADEM has no restrictions on reuse, sale, or redistribution. NASA data-use guidance describes CC0 as allowing distribution, remixing, adaptation, and building upon data without conditions. These terms strongly support commercial reuse and ML preparation, but the cited LP DAAC answers do not literally name "AI training". Under PUI89's strict file-level rule, final AI-training approval remains CONDITIONAL until the specific collection metadata/use constraints and a written LP DAAC confirmation explicitly cover model training and commercial deployment.

## Candidate assessments

### 1. NASADEM_HGT (preferred first pilot candidate)
- Coverage: near-global land coverage inherited from SRTM; Thailand is within the geographic extent.
- Grid: approximately 1 arc-second / 30 m.
- Rights: LP DAAC Earthdata Forum states NASADEM has no restrictions on reuse, sale, or redistribution. General LP DAAC FAQ states current products have no restrictions on reuse, sale, or redistribution.
- Access: NASA Earthdata Login is free; verify the exact product DOI/collection and granule metadata before download.
- PUI89 status: **CONDITIONAL — strong commercial/reuse basis; explicit AI-training confirmation and per-granule metadata review still required.**
- Technical caution: elevation model quality and vertical datum must be recorded; 30 m grid spacing is not 30 m absolute accuracy and is not suitable for small obstacles, road edges, orchard ruts, or robot foot placement.

### 2. SRTMGL1.003 (parallel baseline / fallback)
- Coverage: global 1 arc-second product; Thailand covered.
- Grid: approximately 30 m.
- Rights: LP DAAC states no restrictions on reuse, sale, or redistribution for current LP DAAC products; SRTM is distributed by LP DAAC.
- Access: free Earthdata Login; inspect exact product metadata and granule-level use constraints.
- PUI89 status: **CONDITIONAL — same AI-training confirmation gate.**
- Technical caution: acquired in 2000; radar-derived surface elevations can contain voids and artifacts. Do not treat it as current bare-earth terrain or as a passability map.

### 3. ASTER GDEM V003 (secondary comparison only)
- Coverage: global land coverage between 83°N and 83°S; Thailand covered.
- Grid: 1 arc-second nominal posting.
- Rights: LP DAAC states ASTER GDEM V3 has no restrictions on reuse, sale, or redistribution and no redistribution requirements; cite the dataset.
- Access: free Earthdata Login; DOI 10.5067/ASTER/ASTGTM.003.
- PUI89 status: **CONDITIONAL — same AI-training confirmation gate.**
- Technical caution: nominal posting overstates effective detail. The V3 user guide reports 72 m horizontal resolution and 12.1 m standard deviation in a Japan validation example; quality varies geographically. It also describes residual cloud/correlation artifacts and void filling. Use only as a comparison, not sole operational terrain source.

### 4. ALOS World 3D-30m (AW3D30)
- Coverage: global DSM; Thailand covered; nominal ~30 m.
- Rights: JAXA provides no-charge terms and describes commercial use as allowed in its dataset catalogue, but the terms reviewed do not expressly state AI-training permission.
- Access: user registration is required.
- PUI89 status: **HOLD** pending explicit AI-training and commercial model deployment confirmation from JAXA.

### 5. MERIT DEM
- Rights: dual license CC BY-NC 4.0 or ODbL 1.0. CC BY-NC is incompatible with PUI89's commercial-use requirement. ODbL has database obligations requiring separate review.
- PUI89 status: **REJECT for the current default pipeline** unless a specific compatible rights path is documented.

## Required approval workflow before any real-data use
1. Select the exact collection/version and record its DOI, provider, granule IDs, acquisition/processing metadata, geographic footprint, horizontal CRS, vertical datum, and all use-constraint fields.
2. Save the exact license/terms page and metadata snapshot with access date.
3. Ask the LP DAAC data provider to confirm in writing that the selected product/granules may be used to train, fine-tune, evaluate, and commercially deploy AI/ML models, including derived weights and model outputs.
4. Verify no granule-level restriction or third-party component overrides the general LP DAAC policy.
5. Record source URL, retrieval date, original filename, SHA-256, transformations, and attribution in a per-file manifest.
6. Only then change status from CONDITIONAL/HOLD to APPROVED. Until then, use synthetic DEM fixtures only.

## Engineering limitations
- These products are DSM/DEM products with differing surface characteristics; none should be silently described as a high-resolution bare-earth DTM.
- A 30 m elevation raster cannot prove physical or legal access, road width, bridge capacity, local obstacles, flood depth, soil bearing capacity, seasonal condition, or vehicle/robot passability.
- The current PUI89 slope module requires a projected CRS in metres and an explicit CRS confirmation flag. Reprojection, vertical datum conversion, georeferencing checks, spatial AOI/corridor overlay, and independent validation are still required before operational analysis.
- For Coconut Harvest AI, Sentinel, and Global SUV, use these rasters only for coarse regional terrain context. Use site survey, higher-resolution lawful elevation data, and field measurements for product design and safety-critical decisions.

## Sources
- LP DAAC FAQ: no restrictions on reuse, sale, or redistribution: https://forum.earthdata.nasa.gov/viewtopic.php?t=6891
- LP DAAC confirmation of NASADEM reuse/sale/redistribution: https://forum.earthdata.nasa.gov/viewtopic.php?t=5421
- LP DAAC NASADEM FAQ: https://forum.earthdata.nasa.gov/viewtopic.php?p=22622
- NASA data-use guidance: https://www.earthdata.nasa.gov/engage/open-data-services-software-policies/data-use-guidance
- SRTM 1 arc-second global dataset: https://data.nasa.gov/dataset/shuttle-radar-topography-mission-1-arc-second-global
- ASTER GDEM V3 user guide: https://lpdaac.usgs.gov/documents/434/ASTGTM_User_Guide_V3.pdf
- ASTER GDEM V3 DOI: https://doi.org/10.5067/ASTER/ASTGTM.003
- JAXA AW3D30 terms: https://www.eorc.jaxa.jp/ALOS/en/aw3d30/terms.htm
- MERIT DEM data policy: https://global-hydrodynamics.github.io/MERIT_DEM/

## Evidence record
- Rights desk screening: **DOCUMENTED**
- Real DEM download: **NOT PERFORMED**
- Granule-level license review: **NOT PERFORMED**
- Explicit AI-training confirmation: **NOT YET VERIFIED**
- CRS/vertical datum inspection: **NOT PERFORMED**
- GIS processing with real Thailand data: **NOT PERFORMED**
- Training, benchmarking, field validation: **NOT PERFORMED**
