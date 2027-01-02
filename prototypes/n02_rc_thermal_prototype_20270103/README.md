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

- RC residual observer: sensitivity 72.50%, specificity 100%, mean detection delay 407 s.
- Fixed 70°C threshold baseline: sensitivity 0%, specificity 100%.
- Fixed-high fan: 2.00 Wh mean fan energy; 53.98°C mean maximum temperature.
- Thermostat fan: 0.1475 Wh; 57.35°C.
- PI energy-control: 0.0266 Wh; 59.40°C.
- No simulated episode exceeded the 75°C thermal limit.

The observer misses 27.5% of degraded episodes and detects them late. Sensor faults are not diagnosed. The apparent energy reduction is model-dependent and not validated against a real enclosure, battery, fan, heatsink or thermal chamber.

## Boundary

This prototype does not change the canonical N02 registry status, does not establish novelty, and must not be cited as accepted N02 manuscript results without a separate founder-approved scope/governance change and independent validation.
