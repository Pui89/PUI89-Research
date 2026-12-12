#!/usr/bin/env python3
"""Bounded, read-only connectivity probe for the approved Wave 78 sources.

This script makes no downloads, writes no credentials, and never uses mirrors.
It distinguishes DNS, TLS, HTTP/API, and timeout failures so acquisition can be
restarted safely when official endpoints become reachable.
"""
from __future__ import annotations

import argparse
import json
import socket
import ssl
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from urllib.parse import urlparse

TARGETS = {
    "mendeley_api": "https://api.data.mendeley.com/datasets/px5p6zdk6k?version=3",
    "zenodo_api": "https://zenodo.org/api/records/7457983",
}
UA = "PUI89-Wave78-Connectivity-Probe/1.0"


def probe(name: str, url: str, attempts: int, delay: float, timeout: float) -> dict:
    host = urlparse(url).hostname
    result = {"name": name, "url": url, "host": host, "attempts": []}
    for number in range(1, attempts + 1):
        item = {"attempt": number, "started_utc": datetime.now(timezone.utc).isoformat()}
        try:
            addresses = sorted({x[4][0] for x in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)})
            item["dns"] = {"status": "PASS", "addresses": addresses}
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
            context = ssl.create_default_context()
            with urllib.request.urlopen(req, timeout=timeout, context=context) as response:
                item["https"] = {"status": "PASS", "http_status": response.status}
                item["content_type"] = response.headers.get("Content-Type")
                item["bytes_sampled"] = len(response.read(4096))
            item["status"] = "PASS"
        except socket.gaierror as exc:
            item["dns"] = {"status": "BLOCKED", "error": str(exc)}
            item["status"] = "BLOCKED_DNS"
        except urllib.error.HTTPError as exc:
            item["status"] = "HTTP_ERROR"
            item["http_status"] = exc.code
            item["error"] = str(exc)
        except (urllib.error.URLError, TimeoutError, ssl.SSLError, OSError) as exc:
            item["status"] = "NETWORK_ERROR"
            item["error"] = str(exc)
        result["attempts"].append(item)
        if item["status"] == "PASS":
            break
        if number < attempts:
            time.sleep(delay)
    result["final_status"] = result["attempts"][-1]["status"]
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--attempts", type=int, default=3)
    parser.add_argument("--delay-seconds", type=float, default=5)
    parser.add_argument("--timeout-seconds", type=float, default=20)
    args = parser.parse_args()
    if args.attempts < 1 or args.attempts > 5:
        parser.error("--attempts must be between 1 and 5")
    if args.delay_seconds < 0 or args.delay_seconds > 60:
        parser.error("--delay-seconds must be between 0 and 60")
    if args.timeout_seconds < 1 or args.timeout_seconds > 60:
        parser.error("--timeout-seconds must be between 1 and 60")
    report = {
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "mode": "READ_ONLY_CONNECTIVITY_PROBE",
        "downloads_started": False,
        "targets": [probe(k, v, args.attempts, args.delay_seconds, args.timeout_seconds)
                    for k, v in TARGETS.items()],
    }
    print(json.dumps(report, indent=2))
    return 0 if all(x["final_status"] == "PASS" for x in report["targets"]) else 2


if __name__ == "__main__":
    raise SystemExit(main())
