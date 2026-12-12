# Wave 76A — Additional flood-depth source lead
Date: 2026-12-13
Status: discovery only; no media downloaded.

## W76-012 — Inundation2Depth
- Official record: https://zenodo.org/records/17308287
- Article/data description: https://pmc.ncbi.nlm.nih.gov/articles/PMC12765332/
- DOI: 10.5281/zenodo.17308287
- Dataset: 12 flood-affected urban/peri-urban areas in North and South Carolina, USA; 5,925 overlapping 256×256 tiles plus scene-level raster layers; raw and normalized branches; imagery, LiDAR-derived terrain/DTM features, flood extent and depth labels.
- Data source and labels: post-event imagery and LiDAR-derived DTMs; depth estimates derived under hydrostatic assumptions and validated using HEC-RAS Rain-on-Grid.
- Data volume: Zenodo record lists 25.3 GB total (Raw Data.zip 13.1 GB; Normalized Data.zip 12.2 GB); public dataset record.
- Relevance: strong candidate for P11 flood-depth estimation research and hazard mapping. It is geospatial aerial/remote-sensing data, not scooter-mounted ground-level camera footage; it cannot alone validate the scooter's 20 cm road-water detection requirement.
- Rights status: the associated Data in Brief article is explicitly open access under CC BY 4.0. The Zenodo record's surfaced Rights metadata does not clearly display a dataset license in the available record view. Do not infer the dataset files inherit the article's CC BY license.
- Decision: HOLD — verify the dataset-level license/rights and underlying imagery/LiDAR source terms before quarantine or commercial AI training.
- Intake blockers: 25.3 GB is not a small sample; first obtain a bounded sample or individual tiles, preserve scene grouping to prevent spatial leakage, verify CRS/units/NoData and depth label derivation, and hash each acquired file. No paid storage or cloud compute.

## Related but separate lead — FloodDepth-Retrieval
- Article: https://www.sciencedirect.com/science/article/pii/S2212420926005534
- Code/data repository stated by the paper: https://github.com/angchen-dev/FloodDepth-Retrieval
- Reported contents: 13,752 rendered vehicle/flood reference images; separate 200-image synthetic evaluation set and 200-image real-world evaluation set with human-estimated absolute water-depth annotations.
- Decision: HOLD — real-world 200-image evaluation subset is potentially relevant to P11, but dataset-specific license, source image provenance, and permission for commercial AI training must be checked at the repository/data level. The rendered images are synthetic and must be tagged separately from real data.
