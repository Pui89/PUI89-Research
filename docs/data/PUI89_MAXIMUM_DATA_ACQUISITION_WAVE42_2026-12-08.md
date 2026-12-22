# PUI89 Maximum-Speed Data Intake — Wave 42
Date: 2026-12-08

## Scope
Read-only source discovery and intake-register additions for the six-product portfolio and twelve research topics. No source media was downloaded, opened, extracted, or inspected. No training or inference was run.

## Intake results
- 6 source records added.
- 4 HOLD for primary package/licence/provenance review.
- 2 excluded (non-commercial/no-derivatives; prohibited model origin).
- 0 download-approved.
- 0 training-approved.
- 0 downloaded; 0 frames extracted; 0 model runs.

## Highest-priority review candidates
1. Baby Broccoli RGB-D: 1,759 RGB/depth pairs, CC BY 4.0 stated in the article; confirm exact Mendeley package-level licence.
2. RaspberryJalisco: 11,884 tiled images and 174,763 boxes; article CC BY, but verify the exact dataset package and asset rights.
3. STONE: 43 sequences and 50,878 frames with camera/LiDAR/radar and traversability labels; official page does not establish commercial dataset licence.
4. Orange Fruit and Peduncle RGB-D: real orchard RGB-D plus physical measurements and harvesting outcomes; Zenodo displays CC BY-SA 4.0, so share-alike obligations require review.

## Exclusions
- Lychee RGB-D Maturity Dataset: CC BY-NC-ND 4.0; excluded because commercial use and derivatives are not allowed. China origin itself is not a disqualifier for raw data under the user's updated data-origin rule.
- SyntheticStreetScenes: dataset card says CC BY 4.0, but identifies MiniMax H3 as its generation model; excluded under PUI89's model-origin restriction.

## Training gate
Training is not started. The current intake has no individually cleared training assets, and no dataset bytes or local training environment were supplied. The broad instruction to train does not override item-level rights/provenance checks. No paid services, cloud GPU, purchases, GitHub Actions, downloads, installations, or hardware changes were used.

## GitHub safety
This Wave 42 register is on a new feature branch based on main. No changes were made to main and no pull request was opened.
