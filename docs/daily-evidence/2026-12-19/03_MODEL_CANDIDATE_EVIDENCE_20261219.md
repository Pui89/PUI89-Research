# PUI89 Model Candidate Evidence — 19 December 2026

**Primary evidence:** Merged PR #234, `feat/tiny-ai-robotics-mode-registry-20261219`, plus `docs/PUI89_TINY_AI_ROBOTICS_MODE_REGISTRY_20261219.md` in main.  
**Status:** DISCOVERED / SCREEN REQUIRED. No candidate is approved for download or deployment.

## Model candidates recorded by the merged registry

| Candidate | Intended capability | Evidence status / limitation |
|---|---|---|
| `timm/mobilenetv3_small_100.lamb_in1k` | Compact image classification/backbone | DISCOVERED / SCREEN REQUIRED; model-card metadata is not an approval. |
| `qualcomm/MobileSam` | Promptable image segmentation | DISCOVERED / SCREEN REQUIRED. |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` | Image/video question answering and descriptions | DISCOVERED / SCREEN REQUIRED; 500M family and reported 1.8 GB GPU RAM for video inference, so not a tiny CPU model. |
| `depth-anything/Depth-Anything-V2-Small-hf` | Relative monocular depth cue | DISCOVERED / SCREEN REQUIRED; relative depth is not calibrated metric range. |
| `mobility-model-zoo/pace-cnn` | IMU activity-recognition reference | DISCOVERED / SCREEN REQUIRED; experimental and not trained for luggage handling events. |
| `ibm-granite/granite-timeseries-ttm-r2` | Time-series model lead | DISCOVERED / SCREEN REQUIRED; exact revision, licence and task fit require verification. |
| `lerobot/smolvla_base` | Vision-language-action research | DISCOVERED / SCREEN REQUIRED; not a tiny model and not authorized for physical actuation. |
| `eoinedge/pose-micro` | Compact pose-related model lead | DISCOVERED / SCREEN REQUIRED; exact task fit and deployment evidence require screening. |

**Rejected commercial-path candidate:** `Adaptive-Machine-Patterns/amp-tadpole` is marked REJECT in the merged PR because its model card lists CC BY-NC 4.0 and a machinery-use warning.

## Required screening before approval

- Exact immutable model revision and checkpoint files.
- Publisher, ownership/control and non-China-origin/control evidence.
- Base-model lineage and training-dataset provenance.
- Commercial-use, modification and AI-training rights.
- Dependencies, security advisories and software licences.
- Parameter count, memory, latency and CPU-only feasibility on an identified test machine.
- Task-specific evaluation against deterministic and classical baselines.
- Safe integration boundary: perception/planning may propose; independent deterministic safety supervision controls any later bounded execution.

## Verified limits

The merged PR #234 explicitly records: no model weights downloaded, no candidate approved, no training and no benchmark run. This audit performed no new Hugging Face search or download. Therefore all listed leads remain candidates, not selected models or measured winners.
