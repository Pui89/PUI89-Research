#!/usr/bin/env bash
# PUI89 Security Intelligence - Linux/WSL preflight
# Read-only inventory only; no installation, network scan, or remediation.
set -euo pipefail

OUT_DIR="${1:-./security-evidence}"
STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
DEST="$OUT_DIR/$STAMP"
mkdir -p "$DEST"

{
  echo "schema=pui89.security.linux-preflight.v1"
  echo "scan_type=environment_preflight_only"
  echo "generated_at=$(date -u --iso-8601=seconds)"
  echo "hostname_alias=$(hostname)"
  echo "kernel=$(uname -srmo)"
  if [ -r /etc/os-release ]; then . /etc/os-release; echo "os_name=${PRETTY_NAME:-unknown}"; fi
  for tool in vuls trivy docker podman; do
    if command -v "$tool" >/dev/null 2>&1; then
      echo "${tool}_path=$(command -v "$tool")"
      case "$tool" in
        vuls) "$tool" version 2>&1 | head -n 2 || true ;;
        trivy|docker|podman) "$tool" --version 2>&1 | head -n 2 || true ;;
      esac
    else
      echo "${tool}_installed=false"
    fi
  done
  echo "limitations=Preflight only; no CVE scan or network activity was initiated."
} > "$DEST/preflight.txt"

if command -v sha256sum >/dev/null 2>&1; then
  (cd "$DEST" && sha256sum preflight.txt > SHA256SUMS.txt)
fi
echo "Preflight report: $DEST/preflight.txt"
echo "No scanner was run and no system settings were changed."
