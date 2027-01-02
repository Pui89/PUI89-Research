# N02 Engineering-Only RC Thermal Prototype — 2027-01-03

**Status:** engineering prototype only; NOT accepted as canonical N02 research evidence.  
**Canonical Registry:** remains PROPOSED / DOCUMENTED ONLY.  
**Novelty:** HOLD.  
**Physical validation:** NOT PERFORMED.

## Reproduction

```bash
python n02_rc_thermal_model.py --output-dir runs/n02_rc_thermal --episodes-per-seed 60 --authorize-synthetic-baseline
```

Ten seeds × 60 episodes = 600 synthetic episodes, each 600 seconds at 1-second sampling. One-node RC parameters: C=500 J/K, R=1.5 K/W, fan conductance coefficient 0.75. Degradation classes: healthy, increased thermal resistance, reduced fan efficiency, airflow obstruction. Temperature sensor bias/stale episodes are excluded as UNKNOWN.

## Diagnostic results (not canonical paper results)

- RC residual observer (1.0°C residual for five consecutive samples): sensitivity 72.53% (95% seed-level interval 67.39–77.66%), specificity 100%, mean detection delay 407.27 s (interval 397.74–416.79 s).
- Fixed 70°C threshold baseline: sensitivity 0%, specificity 100%.
- Fixed-high fan: 2.000 Wh mean fan energy; 53.98°C mean maximum temperature (95% interval 53.50–54.47°C).
- Thermostat fan: 0.1475 Wh (interval 0.1369–0.1581); 57.35°C mean maximum temperature (interval 56.91–57.79°C).
- PI energy-control: 0.0266 Wh (interval 0.0229–0.0303); 59.40°C mean maximum temperature (interval 58.95–59.84°C).
- No simulated episode exceeded the 75°C thermal limit. Sensor-fault episodes are excluded from the degradation detector as UNKNOWN.
- Raw machine-readable report SHA-256: `d12d92e4b2159544843a279f1671c91963b1a82447c8d9a4745a601dd8a0b4ea`.

The observer misses 27.47% of degraded episodes and detects them late. Sensor faults are not diagnosed. The apparent energy reduction is model-dependent and not validated against a real enclosure, battery, fan, heatsink or thermal chamber.

## Boundary

This prototype does not change the canonical N02 registry status, does not establish novelty, and must not be cited as accepted N02 manuscript results without a separate founder-approved scope/governance change and independent validation.
