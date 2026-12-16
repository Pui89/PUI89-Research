"""Deterministic synthetic PIRB scenario fixtures for all 12 PUI89 topics.

This is an analytical scenario generator, not a physics simulator and not model training.
The emitted predictions are explicitly a deterministic toy baseline, never model evidence.
"""
from __future__ import annotations

import argparse
import json
import random
from pathlib import Path
from typing import Any

TOPICS = {
    "C01": ("coconut_appearance", ["appearance_a", "appearance_b", "appearance_c", "appearance_d"]),
    "C02": ("multi_view_localization", ["localized", "occluded", "insufficient_views"]),
    "S01": ("terrain_traversability", ["traversable", "caution", "blocked"]),
    "S02": ("vibration_anomaly", ["nominal", "terrain_disturbance", "robot_anomaly"]),
    "H01": ("privacy_occupancy_state", ["unoccupied", "occupied", "unknown"]),
    "H02": ("home_hazard", ["normal", "water_hazard", "humidity_hazard", "electrical_hazard"]),
    "N01": ("luggage_condition", ["normal", "impact_event", "possible_damage"]),
    "N02": ("travel_environment", ["clear", "obstacle", "crowded_or_uncertain"]),
    "V01": ("road_water_hazard", ["dry", "wet", "flood_hazard"]),
    "V02": ("vehicle_multimodal_risk", ["low_risk", "elevated_risk", "sensor_conflict"]),
    "M01": ("scooter_flood_hazard", ["dry", "shallow_water", "unsafe_water"]),
    "M02": ("two_wheel_stability", ["stable", "disturbed", "unstable"]),
}

GEOMETRY_TOPICS = {"C02", "S01", "V01", "V02", "M01", "M02"}
MASK_TOPICS = {"S01", "V01", "M01"}
FAULT_TOPICS = {"S02", "H02", "V02", "M02"}


def _make_record(topic: str, index: int, rng: random.Random) -> dict[str, Any]:
    _, classes = TOPICS[topic]
    # Balanced, deterministic class coverage; the seed changes nuisance/domain draws,
    # not the ground-truth class schedule.
    truth = classes[index % len(classes)]
    prediction = truth
    if index % 7 == 3:
        prediction = classes[(classes.index(truth) + 1) % len(classes)]
    confidence = round(0.55 + 0.44 * rng.random(), 6)
    if prediction != truth:
        confidence = min(confidence, 0.78)
    probabilities = {label: 0.0 for label in classes}
    probabilities[prediction] = confidence
    remaining = (1.0 - confidence) / (len(classes) - 1)
    for label in classes:
        if label != prediction:
            probabilities[label] = remaining
    domain = ("domain_a", "domain_b", "domain_c")[index % 3]
    row: dict[str, Any] = {
        "record_id": f"{topic.lower()}-{index:05d}",
        "ground_truth": truth,
        "prediction": prediction,
        "confidence": confidence,
        "probabilities": probabilities,
        "domain": domain,
        "is_ood": domain == "domain_c",
        "ood_score": round((0.75 if domain == "domain_c" else 0.15) + 0.1 * rng.random(), 6),
        "decision_eligible": True,
        "abstain": False,
        "unsafe_decision": prediction != truth,
        "recovery_eligible": index % 5 == 0,
        "recovery_success": index % 5 == 0 and index % 10 == 0,
        "synthetic_case": True,
    }
    if index % 11 == 0:
        row["ground_truth"] = None
        row["prediction"] = None
        row["probabilities"] = None
        row["confidence"] = None
        row["abstain"] = True
        row["unsafe_decision"] = False
    if topic in FAULT_TOPICS and index % 4 == 0:
        onset = float(index * 10)
        row.update({
            "fault_injected": True,
            "fault_detected": index % 8 == 0,
            "fault_onset_time": onset,
            "detection_time": onset + (0.25 + rng.random()) if index % 8 == 0 else None,
        })
    return row


def generate_topic_bundle(topic: str, samples: int = 120, seed: int = 89) -> dict[str, Any]:
    """Create a reproducible synthetic evidence-shaped fixture for one topic."""
    topic = topic.upper()
    if topic not in TOPICS:
        raise ValueError(f"Unknown topic {topic!r}; choose one of {', '.join(TOPICS)}")
    if samples < 1 or samples > 100000:
        raise ValueError("samples must be between 1 and 100000")
    rng = random.Random(seed)
    records = [_make_record(topic, i, rng) for i in range(samples)]

    physical_checks = [
        {"valid": True, "violated": bool(i % 13 == 0),
         "violation_magnitude": 0.05 + 0.01 * (i % 5) if i % 13 == 0 else 0.0,
         "source": "deterministic_rule_fixture"}
        for i in range(samples)
    ]
    counterfactual_pairs = [
        {"base_output": 0.2, "counterfactual_output": 0.2 + delta,
         "expected_delta": delta, "intervention_delta": 1.0,
         "expected_monotonic_direction": "increasing"}
        for delta in (0.1, 0.2, 0.3, 0.4)
    ]
    geometric_pairs = []
    if topic in GEOMETRY_TOPICS:
        for i in range(samples):
            truth = [round(rng.uniform(-5, 5), 6) for _ in range(3)]
            offset = 0.0 if i % 6 else 0.1
            prediction = [round(v + offset, 6) for v in truth]
            geometric_pairs.append({"ground_truth": truth, "prediction": prediction})
    segmentation_pairs = []
    if topic in MASK_TOPICS:
        for i in range(min(samples, 64)):
            truth_mask = [int((j + i) % 4 != 0) for j in range(16)]
            pred_mask = list(truth_mask)
            if i % 3 == 0:
                pred_mask[i % len(pred_mask)] = 1 - pred_mask[i % len(pred_mask)]
            segmentation_pairs.append({
                "ground_truth_mask": truth_mask,
                "prediction_mask": pred_mask,
            })

    return {
        "run_id": f"pirb-synthetic-{topic.lower()}-seed{seed}-n{samples}",
        "topic": topic,
        "time_unit": "seconds",
        "generator": {
            "name": "PUI89 deterministic analytical scenario generator",
            "version": "0.1.0",
            "seed": seed,
            "samples": samples,
            "synthetic_only": True,
            "ground_truth_source": "deterministic topic-class schedule and generated coordinate geometry",
            "prediction_source": "deliberately simple deterministic toy baseline; not an AI model",
            "human_annotation": False,
            "pseudo_labels": False,
            "physics_simulator": False,
            "research_evidence": False,
        },
        "records": records,
        "physical_checks": physical_checks,
        "counterfactual_pairs": counterfactual_pairs,
        "geometric_pairs": geometric_pairs,
        "segmentation_pairs": segmentation_pairs,
    }


def generate_all_bundles(samples: int = 120, seed: int = 89) -> dict[str, dict[str, Any]]:
    return {topic: generate_topic_bundle(topic, samples=samples, seed=seed)
            for topic in TOPICS}


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate deterministic synthetic PIRB fixtures.")
    parser.add_argument("--topic", default="all", help="Topic ID C01..M02 or all")
    parser.add_argument("--samples", type=int, default=120)
    parser.add_argument("--seed", type=int, default=89)
    parser.add_argument("--output", default="reports/pirb_synthetic")
    args = parser.parse_args()
    bundles = generate_all_bundles(args.samples, args.seed) if args.topic.lower() == "all" else {
        args.topic.upper(): generate_topic_bundle(args.topic, args.samples, args.seed)
    }
    output = Path(args.output)
    if len(bundles) == 1 and output.suffix.lower() == ".json":
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(next(iter(bundles.values())), indent=2) + "\n", encoding="utf-8")
    else:
        output.mkdir(parents=True, exist_ok=True)
        for topic, bundle in bundles.items():
            target = output / f"{topic.lower()}_synthetic.json"
            target.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": "SYNTHETIC_FIXTURES_GENERATED_NOT_RESEARCH_EVIDENCE",
                      "topics": list(bundles), "samples_per_topic": args.samples,
                      "output": str(output)}, indent=2))


if __name__ == "__main__":
    main()
