"""C01 config contract and deterministic metadata-to-label utilities.

This module validates Founder-approved appearance profiles and records labels
from pre-render scene configuration. It deliberately does not render images.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import math
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "c01-scene-config/1.0"
REQUIRED_GROUPS = ("G0", "G1", "G2", "G3")


class ConfigError(ValueError):
    """Raised when a C01 configuration is incomplete or invalid."""


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def config_sha256(config: dict[str, Any]) -> str:
    return hashlib.sha256(_canonical_json(config).encode("utf-8")).hexdigest()


def _validate_bounds(name: str, bounds: Any) -> tuple[float, float]:
    if not isinstance(bounds, dict) or set(bounds) != {"min", "max"}:
        raise ConfigError(f"{name} must contain only min and max")
    low, high = bounds["min"], bounds["max"]
    if (isinstance(low, bool) or isinstance(high, bool)
            or not isinstance(low, (int, float))
            or not isinstance(high, (int, float))
            or not math.isfinite(low) or not math.isfinite(high)
            or low > high):
        raise ConfigError(f"{name} has invalid finite bounds")
    return float(low), float(high)


def validate_config(config: dict[str, Any]) -> None:
    """Require approval and four complete, distinguishable group profiles."""
    if config.get("schema_version") != SCHEMA_VERSION:
        raise ConfigError(f"schema_version must be {SCHEMA_VERSION!r}")
    approval = config.get("founder_approval", {})
    approval_ref = approval.get("approval_ref")
    if approval.get("status") != "APPROVED" or not isinstance(approval_ref, str) or not approval_ref.strip():
        raise ConfigError("Founder approval is required before labelled sample generation")

    profiles = config.get("profiles")
    if not isinstance(profiles, dict) or set(profiles) != set(REQUIRED_GROUPS):
        raise ConfigError("profiles must define exactly G0, G1, G2 and G3")

    feature_names: set[str] | None = None
    normalized: dict[str, dict[str, tuple[float, float]]] = {}
    for group_id in REQUIRED_GROUPS:
        profile = profiles[group_id]
        features = profile.get("features") if isinstance(profile, dict) else None
        if not isinstance(features, dict) or not features:
            raise ConfigError(f"{group_id}.features must be a non-empty mapping")
        names = set(features)
        if feature_names is None:
            feature_names = names
        elif names != feature_names:
            raise ConfigError("all four profiles must define the same class-feature keys")
        normalized[group_id] = {
            name: _validate_bounds(f"{group_id}.{name}", bounds)
            for name, bounds in features.items()
        }

    for i, left in enumerate(REQUIRED_GROUPS):
        for right in REQUIRED_GROUPS[i + 1:]:
            separated = any(
                normalized[left][name][1] < normalized[right][name][0]
                or normalized[right][name][1] < normalized[left][name][0]
                for name in (feature_names or set())
            )
            if not separated:
                raise ConfigError(f"{left} and {right} are not separated by any declared feature range")

    nuisance = config.get("nuisance_ranges")
    if not isinstance(nuisance, dict) or not nuisance:
        raise ConfigError("nuisance_ranges must declare at least one nuisance factor")
    for name, bounds in nuisance.items():
        _validate_bounds(f"nuisance_ranges.{name}", bounds)


def build_label_record(config: dict[str, Any], *, sample_id: str, group_id: str,
                       seed: int, class_parameters: dict[str, Any],
                       nuisance_parameters: dict[str, Any],
                       image_sha256: str | None = None,
                       renderer: dict[str, Any] | None = None) -> dict[str, Any]:
    """Create synthetic GT from scene config, never from image prediction."""
    validate_config(config)
    if group_id not in REQUIRED_GROUPS:
        raise ConfigError("group_id must be one of G0, G1, G2 or G3")
    if not sample_id.strip():
        raise ConfigError("sample_id must be non-empty")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ConfigError("seed must be an integer")
    profile = config["profiles"][group_id]["features"]
    if set(class_parameters) != set(profile):
        raise ConfigError("class_parameters must exactly match the approved profile feature keys")
    for name, value in class_parameters.items():
        low, high = _validate_bounds(f"{group_id}.{name}", profile[name])
        if (isinstance(value, bool) or not isinstance(value, (int, float))
                or not math.isfinite(value) or not low <= value <= high):
            raise ConfigError(f"class_parameters.{name} falls outside the approved {group_id} range")

    nuisance_ranges = config["nuisance_ranges"]
    if set(nuisance_parameters) != set(nuisance_ranges):
        raise ConfigError("nuisance_parameters must exactly match the declared nuisance factor keys")
    for name, value in nuisance_parameters.items():
        low, high = _validate_bounds(f"nuisance_ranges.{name}", nuisance_ranges[name])
        if (isinstance(value, bool) or not isinstance(value, (int, float))
                or not math.isfinite(value) or not low <= value <= high):
            raise ConfigError(f"nuisance_parameters.{name} falls outside its declared range")

    return {
        "sample_id": sample_id,
        "group_id": group_id,
        "label_source": "PRE_RENDER_SCENE_CONFIGURATION",
        "evidence_class": "SYNTHETIC",
        "schema_version": SCHEMA_VERSION,
        "config_sha256": config_sha256(config),
        "seed": seed,
        "class_parameters": class_parameters,
        "nuisance_parameters": nuisance_parameters,
        "renderer": renderer or {"status": "NOT_RENDERED"},
        "image_sha256": image_sha256,
    }


def write_jsonl(records: list[dict[str, Any]], destination: str | Path) -> None:
    """Write deterministic JSONL metadata; image hashes are attached after rendering."""
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for record in records:
            handle.write(_canonical_json(record) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an approved C01 scene config.")
    parser.add_argument("config", type=Path)
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text(encoding="utf-8"))
        validate_config(config)
    except (OSError, json.JSONDecodeError, ConfigError) as exc:
        parser.error(str(exc))
    print(f"CONFIGURATION_READY sha256={config_sha256(config)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
