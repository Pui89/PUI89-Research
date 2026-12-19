# AI NOMAD Low-Power and Rechargeable Energy Specification v1 — 2026-12-19

**Status:** DOCUMENTED / ENGINEERING REQUIREMENTS IMPLEMENTED IN RESEARCH REPOSITORY  
**Physical implementation:** NOT IMPLEMENTED  
**Bench testing:** NOT TESTED  
**Product validation:** NOT VALIDATED  
**Scope:** AI NOMAD sensing, on-device AI, indicators, thermal management fan, rechargeable battery and charging subsystem.  
**Research registry:** This product specification does not create or approve a new AI NOMAD research topic. N01 remains the sole active canonical AI NOMAD research topic unless the dated canonical registry is formally revised.

## 1. Objective

Minimize energy consumption while retaining essential monitoring and safe thermal behavior. The system shall use a rechargeable battery and shall not assume continuous high-rate sensing, continuous AI inference, or continuous fan operation.

## 2. Functional requirements

| ID | Requirement | Verification evidence |
|---|---|---|
| EN-01 | Rechargeable battery pack; chemistry and capacity selected only after load and safety analysis. | Approved cell/pack datasheet and pack-level test report. |
| EN-02 | Charging input shall use a documented, standards-compliant USB-C power path. USB-C connector presence alone must not be treated as USB Power Delivery support. | Schematic, negotiated-input test (if PD is implemented), charge-current and temperature logs. |
| EN-03 | Battery management shall provide cell/pack over-voltage, under-voltage, over-current, short-circuit and temperature protection appropriate to the selected chemistry and pack configuration. | BMS datasheet, protection-threshold and fault-injection records. |
| EN-04 | Default operation shall use a low-power standby state and wake on scheduled sampling or defined events. | State-transition log and measured standby current. |
| EN-05 | Sensor sampling rate shall be adaptive to event severity, uncertainty and battery state; minimum safety monitoring shall remain defined. | Replayable policy tests and current/energy traces. |
| EN-06 | AI inference shall be event-triggered or duty-cycled; use a compact on-device model where feasible. No cloud inference is required for core operation. | Runtime profile, inference latency and energy-per-inference measurements. |
| EN-07 | Fan shall remain off below its validated activation condition and use controlled speed only when required. | Temperature/fan-state trace and energy measurement. |
| EN-08 | Low-battery mode shall reduce non-essential sampling, display activity and inference frequency in a defined priority order. It shall not silently disable essential thermal/electrical protection. | Low-battery transition tests and priority table. |
| EN-09 | Battery state-of-charge estimate, charging state, low-battery warning and fault state shall be exposed to the user. | UI/indicator tests against instrumented pack measurements. |
| EN-10 | If battery telemetry or a required sensor is missing, stale or implausible, the affected status shall be UNKNOWN; it shall not be reported as safe. | Fault-injection tests. |
| EN-11 | Charging shall be disabled or safely limited under out-of-range pack temperature or other BMS-defined fault conditions. | Charging fault tests and thermal logs. |
| EN-12 | No solar, kinetic, wireless or other energy-harvesting feature is assumed. Such features require separate evidence of net energy benefit. | Architecture review. |

## 3. Power-state policy

1. **OFF / storage:** electronics isolated to the extent supported by the hardware; no routine sensing.
2. **STANDBY:** lowest-power wake-capable state; infrequent health checks.
3. **MONITOR:** scheduled low-rate sensing and lightweight feature extraction.
4. **EVENT:** temporarily increase sampling and run relevant inference when a trigger occurs.
5. **THERMAL RESPONSE:** operate the fan only when validated thermal thresholds and hysteresis conditions require it.
6. **LOW BATTERY:** preserve essential protection and user warning; reduce non-essential functions.
7. **FAULT / UNKNOWN:** do not claim safe status when pack telemetry, sensing or control is unreliable; enter the defined conservative response.

Transitions shall use hysteresis and minimum dwell times to avoid rapid switching. Thresholds and dwell times remain TBD until sensor accuracy, thermal limits and hardware are selected.

## 4. Energy budget method

Measure each subsystem separately and then measure the complete operating profile.

For each load i:
- Average power: P_i = V_i × I_i, measured at the relevant supply rail.
- Energy over interval t: E_i = integral(P_i dt); for discrete logs, sum(V_i × I_i × delta_t).
- Daily energy: E_day = sum of measured state-specific energy over the defined daily usage profile.
- Required usable battery energy: E_usable >= E_day × autonomy_days × design_margin.
- Nominal pack energy must additionally account for permitted depth of discharge, conversion losses, temperature derating, ageing and BMS reserve. Do not equate nominal Wh with usable Wh.

Record, at minimum:
- standby current and energy;
- sensor energy per sample and per monitoring hour;
- AI energy per inference and per event;
- indicator/display energy;
- fan energy at each tested speed and duty cycle;
- charging input power, charge duration and pack temperature;
- whole-system energy for representative travel, idle, event and thermal-response profiles.

No battery capacity, runtime, charge time or efficiency claim is approved until these measurements exist.

## 5. Test matrix and pass criteria

| Test | Procedure | Pass condition |
|---|---|---|
| T-EN-01 Standby | Instrument supply current over a fixed, documented interval. | Measured value recorded; meets a numeric budget approved after component selection. |
| T-EN-02 Sensor duty cycle | Replay quiet and event-rich traces. | Adaptive policy reduces energy versus always-on baseline without missing defined critical events. |
| T-EN-03 AI duty cycle | Compare always-on inference with event-triggered inference on identical replay data. | Lower measured energy with no unacceptable loss against predeclared task metrics. |
| T-EN-04 Fan control | Replay thermal profiles around activation/deactivation thresholds. | No unnecessary continuous fan operation; temperature remains within separately validated component limits. |
| T-EN-05 Low-battery behavior | Sweep battery state through warning and low-power thresholds. | Warning and state transitions occur as specified; essential protection remains active. |
| T-EN-06 Charging | Test supported charger/cable combinations and charging states. | Charge behavior stays within cell/pack and BMS limits; no unsupported fast-charge claim. |
| T-EN-07 Fault handling | Inject missing, stale and out-of-range battery telemetry and sensor faults. | Affected status becomes UNKNOWN or fault; no false-safe indication. |
| T-EN-08 Endurance | Run a published, repeatable workload profile from full charge to defined cutoff. | Runtime is measured and reported with workload, environment, pack age and cutoff conditions. |
| T-EN-09 Thermal safety | Test charging and operation across the pack maker's permitted temperature range. | No operation outside approved limits; protective response is logged. |

A test passes only when raw logs, instrument details, firmware/configuration identifiers, test conditions and analysis are retained. Simulation alone cannot pass a physical battery, charging, runtime or thermal-safety test.

## 6. Required design decisions before hardware selection

- Select pack chemistry and series/parallel configuration from safety, availability, mass and energy requirements.
- Define the system voltage rails and regulator efficiency using actual component datasheets.
- Select a certified or appropriately assessed pack/BMS and charger architecture; verify applicable transport and product-safety requirements before commercialization.
- Establish numeric energy budgets for each state after measuring candidate components.
- Define minimum essential monitoring and safe shutdown behavior.
- Set charging connector, input-power ceiling and charge-time target only after pack selection.
- Keep the battery physically and thermally isolated from any lining or cooling material where required by the pack and product safety assessment.

## 7. Evidence and current status

| Item | Status |
|---|---|
| Low-power architecture and requirements | DOCUMENTED |
| Rechargeable battery requirement | DOCUMENTED |
| USB-C charging requirement | DOCUMENTED; protocol/power level NOT SELECTED |
| Battery chemistry and capacity | NOT SELECTED |
| BMS / charger components | NOT SELECTED |
| Firmware power-state controller | NOT IMPLEMENTED |
| Energy measurements | NOT TESTED |
| Charging and protection tests | NOT TESTED |
| Runtime claim | NOT VERIFIED |
| Product safety / certification | NOT ASSESSED |

## 8. Zero-cost next action

Implement a deterministic software energy-budget simulator using configurable, explicitly labelled assumed loads and event traces. Use it only to compare policies and identify measurement priorities. Mark all outputs SIMULATED, never measured; do not use simulation to claim battery runtime, charging safety, hardware performance or product validation.

## 9. Decision

**Requirements implementation:** COMPLETE IN THIS DOCUMENT.  
**Hardware/firmware implementation:** NOT STARTED.  
**Physical verification:** NOT TESTED.  
**Approval for product release:** NOT APPROVED.
