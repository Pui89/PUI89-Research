"""Deterministic temporal synthetic episodes for event-onset evaluation.

All values are toy assumptions. Latent labels are audit-only and must not be
used by sampling policies or event detectors.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path


def generate_episodes(episodes: int = 100, steps: int = 120, seed: int = 89):
    if episodes < 1 or steps < 20:
        raise ValueError("episodes must be >= 1 and steps must be >= 20")
    rng = random.Random(seed)
    for episode_index in range(episodes):
        event_present = rng.random() < 0.7
        onset = rng.randint(20, max(20, steps - 25)) if event_present else None
        duration = rng.randint(10, min(25, steps - onset)) if event_present else 0
        offset = onset + duration if event_present else None
        motion_start = rng.randint(5, max(5, steps - 15))
        motion_end = min(steps, motion_start + rng.randint(5, 15))
        fault = rng.random() < 0.15
        missing_episode = rng.random() < 0.05
        for t in range(steps):
            motion = (0.78 + rng.uniform(-0.08, 0.08)
                      if motion_start <= t < motion_end else rng.uniform(0.02, 0.22))
            active = bool(event_present and onset <= t < offset)
            env_signal = rng.uniform(0.65, 0.95) if active else 0.0
            motion_artifact = motion * rng.uniform(0.55, 0.95)
            a = env_signal + motion_artifact + rng.uniform(-0.04, 0.04)
            b = env_signal * 0.72 + motion_artifact * 0.08 + rng.uniform(-0.04, 0.04)
            if fault:
                a += 0.72
            missing = bool(missing_episode and t % 7 == 0)
            yield {
                "episode_id": f"episode-{episode_index:05d}",
                "step": t,
                "motion_rms": round(motion, 6),
                "channel_a_delta": round(a, 6),
                "channel_b_delta": round(b, 6),
                "channel_missing": missing,
                "gt_environment_event": active,
                "gt_event_onset_step": onset,
                "gt_event_offset_step": offset,
                "gt_sensor_fault_episode": fault,
                "seed": seed,
                "generator_version": "temporal-toy-0.1.0",
            }


def write_jsonl(rows, output: Path):
    output.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    with output.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, sort_keys=True) + "\n")
            count += 1
    return count


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--episodes", type=int, default=100)
    parser.add_argument("--steps", type=int, default=120)
    parser.add_argument("--seed", type=int, default=89)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    count = write_jsonl(generate_episodes(args.episodes, args.steps, args.seed), args.out)
    print(json.dumps({"rows": count, "episodes": args.episodes, "steps": args.steps,
                      "seed": args.seed, "generator_version": "temporal-toy-0.1.0"},
                     sort_keys=True))


if __name__ == "__main__":
    main()
