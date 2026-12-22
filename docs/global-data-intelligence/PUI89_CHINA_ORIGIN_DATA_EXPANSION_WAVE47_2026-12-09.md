# PUI89 China-Origin Image and Video Data Expansion — Wave 47
Date: 2026-12-09

## Founder rule clarification
PUI89 may acquire and use China-origin **images, videos, annotations and raw data** when the exact dataset licence permits commercial ML use and asset provenance/privacy checks pass. This permission does **not** permit China-origin or China-controlled **AI models, model weights, cloud services, compute providers, hardware, sensors, robotics platforms, SDKs or other technology dependencies**. Those remain excluded. Data origin and technology dependency are separate gates.

## Best new China-origin data leads

| Dataset | Publisher-reported content | PUI89 mapping | Gate |
|---|---|---|---|
| PaveDistress | 9.75 GB; high-resolution 3854×2065 images; cracks, patches, potholes; China S315 highway | SUV, Scooter | **Conditional PASS — quarantine candidate**; CC BY 4.0 displayed by Mendeley; inspect archive and rights metadata |
| UAV-GCD | 2,527 aerial images; 16,251 boxes; six damage categories; source video flights described | SUV, Scooter | **Conditional PASS — quarantine candidate**; CC BY 4.0 displayed; verify whether original videos are included |
| Road Surface Image Dataset with Detailed Annotations | 370,151 images; 27 road-surface classes; 5.63 GB ZIP | SUV, Scooter | **Conditional PASS — quarantine candidate**; CC BY 4.0 displayed; inspect labels and split |
| RoadDamageVision China-Spain UAV subset | 238 MB COCO archive; six defect classes overall; Chinese imagery includes D10/D20 | SUV, Scooter | **Conditional PASS after country isolation**; CC BY 4.0 displayed; isolate only China-provenance assets and labels |
| Hairy Peach Smart-Orchard Ripeness Images | China smart-orchard fruit ripeness image package | Coconut (transfer only) | **Conditional PASS — quarantine candidate**; Science Data Bank displays CC BY 4.0; verify package size and labels. Not coconut ground truth |
| CaryaData Chinese Hickory | 1,661 natural-orchard canopy images; 3,211 fruit instances; three maturity levels + unknown | Coconut (transfer/localization analogue) | **HOLD**; dataset-specific commercial licence not yet confirmed |
| D²-City | 10,000+ China dashcam videos; 720p/1080p; ~1,000 annotated videos | SUV, Scooter | **HOLD**; commercial licence/access terms not confirmed |
| DrivingDojo | ~18k videos, ~150 hours, Chinese cities, camera poses and driving interactions | SUV, Scooter | **REJECT**; CC BY-NC 4.0 reported, incompatible with PUI89 commercial-only requirement |
| Vehicle-1M | 936,051 images; 55,527 vehicles; 400 vehicle models | SUV | **REJECT**; source explicitly says academic purpose only, no commercial use |
| DIML/CVLAB RGB-D | Indoor Kinect RGB-D and outdoor ZED stereo/depth data | HOME, NOMAD, Sentinel | **REJECT**; source explicitly prohibits commercial use |
| World Vehicle-Road Collaborative Dataset | 72,890 multi-sensor frames; cameras and LiDAR across urban/highway/intersections in Beijing | SUV, Scooter | **HOLD**; public release reported but commercial reuse terms not established |

## Acquisition order
1. **Road datasets first:** PaveDistress, UAV-GCD, Road Surface Image Dataset, and country-isolated RoadDamageVision.
2. **Agriculture:** hairy peach orchard package for generic fruit detection/ripeness feature pretraining only; pursue CaryaData licence clarification before considering it.
3. **Video:** D²-City and DrivingDojo are discovery leads only; neither is approved for commercial training at this time.
4. **Robotics/indoor:** continue seeking China-origin RGB-D/robotics data only where commercial reuse is explicit; do not use China-origin robot models, sensors, SDKs or hardware.

## Important model/data separation
A dataset being captured by Chinese researchers, in China, or using a Chinese camera does not automatically make the dataset unusable under the revised rule. However, if a dataset's licence is non-commercial, unclear, or tied to restricted terms, it remains HOLD/REJECT. No Chinese pretrained model, weights, cloud, compute, sensor, hardware or robotics platform may be introduced into PUI89.

## Execution status
- New dataset candidates added to register: 11.
- Candidate datasets approved for training now: 0.
- Binary files downloaded into PUI89: 0.
- Privacy/archive scans completed: 0.
- Training/test/validation/evaluation runs: 0.
- No model/hardware/cloud was adopted.
- No binary datasets committed to GitHub. Register and documentation only.
- No main-branch change, merge, deployment, paid service, cloud GPU or GitHub Actions run.

## Primary source URLs
- PaveDistress: https://data.mendeley.com/datasets/f46zt2g83x/1
- UAV-GCD: https://data.mendeley.com/datasets/8wspgcpby6/1
- Road Surface Image Dataset: https://data.mendeley.com/datasets/w86hvkrzc5/3
- RoadDamageVision: https://data.mendeley.com/datasets/ypm4h4z25c/3
- Hairy Peach Smart-Orchard: https://www.scidb.cn/en/detail?dataSetId=d44f02c0fb6543eba6210f39b36240ff
- CaryaData: https://www.nature.com/articles/s41597-026-07407-9
- D²-City: https://outreach.didichuxing.com/d2city/d2city
- DrivingDojo: https://drivingdojo.github.io/
- Vehicle-1M: https://www.nlpr.ia.ac.cn/iva/homepage/jqwang/Vehicle1M.htm
- DIML/CVLAB RGB-D: https://dimlrgbd.github.io/
- World Vehicle-Road Dataset report: https://en.ncsti.gov.cn/home/gridview/202406/t20240613_164330.html
