"""Command-line interface for the PUI89 synthetic-first pipeline."""
import argparse, json
from pathlib import Path
from .synthetic import generate_records, manifest
from .validation import validate_records
from .topics import TOPICS

def main() -> None:
    p = argparse.ArgumentParser(prog="pui89-core", description="Generate and validate deterministic synthetic PUI89 research data.")
    sub = p.add_subparsers(dest="command", required=True)
    sub.add_parser("topics", help="list the canonical 12 topics")
    g = sub.add_parser("generate", help="generate synthetic JSONL and a manifest")
    g.add_argument("--topic", required=True); g.add_argument("--count", type=int, default=100); g.add_argument("--seed", type=int, default=89); g.add_argument("--out", default="artifacts")
    v = sub.add_parser("validate", help="validate a generated JSONL dataset"); v.add_argument("input")
    args = p.parse_args()
    if args.command == "topics": print(json.dumps([t.__dict__ for t in TOPICS], indent=2)); return
    if args.command == "generate":
        rows = generate_records(args.topic, args.count, args.seed); out = Path(args.out); out.mkdir(parents=True, exist_ok=True)
        data_path = out / f"{args.topic.upper()}_synthetic_seed{args.seed}.jsonl"
        data_path.write_text("".join(json.dumps(x, sort_keys=True, separators=(",", ":")) + "\n" for x in rows), encoding="utf-8")
        m = manifest(rows); manifest_path = out / f"{args.topic.upper()}_manifest.json"; manifest_path.write_text(json.dumps(m, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"dataset": str(data_path), "manifest": str(manifest_path), "validation": validate_records(rows)}, indent=2)); return
    rows = [json.loads(line) for line in Path(args.input).read_text(encoding="utf-8").splitlines() if line.strip()]
    report = validate_records(rows); print(json.dumps(report, indent=2))
    if report["status"] != "PASS": raise SystemExit(1)

if __name__ == "__main__": main()
