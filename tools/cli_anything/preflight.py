#!/usr/bin/env python3
"""Read-only, dependency-free PUI89 CLI-Anything environment preflight.

This script only discovers local executables and reports their presence.
It does not install packages, contact networks, launch applications, edit files,
or execute CLI-Anything commands.
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import sys
from pathlib import Path

TOOLS = {
    "cli_hub": {
        "commands": ["cli-hub"],
        "purpose": "CLI-Hub package manager",
    },
    "cli_anything_blender": {
        "commands": ["cli-anything-blender"],
        "purpose": "Blender agent harness",
    },
    "cli_anything_gimp": {
        "commands": ["cli-anything-gimp"],
        "purpose": "GIMP agent harness",
    },
    "blender": {
        "commands": ["blender"],
        "purpose": "Blender application backend",
    },
    "gimp": {
        "commands": ["gimp"],
        "purpose": "GIMP application backend",
    },
    "freecad": {
        "commands": ["freecad", "FreeCAD"],
        "purpose": "FreeCAD application backend",
    },
    "libreoffice": {
        "commands": ["soffice", "libreoffice"],
        "purpose": "LibreOffice application backend",
    },
}

WINDOWS_PATHS = {
    "blender": [
        r"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 4.4\blender.exe",
        r"C:\Program Files\Blender Foundation\Blender 4.3\blender.exe",
    ],
    "gimp": [
        r"C:\Program Files\GIMP 3\bin\gimp.exe",
        r"C:\Program Files\GIMP 2\bin\gimp-2.10.exe",
    ],
    "freecad": [
        r"C:\Program Files\FreeCAD 1.0\bin\FreeCAD.exe",
        r"C:\Program Files\FreeCAD 0.21\bin\FreeCAD.exe",
    ],
    "libreoffice": [
        r"C:\Program Files\LibreOffice\program\soffice.exe",
    ],
}


def locate(name: str, commands: list[str]) -> dict:
    for command in commands:
        found = shutil.which(command)
        if found:
            return {"status": "FOUND", "command": command, "path": found}
    if os.name == "nt":
        for candidate in WINDOWS_PATHS.get(name, []):
            path = Path(candidate)
            if path.is_file():
                return {"status": "FOUND", "command": None, "path": str(path)}
    return {"status": "NOT_FOUND", "command": None, "path": None}


def main() -> int:
    results = {
        name: {
            **locate(name, spec["commands"]),
            "purpose": spec["purpose"],
        }
        for name, spec in TOOLS.items()
    }
    report = {
        "schema_version": "1.0",
        "check_type": "read_only_environment_preflight",
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "tools": results,
        "policy": {
            "network_access": False,
            "install_actions": False,
            "application_launches": False,
            "file_mutations": False,
        },
        "limitations": [
            "FOUND confirms only that an executable path was discovered.",
            "It does not verify software version, licence, provenance, harness compatibility, or functional correctness.",
            "A missing executable is not proof that the application is unavailable; add its actual installation path if needed.",
            "No installation or test execution was performed.",
        ],
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
