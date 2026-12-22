"""Command-line interface for the PUI89 synthetic-first pipeline."""
import argparse
import json
from pathlib import Path

from .evaluation import evaluate_predictions
from .synthetic import generate_records, manifest
from .topics import TOPICS
from .validation import validate_records


def _write_dataset(code: str, count: int, seed: int, out: Path) -> dict:
    rows = generate_records(code, count, seed)
    out.mkdir(parents=True, exist_ok=True)
    data_path = out / f"{code}_synthetic_seed{seed}.jsonl"
    data_path.write_text("".join(json.dumps(x, sort_keys=True, separators=(",", ":")) + "\n" for x in rows), encoding="utf-8")
    manifest_path = out / f"{code}_manifest.json"
    manifest_path.write_text(json.dumps(manifest(rows), indent=2) + "\n", encoding="utf-8")
    return {"topic": code, "dataset": str(data_path), "manifest": str(manifest_path), "validation": validate_records(rows)}


def _read_jsonl(path: str) -> list[dict]:
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    parser = argparse.ArgumentParser(prog="pui89-core", description="Synthetic-first PUI89 research tools.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("topics", help="list the canonical 12 topics")
    gen = sub.add_parser("generate", help="generate one topic dataset")
    gen.add_argument("--topic", required=True)
    gen.add_argument("--count", type=int, default=100)
    gen.add_argument("--seed", type=int, default=89)
    gen.add_argument("--out", default="artifacts")
    all_gen = sub.add_parser("generate-all", help="generate datasets for all 12 topics")
    all_gen.add_argument("--count", type=int, default=100)
    all_gen.add_argument("--seed", type=int, default=89)
    all_gen.add_argument("--out", default="artifacts")
    val = sub.add_parser("validate", help="validate a generated JSONL dataset")
    val.add_argument("input")
    ev = sub.add_parser("evaluate", help="evaluate separate model-prediction JSONL against immutable ground truth")
    ev.add_argument("dataset")
    ev.add_argument("predictions")
    ev.add_argument("--bins", type=int, default=10)
    args = parser.parse_args()

    if args.command == "topics":
        print(json.dumps([t.__dict__ for t in TOPICS], indent=2))
        return
    if args.command == "generate":
        print(json.dumps(_write_dataset(args.topic.upper(), args.count, args.seed, Path(args.out)), indent=2))
        return
    if args.command == "generate-all":
        reports = [_write_dataset(t.code, args.count, args.seed, Path(args.out)) for t in TOPICS]
        print(json.dumps({"topic_count": len(reports), "reports": reports}, indent=2))
        return
    if args.command == "validate":
        report = validate_records(_read_jsonl(args.input))
    else:
        report = evaluate_predictions(_read_jsonl(args.dataset), _read_jsonl(args.predictions), args.bins)
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
