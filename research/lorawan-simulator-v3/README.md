# PUI89 Zero-Cost Telemetry Network Scenario Simulator v3.0

## Purpose
A local, deterministic-by-seed, six-product telemetry scenario simulator for PUI89 research. It tests application-level packet delivery and data-quality handling without hardware, cloud, paid APIs, or third-party Python packages.

## Six product scenarios
- Coconut Harvest AI
- PUI89 Sentinel
- AI HOME
- AI NOMAD
- PUI89 AI Global SUV
- AI Step-Through Scooter

## Included capabilities
- Packet loss, temporary outage, simplified retries
- Variable arrival delay and stale-message threshold
- Duplicate-message events
- Timestamp clock-skew and injected timestamp-fault checks
- Out-of-order arrival detection
- Missing sensor-field detection
- Out-of-range and unexpected-field detection
- Synthetic payload-integrity fault injection
- Deterministic random seed and configurable scenarios
- CSV packet/event log, CSV summary, JSON run manifest

## Requirements and cost
- Python 3.10+ recommended
- Python standard library only
- No pip install required
- Local/offline execution; no network calls
- No GPU, cloud, paid API, or hardware required

## Run on Windows PowerShell
From the repository root:
```powershell
cd research/lorawan-simulator-v3
python --version
python simulator.py --packets 200
```

Reports are written under `reports/` by default.

## Run tests
```powershell
python -m unittest discover -s tests -v
```

## Example stress scenarios
```powershell
# Severe packet loss and outage
python simulator.py --packets 1000 --loss 0.20 --outage 0.10 --max-delay 15 --stale-after 5

# Missing and out-of-range sensor values
python simulator.py --packets 500 --missing 0.10 --out-of-range 0.08 --corruption 0.05

# Retry sensitivity
python simulator.py --packets 500 --retries 3 --retry-success 0.70

# Timestamp fault injection
python simulator.py --packets 500 --timestamp-fault 0.15
```

## Important technical limits
This is an **application-level telemetry/network scenario simulator**, not a LoRaWAN radio, PHY, MAC, or protocol-conformance simulator. It does not model RF propagation, spreading factors, bandwidth, coding rate, regional channel plans, airtime, duty-cycle limits, collisions, gateway behavior, OTAA/ABP joins, LoRaWAN cryptography, or measured battery consumption. The retry behavior is a simplified scenario assumption, not a statement about LoRaWAN confirmed/unconfirmed message semantics.

All outputs must be labelled `SIMULATED_NOT_HARDWARE_TEST`. Simulation output is not ground truth for physical sensor accuracy, robot/vehicle safety, or real-world network performance.

## PUI89 policy
- No human annotation or AI pseudo-labels are generated.
- Sensor validation is deterministic range/structure checking only.
- No model prediction is treated as ground truth.
- Hardware, models, and infrastructure still require origin, security, and license review before selection.
- No installation of ChirpStack or other services is required for this simulator.
