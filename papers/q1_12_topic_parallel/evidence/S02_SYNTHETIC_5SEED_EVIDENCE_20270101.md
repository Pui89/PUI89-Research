# S02 — Five-Seed Synthetic Source-Separation Evidence Record

**Topic:** S02 — Physics-Guided Separation of Terrain-Induced Vibration and Robot Anomalies  
**Evidence class:** SYNTHETIC ONLY  
**Status:** Topic-specific synthetic source-separation baseline complete in five seeds; not G6  
**Repository:** `Pui89/PUI89-Research`  
**Workflow:** [Run 53132766336](https://github.com/Pui89/PUI89-Research/actions/runs/53132766336)  
**Workflow head commit:** `5dbf798e09549a4bb8d9b824c67e35e2bad929dd`  
**Artifact ID:** `18399311508`  
**Artifact SHA-256:** `e3c696f0c0b83d45f9f54f91e6a6f1e2ef9c2e18e0d7bcbf1f5a3dbcfb4f78d6`

## Data and integrity

Five seeds: 18901, 28901, 38901, 48901 and 8901. Each seed generated 1,200 S02 records (6,000 total). Held-out known episodes were 176, 216, 228, 204 and 215 (1,039 total). All five S02 topic reports completed the synthetic source-separation baseline and passed the zero-component negative control.

All 60 topic JSONL files in the five-seed portfolio were independently checked: SHA-256 matched the manifest, line counts matched, record IDs were unique, and no scenario group crossed data splits. The generator audit reported zero problems and 14,400 records audited per seed.

An additional S02-specific input audit covered all 6,000 records. No latent component arrays appeared in the input object; both `robot_fault_type_provided_to_model` and `terrain_source_components_provided_to_model` flags were false in every record. Ground-truth component arrays remained under simulator-only ground truth.

| Seed | S02 JSONL SHA-256 | Manifest SHA-256 | Integrated report SHA-256 |
|---:|---|---|---|
| 18901 | `59feb0544b293afae331b5c8f136e368a6f1fba00f8920d2daf198eaa475c0f5` | `d2bd75aa1a5b741d2b6a586cd26f9f2f6f627f0a4b7f12e006d67e0c54056d50` | `4532f9499893889f4645268c8acc89a8fa6ae64291ea20d6ec4fffd170e002b8` |
| 28901 | `e3065ec8f6e2ce671a41f25af4caf0940847d2cdbde8b91ff7db411d38a3005b` | `fc7373528cf5ae1b096bfb2399094b43cf2fdba1249c62fc1d79a7eed22844cd` | `413c664bd482a37d992b82d4ed2e809c751bd28a03f14912c8aeff68d39cc9f7` |
| 38901 | `c54c6a4a6af48a34eed7271e1ffeb3dd03c851b1b677e2f1b53576d3d54ea7a6` | `17975f5d26c4b55a24c8fa92380d3473d2639cbd1e426cae990ec793e948472f` | `84e683c5ce6a461ea05aece88b4044a348467b5c4509d17c46f78b5c3e917d7a` |
| 48901 | `66722c7b6b1a8e5f4827afb4a6e25d36bddfad445ef72a8c6f143edeffc089e7` | `32d610e1e7cb201a5f5b2b82552876792652ec269cfdde52949358d8080c075b` | `b89990c39386881c87e6b0c2a44f6ab32480b4d5e43f057d02ea55f5f3a91ef1` |
| 8901 | `fda938d818e1d8c755a3f7e9a045812e907f888d1408d972a0caad1609d76a` | `e90905e3cf038787d3641035e47b26a0f1efad9ba516c36a823adde6caab199e` | `9233476c905f78f758f1ee056dd3b9932978b24367e1b4e8d303bc7ea78afa8b` |

## Component reconstruction

Per-episode RMSE means and 95% scenario-group bootstrap intervals:

| Seed | Test n | Gait RMSE [95% CI] | Terrain RMSE [95% CI] | Robot-anomaly RMSE [95% CI] |
|---:|---:|---:|---:|---:|
| 18901 | 176 | 0.002928 [0.002714, 0.003153] | 0.002705 [0.001922, 0.003610] | 0.003183 [0.002926, 0.003429] |
| 28901 | 216 | 0.002864 [0.002689, 0.003043] | 0.001697 [0.001405, 0.002028] | 0.002847 [0.002642, 0.003055] |
| 38901 | 228 | 0.002937 [0.002733, 0.003145] | 0.001784 [0.001420, 0.002232] | 0.002980 [0.002784, 0.003195] |
| 48901 | 204 | 0.002993 [0.002761, 0.003239] | 0.001819 [0.001409, 0.002335] | 0.003014 [0.002791, 0.003244] |
| 8901 | 215 | 0.002975 [0.002755, 0.003202] | 0.001874 [0.001502, 0.002345] | 0.002867 [0.002659, 0.003068] |

Across-seed mean ± SD: gait 0.002939 ± 0.000050 m/s²; terrain 0.001976 ± 0.000413 m/s²; robot anomaly 0.002978 ± 0.000135 m/s².

## Classification and anomaly indicator

Main source-attribution classifier mean accuracy was 0.6355 (SD 0.0248), below the majority-class baseline 0.6707 (SD 0.0379) in all five seeds. The separate robot-anomaly component-threshold indicator achieved mean accuracy 0.7737 (SD 0.0319), macro-F1 0.7696 (SD 0.0325), precision 1.00 and recall 0.6622 (SD 0.0459). It misses about one-third of anomaly-positive episodes and is not a validated alarm.

## Ablation and noise

The zero-component references yielded mean per-episode RMSE 0.051812 m/s² (terrain) and 0.069611 m/s² (robot anomaly). The fitted-component RMSEs were 0.001976 and 0.002978 m/s². The report's legacy field names contain `mae`, but source-code inspection confirms the values are calculated with the per-episode RMSE function.

Additional noise sigma 0.035: gait 0.004120, terrain 0.002596, robot 0.004126 m/s². Sigma 0.070: gait 0.006383, terrain 0.003996, robot 0.006612 m/s².

## Workflow and gate status

The 15-test Fast Track suite passed. The full multi-seed workflow returned HOLD/failure because H01 and V02 negative controls failed in all five seeds and N02 failed in one seed. S02 itself completed its synthetic baseline and passed its zero-component control in all five seeds. No physical validation, unseen waveform/gait/terrain OOD, full joint/motor/force telemetry, or safety-relevant detection-latency evaluation was performed.

## Scientific limits

1. The generator and estimator use the same analytic source-template family; the low RMSE may reflect a matched-basis inverse-crime effect.
2. No unseen waveform families, gait frequencies, contact-impulse shapes, terrain spectra, payloads or actuator dynamics were tested.
3. The main classifier is below majority accuracy in every seed.
4. The auxiliary anomaly indicator has low recall and is not a safety alarm.
5. The 2023 outdoor mobile-robot literature already addresses terrain/system vibration source discrimination and field condition monitoring.
6. No physical robot/field data, independent academic audit or novelty clearance exists.

**Decision:** S02 is a results-bearing synthetic working draft, not G6. The next critical work is generator/estimator family separation, OOD source-waveform experiments, claim-level novelty comparison and physical validation.
