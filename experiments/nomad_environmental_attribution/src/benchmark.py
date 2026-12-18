#!/usr/bin/env python3
"""Deterministic toy benchmark for motion/environment/sensor-fault attribution.

Synthetic-only. The equations are explicit assumptions, not calibrated sensor physics.
Ground truth is generated from latent scenario state and kept out of baseline features.
"""
from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path
from typing import Dict, Iterable, List

CLASSES = ("NORMAL", "ENVIRONMENT_CHANGE", "MOTION_ARTIFACT", "SENSOR_FAULT", "UNKNOWN")


def _noise(rng: random.Random, scale: float) -> float:
    return rng.uniform(-scale, scale)


def generate(samples: int, seed: int = 89) -> Iterable[Dict[str, object]]:
    if samples < 1:
        raise ValueError("samples must be >= 1")
    rng = random.Random(seed)
    causes = ("NORMAL", "ENVIRONMENT_CHANGE", "MOTION_ARTIFACT", "SENSOR_FAULT", "UNKNOWN")
    for i in range(samples):
        cause = causes[i % len(causes)]
        motion = rng.uniform(0.0, 1.0)
        env_strength = rng.uniform(0.0, 1.0)
        # Two hypothetical channels with different exposure/response.
        # The coefficients are deliberately simple and must not be treated as real sensor specs.
        env_a = env_strength if cause == "ENVIRONMENT_CHANGE" else 0.0
        env_b = env_strength * 0.82 if cause == "ENVIRONMENT_CHANGE" else 0.0
        motion_artifact = motion * rng.uniform(0.55, 1.0) if cause == "MOTION_ARTIFACT" else 0.0
        fault_bias = rng.choice((-1.0, 1.0)) * rng.uniform(0.55, 1.0) if cause == "SENSOR_FAULT" else 0.0

        gas_a = env_a + motion_artifact + fault_bias + _noise(rng, 0.06)
        gas_b = env_b + (motion_artifact * 0.08) + _noise(rng, 0.06)
        temp_delta = (env_strength * 0.35 if cause == "ENVIRONMENT_CHANGE" else 0.0) + _noise(rng, 0.025)
        pressure_delta = (env_strength * 0.25 if cause == "ENVIRONMENT_CHANGE" else 0.0) + _noise(rng, 0.025)
        missing = cause == "UNKNOWN" or (cause == "SENSOR_FAULT" and rng.random() < 0.25)

        # Ground truth comes from the known scenario cause, not a model prediction.
        gt = cause
        if cause == "UNKNOWN":
            gt = "UNKNOWN"

        yield {
            "sample_id": f"s{i:06d}",
            "motion_rms": round(motion, 6),
            "gas_channel_a_delta": round(gas_a, 6),
            "gas_channel_b_delta": round(gas_b, 6),
            "temperature_delta": round(temp_delta, 6),
            "pressure_delta": round(pressure_delta, 6),
            "channel_missing": bool(missing),
            "gt_class": gt,
            # Audit-only latent fields. Evaluator strips them before prediction.
            "scenario_id": f"episode-{i // 20:05d}",
            "fault_injected": cause == "SENSOR_FAULT",
            "environment_event": cause == "ENVIRONMENT_CHANGE",
            "generator_seed": seed,
            "generator_version": "toy-0.1.0",
        }


def write_jsonl(records: Iterable[Dict[str, object]], output: Path) -> int:
    output.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with output.open("w", encoding="utf-8") as handle:
        for record in records:
            handle.write(json.dumps(record, sort_keys=True) + "\n")
            count += 1
    return count


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=89)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    count = write_jsonl(generate(args.samples, args.seed), args.out)
    print(json.dumps({"written": count, "seed": args.seed, "output": str(args.out),
                      "generator_version": "toy-0.1.0"}, sort_keys=True))


if __name__ == "__main__":
    main()
