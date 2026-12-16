#!/usr/bin/env python3
"""Fail-closed, metadata-driven PUI89 Ground Truth Engine (pilot: C01/H02/N01).

This tool consumes generator/simulator state and already-created assets. It does
not generate scenes, inspect pixels, train models, approve rights, or open a
training gate. Synthetic and real records are kept in separate strata.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

PILOT_TOPICS = {"C01", "H02", "N01"}
TOPIC_PRODUCTS = {
    "C01": "coconut-harvest-ai", "H02": "ai-home", "N01": "ai-nomad",
}
SPLITS = {"train", "validation", "test"}
APPEARANCE_GROUPS = {"light_green", "dark_green", "yellow", "brown"}
HAZARD_STATES = {"SUPPORTED_HAZARD", "SUPPORTED_NO_HAZARD", "UNKNOWN"}
HANDLING_EVENTS = {"lift", "carry", "set_down", "impact", "tilt", "drop", "unknown"}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _need(mapping: dict, key: str, context: str) -> Any:
    value = mapping.get(key)
    if value is None or value == "":
        raise ValueError(f"{context}.{key} is required")
    return value


def _derive_synthetic(topic_id: str, state: dict) -> dict:
    """Only deterministic simulator/generator state may become synthetic GT."""
    if topic_id == "C01":
        group = _need(state, "appearance_group", "scene_state")
        if group not in APPEARANCE_GROUPS:
            raise ValueError("C01 appearance_group must be one of the four observable groups")
        return {"appearance_group": group, "visibility": state.get("visibility", "UNKNOWN"),
                "unknown_reason": None if state.get("visibility", "UNKNOWN") != "UNKNOWN" else "visibility_not_provided"}
    if topic_id == "H02":
        hazard = _need(state, "physical_hazard_state", "scene_state")
        sensor = _need(state, "sensor_evidence", "scene_state")
        health = _need(state, "sensor_health", "scene_state")
        if hazard not in {"hazard_present", "hazard_absent"}:
            raise ValueError("H02 physical_hazard_state must be hazard_present or hazard_absent")
        if not isinstance(sensor, dict) or not isinstance(health, dict) or not health:
            raise ValueError("H02 sensor_evidence and non-empty sensor_health objects are required")
        fresh = all(v == "healthy_fresh" for v in health.values())
        allowed_evidence = {"hazard_present", "hazard_absent"}
        if not sensor or any(v not in allowed_evidence for v in sensor.values()):
            raise ValueError("H02 sensor_evidence values must be hazard_present or hazard_absent")
        evidence_states = set(sensor.values())
        simulator_state = "hazard_present" if hazard == "hazard_present" else "hazard_absent"
        conflict = len(evidence_states) > 1 or simulator_state not in evidence_states
        sufficient = fresh and not conflict
        result = ("SUPPORTED_HAZARD" if hazard == "hazard_present" else "SUPPORTED_NO_HAZARD") if sufficient else "UNKNOWN"
        return {"hazard_evidence_state": result,
                "sensor_faults": sorted(k for k, v in health.items() if v != "healthy_fresh"),
                "conflict_state": "CONFLICT" if conflict else "NO_CONFLICT",
                "unknown_reason": None if result != "UNKNOWN" else ("conflicting_sensor_or_simulator_evidence" if conflict else "sensor_fault_or_stale_evidence")}
    if topic_id == "N01":
        events = _need(state, "contact_events", "scene_state")
        if not isinstance(events, list):
            raise ValueError("N01 contact_events must be a list")
        normalized = []
        for event in events:
            if not isinstance(event, dict):
                raise ValueError("N01 each contact event must be an object")
            event_type = _need(event, "event_type", "contact_event")
            timestamp = _need(event, "timestamp_s", "contact_event")
            impulse = _need(event, "impulse_ns", "contact_event")
            if event_type not in HANDLING_EVENTS or event_type == "unknown":
                raise ValueError("N01 event_type must be a supported deterministic simulator event")
            if not isinstance(timestamp, (int, float)) or timestamp < 0:
                raise ValueError("N01 timestamp_s must be a non-negative number")
            if not isinstance(impulse, (int, float)) or impulse < 0:
                raise ValueError("N01 impulse_ns must be a non-negative number")
            normalized.append({"event_type": event_type, "timestamp_s": timestamp, "impulse_ns": impulse})
        normalized.sort(key=lambda item: item["timestamp_s"])
        return {"handling_events": normalized,
                "event_count": len(normalized),
                "impact_exposure_ns": sum(e["impulse_ns"] for e in normalized),
                "unknown_reason": None if normalized else "no_contact_event_reference"}
    raise ValueError(f"No synthetic GT adapter for {topic_id}; pilot topics are {sorted(PILOT_TOPICS)}")


def _derive_real(topic_id: str, sample: dict) -> dict:
    """Real GT requires independent instrument/reference measurements, never predictions."""
    reference = _need(sample, "independent_reference", "sample")
    if not isinstance(reference, dict) or reference.get("reference_type") not in {"instrument", "simulator_hardware_independent"}:
        raise ValueError("real data requires an independent instrument/reference; AI outputs are prohibited")
    if reference.get("independence_review") != "PASS":
        raise ValueError("real independent_reference requires independence_review=PASS")
    labels = reference.get("labels")
    if not isinstance(labels, dict) or not labels:
        raise ValueError("real independent_reference.labels must be a non-empty object")
    return {"reference_labels": labels, "unknown_reason": reference.get("unknown_reason")}


def process_sample(sample: dict, base_dir: Path) -> dict:
    if not isinstance(sample, dict):
        raise ValueError("sample must be a JSON object")
    topic = _need(sample, "topic_id", "sample")
    if topic not in PILOT_TOPICS:
        raise ValueError(f"topic {topic} is not in the current pilot adapter set {sorted(PILOT_TOPICS)}")
    origin = _need(sample, "data_origin", "sample")
    if origin not in {"SYNTHETIC", "REAL"}:
        raise ValueError("data_origin must be SYNTHETIC or REAL")
    sample_id = str(_need(sample, "sample_id", "sample"))
    group_id = str(_need(sample, "group_id", "sample"))
    split = _need(sample, "split", "sample")
    if split not in SPLITS:
        raise ValueError("split must be train, validation, or test")
    asset = (base_dir / str(_need(sample, "asset_path", "sample"))).resolve()
    if not asset.is_file():
        raise ValueError(f"asset file does not exist: {asset}")
    asset_hash = _sha256(asset)

    if origin == "SYNTHETIC":
        generator = _need(sample, "generator", "sample")
        if not isinstance(generator, dict):
            raise ValueError("generator must be an object")
        for key in ("name", "version", "seed", "scene_state"):
            _need(generator, key, "generator")
        labels = _derive_synthetic(topic, generator["scene_state"])
        rights = {"status": "NOT_APPLICABLE_SYNTHETIC", "training_eligible": False}
        provenance = {"generator": generator["name"], "generator_version": generator["version"],
                      "seed": generator["seed"], "scene_state_sha256": hashlib.sha256(
                          json.dumps(generator["scene_state"], sort_keys=True, separators=(",", ":")).encode()
                      ).hexdigest()}
    else:
        rights_in = _need(sample, "rights", "sample")
        required = ("commercial_training", "commercial_deployment", "rights_review",
                    "provenance_review", "privacy_review", "china_control_review")
        evidence_fields = ("source_url", "rights_evidence_url", "source_owner", "licence_name",
                           "origin_country", "beneficial_owner_country", "processing_country")
        if not isinstance(rights_in, dict) or any(rights_in.get(k) is not True and rights_in.get(k) != "PASS" for k in required):
            raise ValueError("REAL data rights/provenance/privacy/China-control checks must all explicitly PASS")
        if any(not rights_in.get(k) for k in evidence_fields):
            raise ValueError("REAL data requires source, licence, rights evidence, origin and processing provenance fields")
        for key in ("source_url", "rights_evidence_url"):
            if not str(rights_in[key]).startswith(("https://", "http://")):
                raise ValueError(f"REAL rights field {key} must be an HTTP(S) URL")
        blocked = ("china", "prc", "people's republic of china", "mainland china")
        if any(token in str(rights_in["processing_country"]).lower() for token in blocked):
            raise ValueError("China-based processing is prohibited by PUI89 policy")
        if str(rights_in["processing_country"]).strip().lower() in {"unknown", "tbd", "not disclosed"}:
            raise ValueError("REAL processing_country must be resolved")
        labels = _derive_real(topic, sample)
        rights = {"status": "PASS_RECORDED_NOT_LEGALLY_VERIFIED", "training_eligible": False}
        provenance = {"reference_type": sample["independent_reference"]["reference_type"],
                      "reference_id": _need(sample["independent_reference"], "reference_id", "independent_reference")}

    return {
        "record_version": "1.0", "record_type": "PUI89_GROUND_TRUTH",
        "sample_id": sample_id, "topic_id": topic, "product_id": TOPIC_PRODUCTS[topic],
        "data_origin": origin, "evidence_stratum": "SYNTHETIC_ONLY" if origin == "SYNTHETIC" else "REAL_ONLY",
        "asset_path": str(sample["asset_path"]), "asset_sha256": asset_hash,
        "group_id": group_id, "split": split, "labels": labels,
        "ground_truth_provenance": provenance, "rights": rights,
        "human_annotation_used": False, "pseudo_label_used": False,
        "ai_prediction_used_as_ground_truth": False,
        "training_gate": "CLOSED",
    }


def validate_records(records: list[dict]) -> list[str]:
    errors, ids, group_splits = [], set(), defaultdict(set)
    for i, rec in enumerate(records, 1):
        for key in ("sample_id", "topic_id", "product_id", "data_origin", "evidence_stratum",
                    "asset_sha256", "group_id", "split", "labels", "ground_truth_provenance"):
            if key not in rec:
                errors.append(f"record {i}: missing {key}")
        if rec.get("data_origin") not in {"SYNTHETIC", "REAL"}:
            errors.append(f"record {i}: invalid data_origin")
        if rec.get("topic_id") in TOPIC_PRODUCTS and rec.get("product_id") != TOPIC_PRODUCTS[rec["topic_id"]]:
            errors.append(f"record {i}: topic/product ownership mismatch")
        if rec.get("split") not in SPLITS:
            errors.append(f"record {i}: invalid split")
        if not isinstance(rec.get("asset_sha256"), str) or len(rec["asset_sha256"]) != 64 or any(c not in "0123456789abcdefABCDEF" for c in rec["asset_sha256"]):
            errors.append(f"record {i}: invalid asset SHA-256")
        expected = "SYNTHETIC_ONLY" if rec.get("data_origin") == "SYNTHETIC" else "REAL_ONLY"
        if rec.get("evidence_stratum") != expected:
            errors.append(f"record {i}: synthetic/real evidence stratum mismatch")
        if rec.get("human_annotation_used") is not False or rec.get("pseudo_label_used") is not False or rec.get("ai_prediction_used_as_ground_truth") is not False:
            errors.append(f"record {i}: prohibited label source")
        if rec.get("training_gate") != "CLOSED" or rec.get("rights", {}).get("training_eligible") is not False:
            errors.append(f"record {i}: training gate must remain CLOSED")
        sid = rec.get("sample_id")
        if sid in ids:
            errors.append(f"record {i}: duplicate sample_id {sid}")
        ids.add(sid)
        if rec.get("group_id") and rec.get("split") in SPLITS:
            group_splits[rec["group_id"]].add(rec["split"])
    for group, splits in group_splits.items():
        if len(splits) > 1:
            errors.append(f"group leakage: {group} appears in {sorted(splits)}")
    return errors


def quality_report(records: list[dict], errors: list[str]) -> dict:
    by_topic_origin = Counter((r.get("topic_id"), r.get("data_origin")) for r in records)
    unknown = Counter()
    for r in records:
        labels = r.get("labels", {})
        if r.get("topic_id") == "C01" and labels.get("visibility") == "UNKNOWN":
            unknown[(r["topic_id"], r["data_origin"])] += 1
        if r.get("topic_id") == "H02" and labels.get("hazard_evidence_state") == "UNKNOWN":
            unknown[(r["topic_id"], r["data_origin"])] += 1
        if r.get("topic_id") == "N01" and not labels.get("handling_events"):
            unknown[(r["topic_id"], r["data_origin"])] += 1
    return {
        "report_type": "PUI89_DATASET_QUALITY_METADATA_REPORT",
        "records_total": len(records),
        "records_by_topic_and_origin": {f"{k[0]}:{k[1]}": v for k, v in sorted(by_topic_origin.items())},
        "unknown_or_insufficient_evidence_counts": {f"{k[0]}:{k[1]}": v for k, v in sorted(unknown.items())},
        "validation_errors": errors,
        "manifest_validation": "PASS" if not errors and records else "HOLD",
        "training_gate": "CLOSED",
        "performance_metrics": "NOT_COMPUTED",
        "rights": "NOT_INDEPENDENTLY_VERIFIED",
        "limitations": ["Metadata/contract report only; no model training or performance evaluation.",
                       "Synthetic and real data are reported in separate strata.",
                       "A PASS here is not legal approval, physical validation, or training authorization."]
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_jsonl", type=Path)
    parser.add_argument("--manifest-out", type=Path, required=True)
    parser.add_argument("--report-out", type=Path, required=True)
    args = parser.parse_args()
    records, errors = [], []
    base = args.input_jsonl.parent
    with args.input_jsonl.open(encoding="utf-8") as stream:
        for line_no, raw in enumerate(stream, 1):
            if not raw.strip() or raw.lstrip().startswith("#"):
                continue
            try:
                records.append(process_sample(json.loads(raw), base))
            except (ValueError, OSError, json.JSONDecodeError) as exc:
                errors.append(f"input line {line_no}: {exc}")
    errors.extend(validate_records(records))
    args.manifest_out.parent.mkdir(parents=True, exist_ok=True)
    args.report_out.parent.mkdir(parents=True, exist_ok=True)
    with args.manifest_out.open("w", encoding="utf-8") as out:
        for record in records:
            out.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    report = quality_report(records, errors)
    args.report_out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"records": len(records), "errors": len(errors),
                      "manifest_validation": report["manifest_validation"],
                      "training_gate": "CLOSED", "report": str(args.report_out)}, indent=2))
    return 0 if records and not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
