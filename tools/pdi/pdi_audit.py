#!/usr/bin/env python3
"""Offline HMAC-authenticated, hash-chained PDI lifecycle records (stdlib only)."""
from __future__ import annotations
import argparse, hashlib, hmac, json, sys
from pathlib import Path
from typing import Any

GENESIS = "0" * 64
MIN_KEY_BYTES = 32

def canonical_json(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")

def load_key(path: Path) -> bytes:
    key = path.read_bytes()
    if len(key) < MIN_KEY_BYTES:
        raise ValueError(f"key must contain at least {MIN_KEY_BYTES} bytes")
    return key

def record_digest(body: dict[str, Any]) -> str:
    return hashlib.sha256(canonical_json(body)).hexdigest()

def verify_log(log_path: Path, key: bytes) -> dict[str, Any]:
    previous_hash, count = GENESIS, 0
    with log_path.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                return {"valid": False, "line": line_number, "reason": "blank lines are not allowed"}
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                return {"valid": False, "line": line_number, "reason": "invalid JSON"}
            if not isinstance(record, dict) or not isinstance(record.get("payload"), dict):
                return {"valid": False, "line": line_number, "reason": "record/payload must be objects"}
            body = {"previous_record_hash": record.get("previous_record_hash"), "payload": record["payload"]}
            digest = record_digest(body)
            tag = hmac.new(key, digest.encode("ascii"), hashlib.sha256).hexdigest()
            if body["previous_record_hash"] != previous_hash:
                return {"valid": False, "line": line_number, "reason": "broken hash-chain link"}
            if not hmac.compare_digest(str(record.get("record_hash", "")), digest):
                return {"valid": False, "line": line_number, "reason": "record hash mismatch"}
            if not hmac.compare_digest(str(record.get("hmac_sha256", "")), tag):
                return {"valid": False, "line": line_number, "reason": "HMAC authentication failed"}
            previous_hash, count = digest, count + 1
    return {"valid": True, "records": count, "last_record_hash": previous_hash}

def append_record(log_path: Path, payload: dict[str, Any], key: bytes) -> dict[str, Any]:
    if log_path.exists() and log_path.stat().st_size:
        checked = verify_log(log_path, key)
        if not checked["valid"]:
            raise ValueError("existing audit log failed verification")
        previous = checked["last_record_hash"]
    else:
        previous = GENESIS
    body = {"previous_record_hash": previous, "payload": payload}
    digest = record_digest(body)
    record = {**body, "record_hash": digest,
              "hmac_sha256": hmac.new(key, digest.encode("ascii"), hashlib.sha256).hexdigest()}
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(canonical_json(record).decode("utf-8") + "\n")
    return record

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    add = sub.add_parser("append")
    add.add_argument("--log", required=True, type=Path)
    add.add_argument("--key", required=True, type=Path)
    add.add_argument("--payload", required=True, type=Path)
    check = sub.add_parser("verify")
    check.add_argument("--log", required=True, type=Path)
    check.add_argument("--key", required=True, type=Path)
    args = parser.parse_args()
    try:
        key = load_key(args.key)
        if args.command == "append":
            payload = json.loads(args.payload.read_text(encoding="utf-8"))
            if not isinstance(payload, dict):
                raise ValueError("payload root must be a JSON object")
            record = append_record(args.log, payload, key)
            print("APPENDED: " + record["record_hash"])
            return 0
        result = verify_log(args.log, key)
        if not result["valid"]:
            print(f"FAIL: line {result['line']}: {result['reason']}")
            return 1
        print(f"PASS: {result['records']} records; last hash {result['last_record_hash']}")
        return 0
    except (OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
