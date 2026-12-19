# PUI89 Non-China Free/Open Model Watch — 12-Topic Mapping

**Checked:** 20 December 2026  
**Source of topic names:** `PUI89_CANONICAL_12_TOPIC_REGISTRY_20261219.md`  
**Status:** DISCOVERED / PRELIMINARILY SCREENED. No weights downloaded, no rights approval, no benchmark, no model integration, no training.  
**Policy:** Exclude China-origin or China-controlled AI models/weights, infrastructure and dependencies. No paid APIs, paid inference, cloud GPUs, Kaggle or purchases. Model output is never ground truth.

## 1. Executive decision

The most useful newly screened candidates for PUI89 are not giant chat models. They are task-specific vision encoders, stereo geometry models and time-series models:

- **DINOv3 (Meta, US):** primary visual feature-extractor candidate for C01, C02, S01, V01 and related visual work. Meta describes its weights and training code as released under a commercial license; the small ViT-S and ConvNeXt-T variants are the practical starting points. This is a custom license, not Apache/MIT, and it has trade-control restrictions and attribution/redistribution conditions. Check exact repository gate and license before download.
- **MOMENT-1 (Carnegie Mellon / Auton Lab, US):** time-series foundation-model candidate for S02, H02, N01, N02, V02 and M02. The Hugging Face card identifies MIT licensing and supports classification, forecasting, anomaly detection and imputation. Start with the smallest applicable checkpoint; do not assume the Large checkpoint is CPU-friendly.
- **Chronos-2 (Amazon, US):** 120M-parameter Apache-2.0 forecasting baseline for multivariate sensor signals. It forecasts quantiles; it is not a ready-made event classifier or fault diagnosis system.
- **TimesFM 2.5 (Google Research, US):** 200M-parameter Apache-2.0 forecasting baseline. Use version 2.5 only. **TimesFM 3.0 weights are non-commercial/non-production and are excluded** from PUI89's commercial pathway.
- **SmolVLM2 (Hugging Face, France/US):** Apache-2.0 lightweight image/video-language model for evidence-grounded scene description and operator assistance. It is not a detector ground truth source or safety controller.
- **Florence-2 (Microsoft, US):** MIT vision-language model for captioning, detection and segmentation tasks. Older but practical as a baseline; exact weight and training-data provenance still needs review.

Other useful leads are conditional or excluded for specific reasons below. This watch does not mean all candidates are approved.

## 2. Shortlist and licensing / compute screen

| Model / owner | Origin screen | Public weight licence / use | Free-compute practicality | PUI89 decision |
|---|---|---|---|---|
| `facebook/dinov3-convnext-tiny-pretrain-lvd1689m` / Meta | US | Meta DINOv3 custom commercial license; restrictions apply | 27.8M params; best first visual-backbone test | **ADVANCE TO RIGHTS/ACCESS CHECK** |
| `facebook/dinov3-vits16-pretrain-lvd1689m` / Meta | US | Same DINOv3 license | 21.6M params; small visual feature extractor | **ADVANCE TO RIGHTS/ACCESS CHECK** |
| `nvidia/c-foundationstereo-s` / NVIDIA | US | NVIDIA Open Model License; model card says ready for commercial use | Stereo depth; inference benchmarks use GPU/Jetson; not a guaranteed free-CPU run | **HOLD** — model card says its training used pseudo-label ground truth; do not use its outputs as GT; check if this conflicts with the strict PUI89 no-pseudo-label rule before adoption |
| `AutonLab/MOMENT-1-small/base/large` / Carnegie Mellon Auton Lab | US | MIT on MOMENT-1-large card; verify exact small/base checkpoint metadata too | Large may need GPU; small/base preferred for free compute | **ADVANCE TO BASELINE SCREEN** |
| `amazon/chronos-2` / Amazon | US | Apache-2.0 | 120M parameters; local CPU/Colab feasibility to benchmark | **ADVANCE TO BASELINE SCREEN** |
| `google/timesfm-2.5-200m-pytorch` / Google Research | US | Apache-2.0 | 200M parameters; local CPU/Colab feasibility to benchmark | **ADVANCE TO BASELINE SCREEN** |
| `HuggingFaceTB/SmolVLM2-500M-Video-Instruct` / Hugging Face | France/US; verify legal entity/control at approval | Apache-2.0 on family card; verify exact repo | 500M family; lighter than 2.2B, but video inference still needs RAM/compute | **ADVANCE TO OPTIONAL VLM SCREEN** |
| `microsoft/Florence-2-base` / Microsoft | US | MIT model card | 0.23B family; reasonable optional visual baseline | **CONDITIONAL** — review training-data provenance and custom-code dependencies |
| `facebook/sam3.1` / Meta | US | Custom SAM license, not standard OSI licence; gated access | High-end vision model; not a free hosted inference entitlement | **HOLD** — gated access, legal review and resource check |
| `nvidia/Kumo-Anomaly` / NVIDIA | US | Apache-2.0 label | 8M parameters but model card's tested setup uses A100/H100 and NVIDIA GPU stack | **HOLD** — model card lists mixed human/synthetic/automatic benchmark labels and Kaggle evaluation sets; do not use those evaluation sets under PUI89 policy; verify intended commercial-use terms |
| `meta-models/Muse-Glimmer-30B` / Meta | US | Apache-2.0 | 29.6B params; repo about 59.6GB, 4-bit variants still need substantial RAM/VRAM | **WATCH ONLY** — not a zero-cost practical first model |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` / Mistral | France | Mistral 5 Ecosystem Open-Weight License; commercial use with restrictions, including large-enterprise/MaaS conditions | 95.2B total, 6.7B active; official recipe expects 1×H100/H200 | **WATCH ONLY** — hardware is outside zero-cost plan |
| `amazon/Ergo` / Amazon | US | Amazon Ergo Open-Weights License permits commercial use subject to terms | 1.1T-class model; not practical on available free compute | **WATCH ONLY** |
| `apple/DepthPro2` / Apple | US | Apple ML Research Model License — non-commercial research only | 24M–872M variants | **REJECT for PUI89 commercial pathway** |
| `microsoft/moge-3-vitg` / Microsoft | US | CC BY-NC-SA 4.0 weights; upstream datasets include non-commercial/research-only sources | Large model | **REJECT for PUI89 commercial pathway** |
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` / DeepSeek | China | MIT | Very large (763B) | **REJECT — China-origin/control exclusion** |
| `Qwen4-35B-A3B` / Alibaba Qwen | China | Apache 2.0 | Large | **REJECT — China-origin/control exclusion** |
| `Time-RCD` / THU-SAIL Lab | China-linked university lab | Checkpoint/code terms need separate review | Anomaly detection specialist | **REJECT under current China-origin/control policy** |

A free download does not make inference free. Hugging Face's Free account has no included Inference Provider credits. Local CPU or free Colab may be used only if available; Colab GPU availability and quotas are not guaranteed. No paid hosted endpoint is approved.

## 3. Model mapping to the canonical 12 topics

This section maps models to the existing topics. It does **not** add, rename, split or merge topics. No model is mandatory; the simplest baseline remains the comparator.

| Topic | First candidates to evaluate | Role and limitations |
|---|---|---|
| **C01 — Automatic Coconut Appearance-Group Classification under Visual Variations** | DINOv3 ViT-S/16 or ConvNeXt-Tiny; Florence-2-base as optional comparison | Frozen visual features + small deterministic/learned head. Must first fix the circular synthetic-score label issue. Model predictions are not labels/GT. |
| **C02 — Occlusion-Aware 3D Coconut Localization and Geometric Reconstruction** | DINOv3 small backbone; NVIDIA FoundationStereo only if founder accepts its pseudo-label pretraining provenance | Calibrated multi-view geometry remains primary GT. Do not use Apple DepthPro2 or MoGe-3 weights in commercial PUI89 work (non-commercial licences). Stereo model outputs are estimates, not GT. |
| **S01 — Robot-Conditioned Terrain Traversability Assessment with Uncertainty Estimation** | DINOv3 small backbone; SAM3.1 only after access/legal review; geometric height-map/point-cloud baseline first | Visual features and optional masks support terrain classes; actual traversability GT remains robot geometry + terrain/contact simulation. FoundationStereo is conditional and must not override geometry or safety gates. |
| **S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies** | MOMENT-1 small/base; Chronos-2; TimesFM 2.5; classical DSP/TCN baseline | Evaluate anomaly score, event onset and source attribution. Forecast residuals alone cannot distinguish terrain from internal robot faults; use gait/contact conditioning and counterfactual simulator GT. |
| **H01 — Privacy-Preserving Identity-Free Occupancy Estimation** | Classical radar/DSP/CFAR + geometric occupancy baseline; MOMENT small/base only if numeric sensor streams suit it | No qualifying ready-made occupancy model was established in this scan. Avoid face/person identity models. Preserve identity-free output and no persistent IDs. |
| **H02 — Sensor-Fault-Aware Multimodal Home Hazard Detection and Evidence Assessment** | MOMENT small/base; Chronos-2; SmolVLM2-500M optional for grounded image/video description | Model outputs are evidence cues only. Deterministic fusion policy must return hazard / no-hazard / UNKNOWN and detect stale/conflicting sensors. Kumo-Anomaly remains HOLD. |
| **N01 — Luggage Handling-Event Reconstruction from Multimodal Sensor Data** | MOMENT small/base; Chronos-2; TimesFM 2.5; compact 1D CNN/TCN baseline | Use sensor windows for event reconstruction and compare against simulator contact/impulse GT. Forecasting models are comparators, not event labels. |
| **N02 — Thermal-Model Residual-Based Detection of Cooling Degradation and Energy-Aware Control in Mobile Edge-AI Luggage** | MOMENT small/base; Chronos-2; TimesFM 2.5 | Forecast thermal telemetry and compare residual/fault onset under injected cooling faults. Physical RC model and deterministic fan-control baseline remain primary. |
| **V01 — Vehicle-Centric Road and Water-Hazard Perception under Adverse Conditions** | DINOv3 small backbone; SAM3.1 after access/legal review; Florence-2 optional | Visual features/masks only. Water depth needs calibrated geometry/sensor GT. Monocular depth is not automatically metric. |
| **V02 — Asynchronous Multimodal Vehicle Risk Estimation with Fault-Aware Abstention** | MOMENT small/base; Chronos-2; TimesFM 2.5; DINOv3 for image features | Time alignment, timestamp uncertainty, sensor fault and deterministic late fusion are central; no foundation model may hide missing/stale data. |
| **M01 — Rider-View Floodwater Depth Estimation and Two-Wheel Mobility Hazard Assessment** | DINOv3 small backbone for road/water surface features; calibrated stereo/geometry only after suitability tests | No model from this scan is approved to output floodwater metric depth. FoundationStereo has reported weak cases for transparent/water scenes; use calibrated geometry/reference measurements. |
| **M02 — Physics-Guided Two-Wheel Stability Anomaly Detection under Sensor Faults** | MOMENT small/base; Chronos-2; TimesFM 2.5; compact 1D CNN/TCN baseline | Use inertial/vehicle-state time series; simulator dynamics are GT. Forecasting/anomaly scores are not proof of instability or safety. |

## 4. New model findings that change the current research plan

1. **DINOv3 becomes the leading shared visual-backbone candidate.** Prefer the 21.6M ViT-S or 27.8M ConvNeXt-Tiny before ViT-L/7B. It is self-supervised and Meta states commercial licensing; retain its custom-license and trade-control conditions.
2. **MOMENT is a more direct sensor-series candidate than a generic chat/VLM.** It supports forecasting, classification, anomaly detection and imputation. Start with small/base; compare with Chronos-2 and TimesFM 2.5.
3. **Chronos-2 and TimesFM 2.5 are forecast comparators, not fault classifiers.** Their quantile forecast residuals may be used as one feature in a broader physics/evidence model.
4. **NVIDIA FoundationStereo is the strongest newly found stereo-geometry candidate for C02/S01**, but the card discloses pseudo-label ground truth in its training data. Keep it on HOLD until PUI89 explicitly resolves that policy conflict. Never use its predictions as GT.
5. **No commercial depth model from the newest search was cleared unconditionally.** Apple DepthPro2 and Microsoft MoGe-3 weights are non-commercial; exclude them from the PUI89 product pathway.
6. **Do not chase the biggest daily trending model.** Mistral Nano Preview needs H100/H200; Muse Glimmer's repository is about 59.6GB; Amazon Ergo is far beyond free local compute. Popularity is not task fit or Q1 novelty.

## 5. Daily Hugging Face discovery protocol

Hugging Face publishes new and updated repositories continuously. Treat its Trending page as a discovery feed, not a quality ranking.

For each daily/weekly scan:
1. Query Hugging Face model Hub by relevant task tags: image-feature-extraction, image-classification, object-detection, image-segmentation, depth-estimation, stereo-depth, video-object-segmentation, time-series-forecasting, time-series-classification and time-series-anomaly-detection.
2. Record repository ID, immutable commit SHA, release/update date, publisher, country/control nexus, task tags, model size, exact weight files, model licence, code licence, gated-access conditions and model card.
3. Inspect training-data provenance and any human/pseudo-label disclosures. Do not use predictions as ground truth.
4. Reject China-origin/control, non-commercial weights, paid-only APIs, unclear ownership or inaccessible licence terms.
5. Check dependencies and code security; pin exact versions and hashes before any approved download.
6. Run a small CPU/free-Colab feasibility test only after rights screening. Record RAM/VRAM, latency, throughput and failure cases.
7. Compare against the current topic baseline. Admit a model only if it improves a defined metric without breaking privacy, UNKNOWN, provenance, or zero-cost constraints.
8. Update this register only when a candidate passes a gate. Keep rejected candidates with a reason so they are not repeatedly rediscovered.

Recommended discovery entry points:
- Hugging Face trending: https://huggingface.co/models?sort=trending
- Open-weight filter: https://huggingface.co/models?other=open-weights
- Vision depth trending: https://huggingface.co/models?pipeline_tag=depth-estimation&sort=trending
- Hugging Face Fall 2026 ecosystem report: https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026

## 6. Required evidence before model approval

For every candidate and exact checkpoint:
- Publisher and country/control verified from official organisation sources.
- Exact immutable repository revision and checkpoint file names.
- Separate code, weights and upstream-data licence review.
- Commercial use, fine-tuning, derivative, redistribution and publication terms recorded.
- Training-data provenance, privacy and annotation/pseudo-label disclosure reviewed.
- Dependency/control chain reviewed for China-origin/control components.
- SHA-256 computed after authorised download.
- CPU/Colab runtime measured; free availability not assumed.
- Task-specific metrics, OOD, fault injection, calibration and UNKNOWN behaviour benchmarked.
- Security scan and reproducible environment recorded.
- Founder approval before download/training if rights or policy status is conditional.

## 7. Current decision register

| Gate | Status |
|---|---|
| Non-China model discovery | SCREENED at publisher level for listed candidates |
| Commercial-use licence | Initial review only; custom terms remain conditional |
| Exact checkpoint/revision hashes | NOT RECORDED — no download |
| Upstream training-data rights | INCOMPLETE for most candidates |
| PUI89 no-human-label / no-pseudo-label compatibility | INCOMPLETE; FoundationStereo explicitly HOLD |
| CPU / free Colab benchmarks | NOT RUN |
| Model execution/inference integration | NOT IMPLEMENTED — only the offline benchmark-planning scaffold is implemented |
| Training | NOT AUTHORIZED |
| Topic count | Unchanged: exactly 12 |
| Q1 novelty | Unchanged: all topic-specific novelty claims remain HOLD until separate review |

**No model is approved for product deployment by this document.** This is a model-discovery and shortlist update only.


## 8. Implemented offline benchmark-planning scaffold

A machine-readable copy of the topic/model mapping is maintained at
`config/pui89_non_china_model_register.v1.json`. The offline plan builder is
`scripts/build_model_benchmark_plan.py`; safety tests are in
`tests/test_model_register.py`.

Run from the repository root:

```bash
python scripts/build_model_benchmark_plan.py
```

The command writes `reports/model_benchmark_plan.csv` with one row per
topic/model candidate. It performs no network calls, model downloads, model
loading, or training. Each row is marked `PLAN_ONLY_NOT_RUN`. The register
hard-codes downloads and training as not authorised until exact checkpoint
rights, provenance, country/control, SHA-256, and free-compute gates are
completed.

This is an implemented planning tool, not model inference integration or
evidence that any checkpoint has run. The test suite has been authored but
has not yet been executed.


## 9. Read-only daily Hugging Face discovery scanner

The repository now includes `scripts/huggingface_metadata_watch.py`. It queries
the public Hugging Face model metadata API for vision, time-series, depth/
geometry and robotics terms, sorts by last-modified metadata, deduplicates
repository IDs, and writes a JSON discovery report.

Run manually when checking for new releases:

```bash
python scripts/huggingface_metadata_watch.py --limit 30
```

Output: `reports/huggingface_daily_metadata_watch.json`.

The scanner reads public metadata only. It does not download weights, datasets,
or model cards as files; does not run inference; and cannot establish publisher
country/control, commercial rights, upstream training-data provenance, or
China-controlled dependency status. Name-token exclusion is only a conservative
filter, not proof of origin. Every candidate remains DISCOVERY_ONLY until the
full manual/legal gates in Section 6 pass.

No scheduled GitHub Actions workflow is added because PUI89's Actions budget
and no-unapproved-Actions rule remain in force. This is a manually triggered
daily/weekly discovery utility, not an always-on crawler.

Tests are authored in `tests/test_huggingface_metadata_watch.py`; execution
status remains NOT YET RUN.
