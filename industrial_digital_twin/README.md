# PUI89 Synthetic Industrial Digital Twin Demo

**Purpose:** local-only synthetic rice-mill-style demonstration scaffold. It is not connected to a real mill, PLC, motor or safety system; it is not production SCADA.

## Components
- Blender scene generator: simplified 3D rice-mill layout with explicit DEMO labels.
- Python simulator: deterministic synthetic vibration, temperature, current, throughput and energy signals.
- Transparent rolling median/MAD anomaly baseline using past samples only. This is not a trained or validated AI model.
- Optional local MQTT broker and Grafana container.
- NDJSON simulation works without Docker, MQTT, cloud, API keys or third-party Python packages.

## Run simulation without Docker
From repository root:
    
    py industrial_digital_twin/simulate_factory.py --count 120 --out industrial_digital_twin/data/synthetic_telemetry.ndjson

Inspect the NDJSON output. Known synthetic faults are injected at fixed sample indices. No control commands are generated.

## Generate the 3D scene
Install Blender, then from repository root:

    blender --background --python industrial_digital_twin/blender/create_rice_mill_twin.py

The script saves a labelled .blend scene and render output path in Blender's working directory. Blender execution has not yet been verified in this repository environment.

## Optional MQTT and Grafana
Requires Docker Desktop or Docker Engine; optional and not required for file-based simulation.

    cd industrial_digital_twin
    docker compose up -d
    cd ..
    py industrial_digital_twin/simulate_factory.py --count 120 --mqtt

Grafana: http://127.0.0.1:3000 (admin / change-this-grafana-password)
InfluxDB: http://127.0.0.1:8086 (pui89 / change-this-influx-password)
MQTT: 127.0.0.1:1883
Change all demo credentials and tokens before running; keep the services bound to loopback.
Topic: pui89/sim/rice-mill/motor-01/telemetry

Telegraf subscribes to MQTT and writes telemetry to InfluxDB; Grafana provisions a dashboard for vibration, temperature, current and energy. This stack is a synthetic local demo only. The containers and dashboard have not yet been executed or runtime-verified.

## Tests

    py -m unittest discover -s industrial_digital_twin/tests -v

## Safety and evidence
- Synthetic data only; no real factory data.
- AI output is advisory and has no control authority.
- No PLC writes, actuator commands, remote access or internet-facing ports.
- Anonymous MQTT is only for this isolated loopback demo; never reuse in a real plant.
- Synthetic ground truth is the simulator's injected-fault flag and deterministic generator state; no human labels or pseudo-labels.
- Runtime execution, Blender rendering, Docker startup, MQTT delivery, Grafana visualization and physical validation remain NOT YET VERIFIED until evidenced on a test machine.
