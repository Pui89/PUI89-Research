"""Deterministic S02 vibration-source attribution pilot.

Synthetic signal decomposition only. This is not a validated quadruped dynamics
simulator, calibrated sensor model, or physical robot validation.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
from typing import Any

SAMPLE_RATE_HZ = 100
SAMPLE_COUNT = 256
ROBOT_FAULTS = ("none", "actuator_imbalance", "joint_friction_increase")
TERRAIN_TYPES = ("flat", "rough", "step")
SENSOR_FAULTS = ("none", "bias", "drift", "dropout", "saturation")


def generate_s02_episode(
    seed: int = 8901,
    episode_index: int = 0,
    *,
    robot_fault: str | None = None,
    terrain_type: str | None = None,
    sensor_fault: str = "none",
    sample_rate_hz: int = SAMPLE_RATE_HZ,
    sample_count: int = SAMPLE_COUNT,
) -> dict[str, Any]:
    """Create one deterministic counterfactual vibration episode.

    Inputs contain measured channels and gait/contact context. Ground-truth
    source components are kept separately and never copied into model inputs.
    Sensor-corrupted episodes abstain (UNKNOWN) for source attribution.
    """
    if sample_rate_hz < 20 or sample_count < 64:
        raise ValueError("sample_rate_hz must be >=20 and sample_count >=64")
    if robot_fault is not None and robot_fault not in ROBOT_FAULTS:
        raise ValueError("unsupported robot_fault")
    if terrain_type is not None and terrain_type not in TERRAIN_TYPES:
        raise ValueError("unsupported terrain_type")
    if sensor_fault not in SENSOR_FAULTS:
        raise ValueError("unsupported sensor_fault")

    rng = random.Random((int(seed) << 20) ^ int(episode_index))
    fault = robot_fault or rng.choice(ROBOT_FAULTS)
    terrain = terrain_type or rng.choice(TERRAIN_TYPES)
    gait_hz = rng.uniform(1.4, 2.4)
    gait_phase0 = rng.uniform(-math.pi, math.pi)
    gait_amp = rng.uniform(0.25, 0.55)
    terrain_amp = {"flat": 0.0, "rough": 0.45, "step": 0.85}[terrain]
    terrain_component: list[float] = []
    gait_component: list[float] = []
    robot_component: list[float] = []
    noise_component: list[float] = []
    contact_state: list[int] = []
    gait_phase: list[float] = []
    event_indices: list[int] = []

    # Terrain impulses are tied to known synthetic contact events.
    if terrain != "flat":
        n_events = 2 if terrain == "rough" else 1
        event_indices = sorted(rng.sample(range(30, sample_count - 30), n_events))
    for i in range(sample_count):
        t = i / sample_rate_hz
        phase = (2.0 * math.pi * gait_hz * t + gait_phase0) % (2.0 * math.pi)
        gait_phase.append(round(phase, 7))
        gait = gait_amp * math.sin(phase) + 0.12 * math.sin(2.0 * phase + 0.3)
        gait_component.append(gait)

        terrain_value = 0.0
        for event_index in event_indices:
            elapsed = i - event_index
            if elapsed >= 0:
                # Damped contact response; parameters are declared synthetic.
                terrain_value += terrain_amp * math.exp(-elapsed / 11.0) * math.sin(
                    2.0 * math.pi * 10.0 * elapsed / sample_rate_hz
                )
        terrain_component.append(terrain_value)
        contact_state.append(1 if any(abs(i - j) <= 2 for j in event_indices) else 0)

        if fault == "actuator_imbalance":
            robot_value = 0.22 * math.sin(2.0 * math.pi * 14.0 * t + 0.4)
        elif fault == "joint_friction_increase":
            ramp = max(0.0, (t - 0.8) / max((sample_count / sample_rate_hz) - 0.8, 0.1))
            robot_value = 0.16 * ramp * math.sin(phase + 0.9)
        else:
            robot_value = 0.0
        robot_component.append(robot_value)
        noise_component.append(rng.gauss(0.0, 0.035))

    clean = [
        gait_component[i] + terrain_component[i] + robot_component[i] + noise_component[i]
        for i in range(sample_count)
    ]
    measured: list[float | None] = list(clean)
    if sensor_fault == "bias":
        measured = [x + 0.65 for x in clean]
    elif sensor_fault == "drift":
        measured = [x + 0.7 * i / max(sample_count - 1, 1) for i, x in enumerate(clean)]
    elif sensor_fault == "dropout":
        start = sample_count // 3
        end = start + sample_count // 4
        measured[start:end] = [None] * (end - start)
    elif sensor_fault == "saturation":
        measured = [max(-0.65, min(0.65, x)) for x in clean]

    def rounded(values):
        return [None if x is None else round(float(x), 7) for x in values]

    known = sensor_fault == "none"
    latent = {
        "gait_component_mps2": rounded(gait_component),
        "terrain_component_mps2": rounded(terrain_component),
        "robot_anomaly_component_mps2": rounded(robot_component),
        "sensor_noise_component_mps2": rounded(noise_component),
        "terrain_event_indices": event_indices,
        "robot_fault_type": fault,
        "terrain_type": terrain,
        "sensor_fault_injected": sensor_fault,
    }
    value = {
        "source_classes_present": [
            name for name, component in (
                ("gait", gait_component),
                ("terrain_excitation", terrain_component),
                ("robot_anomaly", robot_component),
            ) if any(abs(x) > 1e-9 for x in component)
        ],
        "terrain_event_indices": event_indices,
        "robot_fault_type": fault,
    } if known else None

    # Counterfactual variants generated from the same seed/index must remain in
    # one split. The prior coarse family key could group unrelated episodes and
    # separate matched terrain/fault interventions across train/test.
    counterfactual_pair_id = f"S02-PAIR-{seed}-{episode_index:06d}"
    episode_family_id = counterfactual_pair_id

    record = {
        "schema_version": 1,
        "topic_code": "S02",
        "sample_id": f"S02-{seed}-{episode_index:06d}",
        "episode_family_id": episode_family_id,
        "counterfactual_pair_id": counterfactual_pair_id,
        "seed": seed,
        "generator_version": "0.1.0",
        "data_class": "SYNTHETIC",
        "sample_rate_hz": sample_rate_hz,
        "inputs": {
            "measured_base_vertical_acceleration_mps2": rounded(measured),
            "gait_phase_rad": gait_phase,
            "foot_contact_indicator": contact_state,
            "robot_fault_type_provided_to_model": False,
            "terrain_source_components_provided_to_model": False,
            "sensor_quality_indicator": "DEGRADED" if not known else "NOMINAL",
        },
        "ground_truth": {
            "target": "terrain_induced_vs_robot_originated_vibration_source_attribution",
            "value": value,
            "status": "KNOWN" if known else "UNKNOWN",
            "source": "deterministic_synthetic_gait_contact_dynamics_and_injected_fault_parameters",
            "rule": "separate gait phase component, known terrain contact response and injected robot anomaly; sensor corruption forces UNKNOWN",
            "human_annotation": False,
            "manual_correction": False,
            "pseudo_label": False,
            "ai_prediction_used_as_ground_truth": False,
            "simulator_latent_truth_audit_only": latent,
        },
    }
    return record


def generate_s02_dataset(count: int = 256, seed: int = 8901) -> dict[str, Any]:
    if not 1 <= count <= 100000:
        raise ValueError("count must be between 1 and 100000")
    records = []
    split_by_family = {}
    fault_cycle = ("none", "none", "none", "bias", "drift", "dropout", "saturation")
    for i in range(count):
        row = generate_s02_episode(seed, i, sensor_fault=fault_cycle[i % len(fault_cycle)])
        family = row["episode_family_id"]
        if family not in split_by_family:
            bucket = int(hashlib.sha256(family.encode("utf-8")).hexdigest()[:8], 16) % 100
            split_by_family[family] = "train" if bucket < 70 else ("validation" if bucket < 85 else "test")
        row["split"] = split_by_family[family]
        records.append(row)
    payload = "".join(
        json.dumps(row, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n"
        for row in records
    ).encode("utf-8")
    return {
        "topic_code": "S02",
        "record_count": count,
        "records": records,
        "sha256_jsonl": hashlib.sha256(payload).hexdigest(),
        "split_unit": "episode_family_id",
        "training_authorized": False,
        "evidence_status": "SYNTHETIC_SIGNAL_PILOT_NOT_PHYSICALLY_VALIDATED",
    }


def audit_s02_dataset(dataset: dict[str, Any]) -> dict[str, Any]:
    """Audit S02 dataset integrity and policy invariants without training a model.

    Returns checks only; PASS means structural checks passed, not scientific
    validity, simulator fidelity, rights clearance, or training authorization.
    """
    records = dataset.get("records")
    checks: dict[str, bool] = {
        "records_is_list": isinstance(records, list),
        "record_count_matches": isinstance(records, list)
        and dataset.get("record_count") == len(records),
        "training_not_authorized": dataset.get("training_authorized") is False,
        "topic_is_s02": dataset.get("topic_code") == "S02",
    }
    if not isinstance(records, list):
        records = []

    split_by_family: dict[str, str] = {}
    family_consistent = True
    schema_valid = True
    leakage_free = True
    unknown_policy_valid = True
    for row in records:
        if not isinstance(row, dict):
            schema_valid = False
            continue
        inputs = row.get("inputs")
        ground_truth = row.get("ground_truth")
        if not isinstance(inputs, dict) or not isinstance(ground_truth, dict):
            schema_valid = False
            continue
        family = row.get("episode_family_id")
        split = row.get("split")
        if not isinstance(family, str) or split not in ("train", "validation", "test"):
            schema_valid = False
        elif family in split_by_family and split_by_family[family] != split:
            family_consistent = False
        elif isinstance(family, str):
            split_by_family[family] = split
        latent = ground_truth.get("simulator_latent_truth_audit_only", {})
        if not isinstance(latent, dict):
            schema_valid = False
        else:
            forbidden = set(latent).intersection(inputs)
            if forbidden:
                leakage_free = False
        status = ground_truth.get("status")
        if status == "UNKNOWN" and ground_truth.get("value") is not None:
            unknown_policy_valid = False
        if status == "KNOWN" and ground_truth.get("value") is None:
            unknown_policy_valid = False
        if status not in ("KNOWN", "UNKNOWN"):
            unknown_policy_valid = False

    checks.update({
        "schema_valid": schema_valid,
        "family_split_consistent": family_consistent,
        "latent_truth_not_exposed_as_inputs": leakage_free,
        "unknown_policy_consistent": unknown_policy_valid,
    })
    canonical_jsonl = "".join(
        json.dumps(row, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\\n"
        for row in records
    ).encode("utf-8")
    checks["sha256_matches"] = (
        hashlib.sha256(canonical_jsonl).hexdigest() == dataset.get("sha256_jsonl")
    )
    return {
        "topic_code": "S02",
        "audit_scope": "STRUCTURAL_AND_POLICY_INVARIANTS_ONLY",
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scientific_validity_established": False,
        "training_authorized": False,
    }
