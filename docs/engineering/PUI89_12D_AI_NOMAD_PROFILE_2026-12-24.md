# PUI89 12D Engineering Profile — AI NOMAD

**Research topics:** N01, N02  
**Status:** DOCUMENTED / PROPOSED. No luggage prototype, cooling performance or physical validation is claimed.

## Product engineering intent

Develop the existing compact four-wheel luggage/mobile assistant. AI NOMAD is not a quadruped, bodyguard or a new “AI NOMAD 2027” product. Its research scope includes handling-event reconstruction (N01) and thermal-model residual-based cooling degradation detection with energy-aware control (N02).

## 12D application

| Dimension | Application and required evidence |
|---|---|
| D1 Geometry | Case dimensions, wheelbase, centre of mass, payload envelope, clearances and thermal-node locations |
| D2 Technical definition | Case/wheel/handle interfaces, sensor mounting, wiring and thermal measurement drawings |
| D3 3D | Parametric case, wheel, handle, internal packaging, electronics and airflow-path CAD |
| D4 Time & motion | Lift/tilt/roll/set-down/impact sequences; workload, cooling and fan-control timelines |
| D5 Mechanics | Rigid-body handling dynamics, wheel/contact loads, impact impulse and structural robustness |
| D6 Materials/thermal/fluids | Enclosure heat transfer, thermal resistance/capacitance, airflow, fan degradation and ambient envelope |
| D7 Electrical systems | Battery, BMS, compute, fan, temperature sensors, current/power sensing and interfaces |
| D8 AI/robotics | N01 event reconstruction; N02 residual-based fault detection and bounded energy-aware control |
| D9 Environment/human | Ambient temperature, humidity, travel handling, dust, ventilation blockage and user interaction |
| D10 Manufacturing | Case materials, wheel/handle assembly, PCB, thermal interfaces, BOM and inspection |
| D11 Safety/security | Thermal limits, battery/fire hazards, fan failure, sensor faults, cybersecurity and safe degraded mode |
| D12 Lifecycle | Battery replacement, fan/filter service, thermal-interface aging, firmware, repair and end-of-life |

## Free-source candidate stack

FreeCAD for enclosure/mechanical CAD; Blender for packaging/visualization; Project Chrono or MuJoCo for rigid-body handling studies; KiCad for PCB; OpenFOAM for airflow/thermal CFD when a defined question warrants it; local Python for a transparent lumped thermal RC network, fault injection and metrics.

## Research and verification boundaries

- N01 GT: rigid-body pose/velocity/acceleration, contact events/impulses, sensor transforms and deterministic event rules. Impact exposure is not proof of damage.
- N02 GT: deterministic thermal-network state, known heat inputs, boundary conditions, declared fan/airflow assumptions and injected cooling faults. Residuals and AI predictions are not GT.
- N02 remains PROPOSED / DOCUMENTED and NOVELTY HOLD. Adjacent prior art in thermal observers, RC models, residual-based fault diagnosis, fan/airflow monitoring and energy-aware cooling must be reviewed claim by claim. Reject or redesign if novelty cannot be defended.
- No cooling-safety or energy-saving claim before instrumented hardware tests using independent calibrated temperature, fan RPM/current and power measurements.

## First implementation tranche

1. Lock enclosure geometry, thermal-node schema, units and sensor locations.
2. Build a deterministic multi-node thermal RC baseline with declared parameters.
3. Inject fan degradation/failure, airflow blockage, thermal-interface degradation, sensor drift/dropout and workload transients.
4. Compare fixed thresholds, model residuals and EWMA/CUSUM baselines.
5. Measure fault PR-AUC/F1, detection delay, false alarms, thermal-limit violations and energy per task.
6. Only then design a low-risk instrumented thermal demonstrator and hazard review.

## Evidence status

CAD, CFD/thermal simulation, hardware cooling tests, energy measurements, training, novelty clearance and factory handoff: **NOT YET VERIFIED**.
