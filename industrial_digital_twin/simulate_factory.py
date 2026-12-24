#!/usr/bin/env python3
"""Deterministic synthetic factory telemetry; MQTT is optional, NDJSON is always written."""
from __future__ import annotations
import argparse, json, math, random, socket, struct, time
from datetime import datetime, timezone
from pathlib import Path
from statistics import median

ASSET = "PUI89-SYNTHETIC-RICE-MILL-001"
COMPONENT = "MOTOR-01"

def encode_remaining_length(value: int) -> bytes:
    out = bytearray()
    while True:
        digit = value % 128
        value //= 128
        if value:
            digit |= 0x80
        out.append(digit)
        if not value:
            return bytes(out)

def mqtt_publish(host: str, port: int, topic: str, payload: bytes, timeout: float = 1.0) -> None:
    """Minimal MQTT 3.1.1 QoS 0 publisher; no credentials or TLS are configured."""
    client_id = b"pui89-synthetic-sim"
    connect_body = struct.pack("!H", 10) + b"MQTT" + bytes([4, 2]) + struct.pack("!H", 10)
    connect_body += struct.pack("!H", len(client_id)) + client_id
    packet = bytes([0x10]) + encode_remaining_length(len(connect_body)) + connect_body
    with socket.create_connection((host, port), timeout=timeout) as sock:
        sock.settimeout(timeout)
        sock.sendall(packet)
        ack = sock.recv(4)
        if len(ack) < 4 or ack[0] != 0x20 or ack[3] != 0:
            raise RuntimeError("MQTT broker rejected connection")
        topic_bytes = topic.encode()
        body = struct.pack("!H", len(topic_bytes)) + topic_bytes + payload
        sock.sendall(bytes([0x30]) + encode_remaining_length(len(body)) + body)
        sock.sendall(b"\xe0\x00")

def robust_anomaly(value: float, history: list[float], threshold: float = 4.5) -> tuple[bool, float]:
    """Median/MAD score using past samples only; returns UNKNOWN until 8 baseline points."""
    if len(history) < 8:
        return False, 0.0
    center = median(history)
    mad = median([abs(x - center) for x in history])
    scale = max(1.4826 * mad, 0.05)
    score = abs(value - center) / scale
    return score >= threshold, score

def make_record(i: int, rng: random.Random, history: list[float]) -> dict:
    t = i * 2.0
    temp = 48.0 + 0.8 * math.sin(t / 18.0) + rng.gauss(0, 0.12)
    vibration = 2.0 + 0.12 * math.sin(t / 9.0) + rng.gauss(0, 0.025)
    current = 7.5 + 0.25 * math.sin(t / 14.0) + rng.gauss(0, 0.08)
    injected = i in (35, 36, 37, 70, 71)
    if injected:
        vibration += 1.15 if i < 40 else 0.95
        current += 1.0
    anomaly, score = robust_anomaly(vibration, history)
    history.append(vibration)
    if len(history) > 60:
        del history[0]
    now = datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")
    return {
        "schema_version": "1.0", "asset_id": ASSET, "component_id": COMPONENT,
        "signal_id": "motor.vibration_rms", "value": round(vibration, 4), "unit": "mm/s",
        "data_type": "float", "event_time_utc": now, "ingestion_time_utc": now,
        "source_device_id": "SIM-MOTOR-01", "acquisition_method": "SIMULATED",
        "calibration_id": None, "calibration_status": "NOT_APPLICABLE",
        "quality_status": "VALID", "provenance_ref": "synthetic://pui89/rice-mill/motor-01",
        "sequence_number": i, "integrity_sha256": None,
        "simulation": {"temperature_c": round(temp, 3), "current_a": round(current, 3),
                       "production_tph": round(4.2 + 0.2 * math.sin(t / 20), 3),
                       "energy_kwh_per_tonne": round(22.0 + 0.7 * math.sin(t / 16), 3),
                       "injected_fault": injected},
        "ai_advisory": {"status": "ANOMALY_CANDIDATE" if anomaly else
                        ("BASELINE_WARMUP" if i < 8 else "NORMAL"),
                        "robust_z_score": round(score, 3),
                        "method": "rolling_median_mad_past_samples_only",
                        "threshold": 4.5, "control_authority": "NONE_ADVISORY_ONLY"}
    }

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=120)
    parser.add_argument("--interval", type=float, default=0.0)
    parser.add_argument("--out", default="data/synthetic_telemetry.ndjson")
    parser.add_argument("--mqtt-host", default="127.0.0.1")
    parser.add_argument("--mqtt-port", type=int, default=1883)
    parser.add_argument("--mqtt", action="store_true")
    parser.add_argument("--seed", type=int, default=8901)
    args = parser.parse_args()
    if args.count < 1 or args.interval < 0:
        parser.error("--count must be >= 1 and --interval must be >= 0")
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    rng, history = random.Random(args.seed), []
    with out.open("w", encoding="utf-8") as stream:
        for i in range(args.count):
            record = make_record(i, rng, history)
            line = json.dumps(record, ensure_ascii=False, sort_keys=True)
            stream.write(line + "\n")
            if args.mqtt:
                mqtt_publish(args.mqtt_host, args.mqtt_port,
                             "pui89/sim/rice-mill/motor-01/telemetry", line.encode())
            if args.interval:
                time.sleep(args.interval)
    print(f"Wrote {args.count} synthetic records to {out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
