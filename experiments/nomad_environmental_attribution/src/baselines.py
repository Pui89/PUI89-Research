"""Transparent, non-trained baselines for the synthetic attribution benchmark."""
from __future__ import annotations


def b0_raw_threshold(row):
    """Channel-A-only anomaly rule; no motion or redundancy."""
    if row["channel_missing"]:
        return "UNKNOWN"
    return "ENVIRONMENT_CHANGE" if abs(float(row["gas_channel_a_delta"])) >= 0.35 else "NORMAL"


def b1_paired_channel(row):
    """Paired-channel rule; deliberately ignores motion."""
    if row["channel_missing"]:
        return "UNKNOWN"
    a, b = float(row["gas_channel_a_delta"]), float(row["gas_channel_b_delta"])
    if abs(a - b) > 0.55:
        return "SENSOR_FAULT"
    if abs(a) > 0.35 and abs(b) > 0.25:
        return "ENVIRONMENT_CHANGE"
    if abs(a) < 0.25 and abs(b) < 0.25:
        return "NORMAL"
    return "UNKNOWN"


def b2_motion_conditioned(row):
    """Paired channels plus motion-conditioned artifact rule; no explicit abstention."""
    if row["channel_missing"]:
        return "UNKNOWN"
    a, b = float(row["gas_channel_a_delta"]), float(row["gas_channel_b_delta"])
    motion = float(row["motion_rms"])
    if abs(a) > 0.45 and motion > 0.55 and abs(b) < 0.30:
        return "MOTION_ARTIFACT"
    if abs(a) > 0.35 and abs(b) > 0.25:
        return "ENVIRONMENT_CHANGE"
    if abs(a) < 0.25 and abs(b) < 0.25:
        return "NORMAL"
    return "UNKNOWN"


def b3_fault_aware(row):
    """Current transparent rule with fault-aware abstention."""
    from evaluate import predict
    return predict(row)


BASELINES = {
    "B0_raw_threshold": b0_raw_threshold,
    "B1_paired_channel": b1_paired_channel,
    "B2_motion_conditioned": b2_motion_conditioned,
    "B3_fault_aware": b3_fault_aware,
}
