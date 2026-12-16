#!/usr/bin/env python3
"""PUI89 zero-cost telemetry/network scenario simulator.

Application-level simulation only. This is NOT a LoRaWAN PHY/MAC emulator.
No network access, third-party packages, paid services, or hardware required.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
import statistics
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

PROJECT_SCHEMAS: dict[str, dict[str, tuple[float, float]]] = {
    "Coconut Harvest AI": {
        "temperature_c": (0, 60), "humidity_pct": (0, 100),
        "battery_pct": (0, 100), "machine_status": (0, 5),
    },
    "PUI89 Sentinel": {
        "imu_accel_g": (-16, 16), "imu_gyro_dps": (-2000, 2000),
        "battery_pct": (0, 100), "terrain_risk": (0, 1),
    },
    "AI HOME": {
        "temperature_c": (-10, 60), "humidity_pct": (0, 100),
        "occupancy_count": (0, 30), "battery_pct": (0, 100),
    },
    "AI NOMAD": {
        "wheel_speed_mps": (0, 15), "imu_accel_g": (-16, 16),
        "battery_pct": (0, 100), "mobility_risk": (0, 1),
    },
    "PUI89 AI Global SUV": {
        "road_hazard": (0, 1), "rainfall_mm_h": (0, 500),
        "temperature_c": (-40, 70), "battery_pct": (0, 100),
    },
    "AI Step-Through Scooter": {
        "water_level_cm": (0, 300), "rainfall_mm_h": (0, 500),
        "vehicle_status": (0, 5), "battery_pct": (0, 100),
    },
}


@dataclass(frozen=True)
class Config:
    packets_per_project: int = 200
    packet_loss_rate: float = 0.08
    outage_rate: float = 0.03
    duplicate_rate: float = 0.02
    corruption_rate: float = 0.01
    missing_field_rate: float = 0.02
    out_of_range_rate: float = 0.01
    max_delay_seconds: float = 8.0
    stale_threshold_seconds: float = 5.0
    clock_skew_seconds: float = 1.5
    timestamp_fault_rate: float = 0.02
    packet_interval_seconds: float = 1.0
    retry_attempts: int = 1
    retry_success_rate: float = 0.50
    seed: int = 89

    def validate(self) -> None:
        if self.packets_per_project < 1:
            raise ValueError("packets_per_project must be >= 1")
        if self.retry_attempts < 0:
            raise ValueError("retry_attempts must be >= 0")
        for name in ("packet_loss_rate", "outage_rate", "duplicate_rate",
                     "corruption_rate", "missing_field_rate",
                     "out_of_range_rate", "retry_success_rate", "timestamp_fault_rate"):
            value = getattr(self, name)
            if not 0 <= value <= 1:
                raise ValueError(f"{name} must be between 0 and 1")
        for name in ("max_delay_seconds", "stale_threshold_seconds",
                     "clock_skew_seconds", "packet_interval_seconds"):
            if getattr(self, name) < 0:
                raise ValueError(f"{name} must be >= 0")


def payload_hash(payload: dict[str, Any]) -> str:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def make_payload(project: str, rng: random.Random) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for field, (low, high) in PROJECT_SCHEMAS[project].items():
        if field in {"machine_status", "vehicle_status", "occupancy_count"}:
            value: float | int = rng.randint(int(low), int(high))
        else:
            value = round(rng.uniform(low, high), 3)
        result[field] = value
    return result


def validate_payload(project: str, payload: dict[str, Any]) -> tuple[list[str], list[str]]:
    schema = PROJECT_SCHEMAS[project]
    missing = [field for field in schema if field not in payload]
    invalid = []
    for field, value in payload.items():
        if field not in schema:
            invalid.append(field)
            continue
        low, high = schema[field]
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not low <= value <= high:
            invalid.append(field)
    return missing, invalid


def simulate_project(project: str, config: Config) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    config.validate()
    rng = random.Random(config.seed + sum(ord(char) for char in project))
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    events: list[dict[str, Any]] = []
    delays: list[float] = []
    counters = {
        "sent": 0, "received": 0, "lost": 0, "retry_recovered": 0,
        "duplicates": 0, "corrupt_payloads": 0, "missing_field_packets": 0,
        "out_of_range_packets": 0, "stale_packets": 0, "outage_drops": 0,
        "invalid_timestamps": 0,
    }
    seen_sequences: set[int] = set()

    for sequence in range(config.packets_per_project):
        counters["sent"] += 1
        event_time = start + timedelta(seconds=sequence * config.packet_interval_seconds)
        if rng.random() < config.outage_rate:
            counters["outage_drops"] += 1
            delivered = False
        else:
            delivered = rng.random() >= config.packet_loss_rate

        if not delivered:
            for _ in range(config.retry_attempts):
                if rng.random() < config.retry_success_rate:
                    delivered = True
                    counters["retry_recovered"] += 1
                    break

        if not delivered:
            counters["lost"] += 1
            events.append({
                "project": project, "sequence": sequence, "event": "LOST", "out_of_order": False,
                "event_timestamp": event_time.isoformat(), "arrival_delay_seconds": "",
                "duplicate": False, "timestamp_valid": True, "payload_hash_valid": "",
                "missing_fields": "", "invalid_fields": "", "stale": "",
                "payload_json": "",
            })
            continue

        delay = round(rng.uniform(0, config.max_delay_seconds), 3)
        delays.append(delay)
        skew = rng.uniform(-config.clock_skew_seconds, config.clock_skew_seconds)
        if rng.random() < config.timestamp_fault_rate:
            skew += rng.choice((-1, 1)) * (config.clock_skew_seconds + 2.0)
        received_timestamp = event_time + timedelta(seconds=skew)
        timestamp_valid = abs(skew) <= config.clock_skew_seconds
        payload = make_payload(project, rng)

        if rng.random() < config.missing_field_rate:
            payload.pop(rng.choice(list(payload)))
        if rng.random() < config.out_of_range_rate:
            field = rng.choice(list(PROJECT_SCHEMAS[project]))
            _, high = PROJECT_SCHEMAS[project][field]
            payload[field] = round(high + max(1.0, abs(high) * 0.25), 3)

        expected_hash = payload_hash(payload)
        if rng.random() < config.corruption_rate:
            payload["__simulated_corruption__"] = True
        hash_valid = payload_hash(payload) == expected_hash

        missing, invalid = validate_payload(project, payload)
        stale = delay > config.stale_threshold_seconds
        duplicate = rng.random() < config.duplicate_rate or sequence in seen_sequences
        seen_sequences.add(sequence)

        counters["received"] += 1
        counters["duplicates"] += int(duplicate)
        counters["corrupt_payloads"] += int(not hash_valid)
        counters["missing_field_packets"] += int(bool(missing))
        counters["out_of_range_packets"] += int(bool(invalid))
        counters["stale_packets"] += int(stale)
        counters["invalid_timestamps"] += int(not timestamp_valid)

        record = {
            "project": project, "sequence": sequence, "event": "RECEIVED", "out_of_order": False,
            "event_timestamp": received_timestamp.isoformat(),
            "arrival_delay_seconds": delay, "duplicate": duplicate,
            "timestamp_valid": timestamp_valid, "payload_hash_valid": hash_valid,
            "missing_fields": ";".join(missing), "invalid_fields": ";".join(invalid),
            "stale": stale, "payload_json": json.dumps(payload, sort_keys=True),
        }
        events.append(record)
        if duplicate:
            duplicate_record = dict(record)
            duplicate_record["event"] = "DUPLICATE"
            events.append(duplicate_record)

    delivered = [event for event in events if event["event"] in {"RECEIVED", "DUPLICATE"}]
    delivered.sort(key=lambda event: (
        datetime.fromisoformat(event["event_timestamp"]).timestamp()
        + float(event["arrival_delay_seconds"])
    ))
    highest_sequence = -1
    for event in delivered:
        if event["sequence"] < highest_sequence:
            event["out_of_order"] = True
        highest_sequence = max(highest_sequence, event["sequence"])
    counters["out_of_order_events"] = sum(int(event["out_of_order"]) for event in delivered)

    sent = counters["sent"]
    summary = {
        "project": project, **counters,
        "delivery_rate_pct": round(counters["received"] / sent * 100, 2),
        "average_delay_seconds": round(statistics.mean(delays), 3) if delays else 0,
        "p95_delay_seconds": round(sorted(delays)[min(len(delays)-1, int(0.95 * len(delays)))], 3) if delays else 0,
        "evidence_status": "SIMULATED_NOT_HARDWARE_TEST",
    }
    return events, summary


def run(config: Config, output_prefix: str) -> dict[str, Any]:
    all_events: list[dict[str, Any]] = []
    summaries = []
    for project in PROJECT_SCHEMAS:
        events, summary = simulate_project(project, config)
        all_events.extend(events)
        summaries.append(summary)

    prefix = Path(output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    packet_path = prefix.with_name(prefix.name + "_packets.csv")
    summary_path = prefix.with_name(prefix.name + "_summary.csv")
    json_path = prefix.with_name(prefix.name + "_summary.json")

    with packet_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(all_events[0]))
        writer.writeheader()
        writer.writerows(all_events)
    with summary_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)
    report = {
        "simulator": "PUI89 Telemetry Network Scenario Simulator",
        "version": "3.0.0",
        "configuration": asdict(config),
        "summaries": summaries,
        "evidence_status": "SIMULATED_NOT_HARDWARE_TEST",
        "limitations": [
            "Not a LoRaWAN PHY/MAC or RF propagation simulator.",
            "Does not model regional channel plans, spreading factors, airtime, duty cycle, collisions, gateways, joins, or LoRaWAN cryptography.",
            "No physical sensor, battery, safety, or product performance has been validated.",
        ],
    }
    json_path.write_text(json.dumps(report, indent=2), encoding="utf-8")
    return {"packets_csv": str(packet_path), "summary_csv": str(summary_path),
            "summary_json": str(json_path), "summaries": summaries}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packets", type=int, default=200)
    parser.add_argument("--seed", type=int, default=89)
    parser.add_argument("--loss", type=float, default=0.08)
    parser.add_argument("--outage", type=float, default=0.03)
    parser.add_argument("--duplicate", type=float, default=0.02)
    parser.add_argument("--corruption", type=float, default=0.01)
    parser.add_argument("--missing", type=float, default=0.02)
    parser.add_argument("--out-of-range", type=float, default=0.01)
    parser.add_argument("--max-delay", type=float, default=8.0)
    parser.add_argument("--stale-after", type=float, default=5.0)
    parser.add_argument("--clock-skew", type=float, default=1.5)
    parser.add_argument("--timestamp-fault", type=float, default=0.02)
    parser.add_argument("--retries", type=int, default=1)
    parser.add_argument("--retry-success", type=float, default=0.50)
    parser.add_argument("--output", default="reports/pui89_lorawan_v3")
    args = parser.parse_args()
    config = Config(
        packets_per_project=args.packets, packet_loss_rate=args.loss,
        outage_rate=args.outage, duplicate_rate=args.duplicate,
        corruption_rate=args.corruption, missing_field_rate=args.missing,
        out_of_range_rate=args.out_of_range, max_delay_seconds=args.max_delay,
        stale_threshold_seconds=args.stale_after, clock_skew_seconds=args.clock_skew,
        retry_attempts=args.retries, retry_success_rate=args.retry_success,
        timestamp_fault_rate=args.timestamp_fault, seed=args.seed,
    )
    result = run(config, args.output)
    for row in result["summaries"]:
        print(f"{row['project']}: delivery={row['delivery_rate_pct']}%, "
              f"lost={row['lost']}, stale={row['stale_packets']}, "
              f"missing={row['missing_field_packets']}, invalid={row['out_of_range_packets']}, "
              f"out_of_order={row['out_of_order_events']}")
    print("Reports written:", result["packets_csv"], result["summary_csv"], result["summary_json"])
    print("Evidence status: SIMULATED_NOT_HARDWARE_TEST")


if __name__ == "__main__":
    main()
