"""Renderer-neutral C01 synthetic rendering adapter.

The renderer is injected by the caller. This module does not select, install,
or execute a renderer and does not define the visual meaning of G0-G3.
"""
from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any, Protocol

from c01_contract import build_label_record, validate_config


class RendererAdapter(Protocol):
    """Minimal contract implemented by a separately screened local renderer."""

    def render(self, scene: dict[str, Any], destination: Path) -> None:
        """Write one rendered asset to destination; raise on failure."""


_SAFE_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,127}$")
_ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".tif", ".tiff", ".bmp"}


def sha256_file(path: str | Path) -> str:
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _validate_renderer_info(info: dict[str, Any]) -> tuple[str, str, str]:
    if not isinstance(info, dict):
        raise ValueError("renderer_info must be a mapping")
    name, version, extension = info.get("name"), info.get("version"), info.get("output_extension")
    if not all(isinstance(v, str) and v.strip() for v in (name, version, extension)):
        raise ValueError("renderer name, version and output_extension are required")
    extension = extension.lower()
    if not extension.startswith(".") or extension not in _ALLOWED_EXTENSIONS:
        raise ValueError("output_extension must be a supported image extension")
    return name.strip(), version.strip(), extension


def render_configured_samples(
    config: dict[str, Any],
    scenes: list[dict[str, Any]],
    renderer: RendererAdapter,
    output_dir: str | Path,
    renderer_info: dict[str, Any],
) -> list[dict[str, Any]]:
    """Render approved scene specs and bind each pre-render label to file SHA-256.

    The renderer is injected; no renderer package or executable is imported.
    A manifest is written only after every requested scene renders successfully.
    """
    validate_config(config)
    name, version, extension = _validate_renderer_info(renderer_info)
    if not scenes:
        raise ValueError("at least one scene is required")

    root = Path(output_dir).resolve()
    images_dir = root / "images"
    images_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for scene in scenes:
        if not isinstance(scene, dict):
            raise ValueError("each scene must be a mapping")
        required = {"sample_id", "group_id", "seed", "class_parameters", "nuisance_parameters"}
        if not required.issubset(scene):
            raise ValueError(f"scene missing required keys: {sorted(required - set(scene))}")
        sample_id = scene["sample_id"]
        if not isinstance(sample_id, str) or not _SAFE_ID.fullmatch(sample_id):
            raise ValueError("sample_id must be a safe filename token (1-128 characters)")
        if sample_id in seen_ids:
            raise ValueError(f"duplicate sample_id: {sample_id}")
        seen_ids.add(sample_id)

        # Build GT before rendering. The renderer cannot supply or alter the label.
        record = build_label_record(
            config,
            sample_id=sample_id,
            group_id=scene["group_id"],
            seed=scene["seed"],
            class_parameters=scene["class_parameters"],
            nuisance_parameters=scene["nuisance_parameters"],
            renderer={"name": name, "version": version, "status": "RENDER_PENDING"},
        )
        destination = images_dir / f"{sample_id}{extension}"
        renderer.render(scene, destination)

        if destination.is_symlink() or not destination.is_file():
            raise RuntimeError(f"renderer did not create a regular output file: {destination}")
        if destination.stat().st_size <= 0:
            raise RuntimeError(f"renderer created an empty output file: {destination}")

        record["renderer"] = {
            "name": name,
            "version": version,
            "status": "RENDERED",
            "output_extension": extension,
        }
        record["image_path"] = destination.relative_to(root).as_posix()
        record["image_sha256"] = sha256_file(destination)
        records.append(record)

    # Atomic manifest replacement prevents a partial run appearing complete.
    root.mkdir(parents=True, exist_ok=True)
    manifest = root / "c01.synthetic.manifest.jsonl"
    temporary = root / "c01.synthetic.manifest.jsonl.tmp"
    with temporary.open("w", encoding="utf-8", newline="\n") as stream:
        for record in records:
            stream.write(json.dumps(record, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n")
    temporary.replace(manifest)
    return records
