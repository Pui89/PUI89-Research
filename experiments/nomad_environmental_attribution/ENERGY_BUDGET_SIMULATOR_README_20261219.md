# AI NOMAD Energy Budget Simulator — 2026-12-19

**Status:** SOFTWARE SIMULATOR IMPLEMENTED; local tests passed.  
**Evidence class:** SIMULATED ONLY. Default load values and schedule are illustrative assumptions, not measured component specifications.  
**Hardware / firmware / battery:** NOT IMPLEMENTED / NOT SELECTED.  
**Physical runtime, charging and safety:** NOT TESTED.

## Purpose

Compare a simple always-on sensing/inference baseline with an adaptive, event-driven policy. Estimate daily subsystem energy, theoretical autonomy from an assumed pack, and nominal pack energy required for a target autonomy and design margin.

The model separates controller, indicator, sensors, AI inference and fan energy. It accepts a user-editable JSON workload and load profile. It writes JSON and CSV outputs.

## Run locally (Python 3, standard library only)

From this directory:

```bash
python -m unittest -v
python energy_budget_simulator.py
python energy_budget_simulator.py --config energy_budget_config.example.json --output results.json
```

The last command writes `results.json` and `results.csv`. Edit the JSON configuration to replace assumptions with component-datasheet values or later bench measurements; label the evidence source for every replacement.

## Illustrative default run

With the included assumed profile, the local run produced:

| Metric | Always-on baseline | Adaptive event-driven |
|---|---:|---:|
| Daily energy | 21.176667 Wh | 1.957667 Wh |
| Assumed 60 Wh pack autonomy | 2.039981 days | 22.067083 days |

The simulated reduction is 90.7555%. These values are outputs of the illustrative assumptions, not product performance. The very large difference is driven mainly by the assumed 0.8 W continuous AI load in the baseline versus event-only inference in the adaptive policy. Replace that assumption with measured inference power before using the comparison for design decisions.

**Important:** the simulator's autonomy calculation is an arithmetic estimate using nominal capacity × usable fraction × conversion efficiency. It does not model battery discharge curves, temperature, ageing, cell imbalance, BMS cutoff behavior, charging taper, peak current, transient loads or safety certification. It must not be used to select or approve a real battery pack.

## Test coverage

- 24-hour workload profile check.
- Adaptive policy energy lower than always-on under the default assumptions.
- Fan energy increases with fan operating time.
- Rejects event durations exceeding their schedule segment.
- Outputs are explicitly marked as simulated, not measured.

## Next evidence required

1. Select candidate sensors, processor, display/indicator, fan, regulators, charger and battery only after component and safety review.
2. Measure rail voltage/current in standby, monitor, event, inference and fan states with appropriate instruments.
3. Replace assumed loads with measured values, recording instrument, firmware, sampling interval, ambient conditions and component identifiers.
4. Validate adaptive event detection against a predeclared missed-event criterion; energy savings cannot justify missing critical safety events.
5. Conduct pack/BMS/charger and thermal safety tests separately. Simulation cannot pass physical tests.

No battery capacity, runtime, charging time, or product safety claim is approved by this simulator.
