# PUI89 LoRaWAN / Telemetry Integration — Free-First Design

## Decision
Use a staged, zero-cost-first implementation. The Python simulator is a research harness for telemetry quality and network-fault scenarios. It is not a LoRaWAN protocol stack.

## Data path
Sensor/device (future hardware) → LoRaWAN gateway/network server (future optional integration) → application payload decoder → schema/range/timestamp validation → local SQLite or CSV storage → Shared AI Core sensor-fusion/anomaly inputs.

## Product mapping
| Product | Candidate telemetry |
|---|---|
| Coconut Harvest AI | microclimate, battery, machine state |
| PUI89 Sentinel | IMU summary, battery, terrain-risk summary |
| AI HOME | environment and privacy-preserving occupancy summary |
| AI NOMAD | wheel/IMU summary, battery, mobility-risk summary |
| PUI89 AI Global SUV | roadside hazard/weather summary |
| AI Step-Through Scooter | water-level/rainfall and vehicle-status summary |

LoRaWAN is optional telemetry, not a required subsystem for every product. Do not send raw video, images, or LiDAR point clouds over LoRaWAN.

## Safety and privacy
- Safety-critical motion, braking, balance, and actuator control must remain local and independent of network availability.
- Reject stale, malformed, duplicate, unauthenticated, or out-of-order data according to explicit application policy.
- Do not transmit identity, face images, PINs, or unnecessary personal data.
- Network loss must not disable local safety behavior.
- Do not infer that a received sensor value is physically true merely because its packet passed integrity checks.

## Free-first stack (subject to per-version license/security review)
- Python standard library for simulation (zero package dependencies).
- SQLite for local structured storage when needed.
- pytest is optional; built-in unittest is sufficient for zero-install tests.
- ChirpStack may be evaluated later for a real LoRaWAN network-server integration; it is not required for the simulator.
- Grafana/ONNX Runtime are not dependencies of this telemetry simulator and should only be added when a concrete requirement justifies them.

## Evidence labels
- DOCUMENTED — PROPOSED: architecture and scenarios are documented.
- IMPLEMENTED: code is committed to a development branch.
- TESTED: only after tests are actually run and logs are retained.
- VALIDATED: only after independent validation with appropriate references/hardware.
