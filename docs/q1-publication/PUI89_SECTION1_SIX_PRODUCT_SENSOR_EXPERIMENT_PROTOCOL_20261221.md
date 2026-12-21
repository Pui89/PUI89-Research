# Section 1 — Six-product candidate-sensor experiment protocol

**Status:** IMPLEMENTED as an idealized deterministic synthetic experiment harness. **Not** a physical sensor simulator, calibrated model, trained AI, or product validation.

## Scope
- Covers all six products and all twelve canonical Section 1 topics (72 product-topic workstreams).
- Candidate sensor experiments are topic-specific; no sensor is indiscriminately assigned to every product.
- C01 and N02 retain their existing research estimands and do not receive unrelated sensor channels.
- Candidate set includes FMCW/mmWave radar, UWB, Wi-Fi CSI, BLE channel sounding, RFID/NFC, capacitive, inductive/eddy-current, microwave dielectric, THz and GPR. THz/GPR are retained as deferred specialist comparators, not approved product integrations.

## Execution
Use `run_portfolio_experiments(samples, seed, noise_scale, dropout_rate)` from `pui89_core.section1_sensor_experiments`. Each topic is generated deterministically with its own seed. Ground truth comes from independent latent scenario state. Sensor channels are generated separately and may be noisy or dropped out. A dropped sensor does not erase the independent ground truth.

## Critical interpretation
- These equations create **procedural feature proxies**. They do not simulate electromagnetic propagation, FMCW chirps, radar point clouds, UWB CIR, Wi-Fi CSI channel physics, BLE phase ranging, RFID backscatter, dielectric spectra, THz spectroscopy, GPR wave propagation, or calibrated capacitive/inductive transducers.
- No quantitative sensor-performance, detection-range, safety, or cost claim can be inferred.
- No human annotation, manual correction, AI pseudo-labels, or prediction-as-ground-truth is permitted.
- Training remains unauthorized. Calibration, hardware procurement, physical testing, simulator-fidelity validation and product integration are not performed.
- A passing audit means only that the generated files/data satisfy schema, coverage, deterministic-GT provenance and policy checks.

## Candidate mapping
| Product | Topics | Main experiments |
|---|---|---|
| Coconut Harvest AI | C01/C02 | C02 radar range comparator and UWB comparator; C01 remains visual appearance only |
| PUI89 Sentinel | S01/S02 | S01 radar range comparator; S02 inductive component-state proxy |
| AI HOME | H01/H02 | H01 Wi-Fi CSI/UWB/BLE/radar comparison; H02 capacitive and microwave dielectric proxies |
| AI NOMAD | N01/N02 | N01 UWB and RFID/NFC tagged-item proxy; N02 remains thermal cooling research |
| PUI89 AI Global SUV | V01/V02 | Radar range/risk proxy; UWB only as a distinct comparator |
| AI Step-Through Scooter | M01/M02 | M01 radar water-surface range vs surveyed road-plane state; M02 inductive only as a conditional component-state proxy |

## Required next gates
1. Replace idealized equations with documented physics-based models and calibrated parameters.
2. Establish independent references and realistic environmental distributions.
3. Run baseline, ablation, OOD, multipath/interference, dropout, stale timestamp and false-safe analyses.
4. Verify dataset rights/provenance and privacy before any real data intake.
5. Require explicit Founder approval before hardware procurement, training authorization, product BOM changes or Section 2 asset reuse.


## Local execution and outputs

Install the repository in an available local Python 3.10+ environment, then run:

```bash
pui89-section1-sensors --samples 100 --seed 8901 --noise-scale 1.0 --dropout-rate 0.05 --output section1_sensor_experiments
```

The command writes `experiments.json`, `analysis.json` and `audit.json`. The analysis reports sample coverage, fixed-rule proxy classification metrics (where a matching independent target exists), false-negative/false-positive counts, and range MAE for directly comparable range channels. It does not rank or approve hardware.

The implemented experiment generator currently emits topic-specific proxies only for modalities in `TOPIC_CANDIDATES`. THz and GPR are defined as screened/deferred modality families, not currently generated or evaluated in the active 12-topic run. BLE is generated only where listed (H01) and is not assumed to be a UWB replacement.
