# PIRB Failure, Fault Injection, Recovery and Abstention
**Version 0.1 | Proposed**

## Failure taxonomy
Record perception errors; physical-model/geometry violations; temporal faults (stale, delayed, reordered data); sensor faults (dropout, drift, bias, saturation, stuck-at, noise, calibration); fusion conflicts; OOD/domain shift; decision failures (false-safe, unsupported certainty, failure to abstain); and runtime failures (timeout, memory exhaustion, invalid output, corrupt artifact).

## Fault-injection design
Inject one fault at a time for attribution, then selected combinations. Record onset, duration, severity, modality, parameters, expected detectability and recovery eligibility. Include nominal control episodes. Never silently replace missing data with plausible values.

## Abstention contract
Each topic defines supported conditions, insufficient-evidence and OOD conditions, invalid-input conditions, output/reason codes and escalation behaviour. Suggested common states: SUPPORTED, INSUFFICIENT_EVIDENCE, OUT_OF_DISTRIBUTION, SENSOR_FAULT and UNKNOWN. Topic-specific states may be added without changing these meanings.

## Recovery evaluation
Recovery applies only when an explicit recovery mechanism exists in simulation. Predefine initial state, injected fault, allowed policy, target state, timeout and success criteria. Report all eligible trials and failures. Without a recovery mechanism, mark NOT APPLICABLE, not PASS. Simulation does not authorize hardware action. Physical recovery tests require separate hazard analysis, emergency stop/interlocks, controlled environment and independent approval.

## Mandatory reporting
Report critical traces, false-safe/unsafe-decision rates, missed events, false alarms, abstention coverage, selective risk, fault detection delay, recovery outcomes, OOD false acceptance, subgroup/domain results and unresolved limitations. Retain failed runs; corrections create new versioned runs.
