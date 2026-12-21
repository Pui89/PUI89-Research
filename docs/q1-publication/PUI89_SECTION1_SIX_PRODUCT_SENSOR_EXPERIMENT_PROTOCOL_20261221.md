# Section 1 — Six-product candidate-sensor experiment protocol

**Status:** IMPLEMENTED as an idealized deterministic synthetic experiment harness. **Not** a physical sensor simulator, calibrated model, trained AI, or product validation.

## Scope
- Covers all six products and all twelve canonical Section 1 topics. The coverage matrix contains 6 × 12 = 72 cells; the canonical registry assigns each of the 12 topics to exactly one owning product, so there are 12 canonical topic assignments (not 72 cross-product research workstreams).
- Candidate sensor experiments are topic-specific; no sensor is indiscriminately assigned to every product.
- All twelve topics retain their canonical estimands. C01, N02 and M02 are baseline-only in this candidate-sensor intake; their existing Section 1 signal channels are still generated and audited.
- Screened technology inventory includes FMCW/mmWave radar, UWB, Wi-Fi CSI, BLE channel sounding, RFID/NFC, capacitive, inductive/eddy-current, microwave dielectric, THz and GPR. Active experiments currently generate topic-specific proxies for radar, UWB, Wi-Fi CSI, BLE, capacitive, microwave dielectric and inductive/eddy-current. RFID/NFC, THz and GPR remain deferred and are not generated in this batch.

## Execution
Use `run_portfolio_experiments(samples, seed, noise_scale, dropout_rate, max_workers=12)` from `pui89_core.section1_sensor_experiments`. The 12 topic experiments run concurrently (up to 12 workers), each with an independent deterministic seed. Parallel and sequential runs must produce identical per-topic hashes. Ground truth comes from independent latent scenario state. Sensor channels are generated separately and may be noisy or dropped out. A dropped sensor does not erase the independent ground truth.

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
| AI NOMAD | N01/N02 | N01 UWB range/trajectory-support comparator alongside IMU/contact handling-event signals; N02 remains thermal cooling research. RFID/NFC is deferred because tagged-item presence is not the N01 handling-event estimand. |
| PUI89 AI Global SUV | V01/V02 | FMCW/mmWave radar range comparator for V01 road/water geometry and V02 hazard-range/time evidence; UWB is not active in V02 because no distinct risk estimand is currently justified |
| AI Step-Through Scooter | M01/M02 | M01 radar water-surface range vs road-plane reference; M02 remains baseline-only using its canonical two-wheel dynamics channels. Inductive sensing is not active for M02 because component-state sensing does not directly measure the stability-anomaly estimand. |

## Required next gates
1. Replace idealized equations with documented physics-based models and calibrated parameters.
2. Establish independent references and realistic environmental distributions.
3. Run baseline, ablation, OOD, multipath/interference, dropout, stale timestamp and false-safe analyses.
4. Verify dataset rights/provenance and privacy before any real data intake.
5. Require explicit Founder approval before hardware procurement, training authorization, product BOM changes or Section 2 asset reuse.


## Local execution and outputs

Install the repository in an available local Python 3.10+ environment, then run:

```bash
pui89-section1-sensors --samples 100 --seed 8901 --noise-scale 1.0 --dropout-rate 0.05 --max-workers 12 --output section1_sensor_experiments
```

The command writes `experiments.json`, `analysis.json` and `audit.json`. The analysis reports sample coverage, fixed-rule proxy classification metrics (where a matching independent target exists), false-negative/false-positive counts, and range MAE for directly comparable range channels. It does not rank or approve hardware.

The implemented experiment generator currently emits topic-specific proxies only for modalities in `TOPIC_CANDIDATES`. THz and GPR are defined as screened/deferred modality families, not currently generated or evaluated in the active 12-topic run. BLE is generated only where listed (H01) and is not assumed to be a UWB replacement.


## Full canonical topic coverage

| Topic | Owning product | Existing Section 1 baseline channels | New candidate intake |
|---|---|---|---|
| C01 | Coconut Harvest AI | RGB mean, surface hue, reflectance | Baseline-only; no new sensor justified for appearance-group scope |
| C02 | Coconut Harvest AI | Stereo/RGB-D geometry and disparity | FMCW/mmWave radar, UWB range comparators |
| S01 | PUI89 Sentinel | IMU, foot contact, terrain slope/geometry | FMCW/mmWave radar range comparator; not a traversability label by itself |
| S02 | PUI89 Sentinel | IMU, chassis dynamics, motor current | Inductive/eddy-current conditional component-state comparator |
| H01 | AI HOME | PIR, thermal-presence proxy, door contact | Wi-Fi CSI, UWB, BLE channel sounding and radar comparators |
| H02 | AI HOME | Leak, smoke, temperature, current, humidity | Capacitive and microwave-dielectric water/moisture proxies |
| N01 | AI NOMAD | IMU, angular speed, contact impulse | UWB range/trajectory-support comparator; event GT remains simulator rigid-body/contact state |
| N02 | AI NOMAD | Temperature, fan RPM/power, battery state | Baseline-only; preserve thermal cooling-degradation estimand |
| V01 | PUI89 AI Global SUV | Camera range, radar range, wheel speed, water depth | FMCW/mmWave radar comparator |
| V02 | PUI89 AI Global SUV | Camera/radar risk, IMU yaw, wheel speed, timestamp age | FMCW/mmWave radar comparator; timestamp/fault tests remain required |
| M01 | AI Step-Through Scooter | Water depth/current, visibility, edge clearance | FMCW/mmWave radar water-surface range comparator |
| M02 | AI Step-Through Scooter | IMU yaw, wheel speed, steering, friction estimate | Baseline-only; no inductive candidate until a stability-relevant estimand is justified |

The generated portfolio reports **6 products, 12 topics, 72 matrix cells and 12 canonical topic-to-owner assignments**. It generates 100 records per topic by default (1,200 total) and runs the 12 topic jobs concurrently by default. These are software-generated proxy records only; tests and the CLI have been implemented but have not yet been executed in a local Python environment. Empty matrix cells mean “not owned by this product”; they are not extra research workstreams. RFID/NFC, THz and GPR remain screened/deferred and are not generated in the active experiment batch.
