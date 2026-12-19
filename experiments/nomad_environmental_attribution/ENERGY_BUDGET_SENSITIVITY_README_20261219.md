# AI NOMAD Energy Budget Simulator — Sensitivity Extension — 2026-12-19

**Status:** ADD-ON IMPLEMENTED; local unit tests passed.
**Evidence class:** SIMULATED ONLY. This extension perturbs assumed values; it does not create measured uncertainty bounds.
**Hardware / firmware / battery:** NOT IMPLEMENTED / NOT SELECTED.
**Physical runtime, charging and safety:** NOT TESTED.

## Purpose

The original simulator compares always-on and adaptive/event-driven energy use. This add-on tests how five influential assumptions change the adaptive-policy estimate:

- AI event inference power (W)
- Fan power (W)
- Sensor monitor power (W)
- Handling-event count per day
- Fan operating minutes per day

Each parameter is varied independently at 0.5×, 1× and 2× while other assumptions remain fixed. It writes JSON and CSV scenario reports.

## Run

From this directory, with Python 3:

```bash
python -m unittest -v
python energy_budget_sensitivity.py
python energy_budget_sensitivity.py --config energy_budget_config.example.json --output sensitivity.json
```

The last command writes `sensitivity.json` and `sensitivity.csv`. The script uses only the Python standard library and imports the original `energy_budget_simulator.py`.

## Default illustrative result

| Assumption varied | 0.5× energy (Wh/day) | 1× energy (Wh/day) | 2× energy (Wh/day) |
|---|---:|---:|---:|
| AI event power | 1.877667 | 1.957667 | 2.117667 |
| Fan power | 1.749333 | 1.957667 | 2.374333 |
| Sensor monitor power | 1.760167 | 1.957667 | 2.352667 |
| Handling-event count | 1.875167 | 1.957667 | 2.122667 |
| Fan operating minutes | 1.749333 | 1.957667 | 2.374333 |

These are deterministic outputs from the example assumptions. They are not confidence intervals, empirical uncertainty ranges, component specifications, or product performance. The 1× row is the original illustrative profile.

## Test coverage

- Five parameters × three multipliers produce 15 cases.
- The 1× cases reproduce the original adaptive estimate.
- Increasing fan power increases modeled energy.
- Every result is explicitly labeled as a simulated assumption.

## Evidence boundary and next step

The analysis identifies which assumptions most influence the arithmetic model. It does not validate that any component draws the assumed power or that an event-driven policy will reliably detect handling or thermal events. Before design decisions, replace assumptions with sourced datasheet values and then bench measurements, retaining source, component identifier, voltage, operating state, instrument, ambient conditions and timestamp. Critical-event detection and battery/BMS/thermal safety require separate validation.

No battery capacity, runtime, charging time, or product safety claim is approved by this extension.
