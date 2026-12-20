#!/usr/bin/env python3
"""Read-only inspection of locally installed CLI-Anything package metadata.

Uses importlib.metadata only. Does not import target packages, execute entry
points, contact the network, install dependencies, or modify the environment.
"""
from __future__ import annotations

import importlib.metadata as metadata
import json
import platform
import re
import sys
from typing import Iterable

CANDIDATES = {
    "cli-anything-hub",
    "cli-anything-blender",
    "cli-anything-gimp",
}


def normalize(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def inspect_distribution(dist) -> dict:
    meta = dist.metadata
    name = meta.get("Name") or "UNKNOWN"
    try:
        requirements = list(dist.requires or [])
    except Exception as exc:  # metadata can be malformed or unreadable
        requirements = []
        requirements_error = type(exc).__name__
    else:
        requirements_error = None

    try:
        direct_url = dist.read_text("direct_url.json")
    except Exception:
        direct_url = None

    return {
        "name": name,
        "version": dist.version,
        "license_expression": meta.get("License-Expression"),
        "license_classifier": [
            value for value in meta.get_all("Classifier", [])
            if value.startswith("License ::")
        ],
        "project_urls": meta.get_all("Project-URL", []),
        "requires_dist": requirements,
        "direct_url_metadata_present": bool(direct_url),
        "direct_url_metadata": direct_url,
        "requirements_metadata_error": requirements_error,
        "screening_note": (
            "Metadata is self-reported package metadata, not proof of licence "
            "validity, source authenticity, dependency origin, or policy compliance."
        ),
    }


def collect(distributions: Iterable) -> dict:
    found = []
    errors = []
    for dist in distributions:
        try:
            name = dist.metadata.get("Name") or ""
            if normalize(name) in CANDIDATES:
                found.append(inspect_distribution(dist))
        except Exception as exc:
            errors.append(type(exc).__name__)

    present = {normalize(item["name"]) for item in found}
    return {
        "schema_version": "1.0",
        "check_type": "read_only_installed_distribution_metadata",
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "candidate_packages": sorted(CANDIDATES),
        "installed_candidates": found,
        "not_found": sorted(CANDIDATES - present),
        "metadata_read_errors": errors,
        "policy": {
            "network_access": False,
            "package_imports": False,
            "entry_points_executed": False,
            "install_actions": False,
            "environment_mutations": False,
        },
        "limitations": [
            "Only installed distribution metadata is inspected; no package code is imported or executed.",
            "Absence of direct_url.json does not identify the package index or prove provenance.",
            "License fields and dependency declarations are unverified claims until checked against authoritative source and package contents.",
            "Transitive dependencies are not recursively resolved or origin-screened by this script.",
            "This is not a security audit or approval to use/install any package.",
        ],
    }


def main() -> int:
    print(json.dumps(collect(metadata.distributions()), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
