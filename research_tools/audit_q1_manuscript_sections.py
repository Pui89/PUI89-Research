#!/usr/bin/env python3
"""Audit section presence and lexical counts for the 12 canonical Markdown papers.

Run from repository root:
    python research_tools/audit_q1_manuscript_sections.py

This is a structural audit only. A heading being present does not certify
scientific completeness, evidence validity, novelty, or submission readiness.
Uses only the Python standard library.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "papers" / "q1_12_topic_parallel"
OUTPUT = ROOT / "reports" / "q1" / "MANUSCRIPT_SECTION_AUDIT.csv"
TOPICS = ("C01", "C02", "S01", "S02", "H01", "H02", "N01", "N02", "V01", "V02", "M01", "M02")
TOKEN_RE = re.compile(r"\b[\w][\w'’-]*\b", re.UNICODE)
SECTION_PATTERNS = {
    "abstract": r"abstract",
    "introduction": r"introduction",
    "related_work": r"related work|literature review|prior art",
    "methods": r"method|methodology|proposed approach|system model",
    "experiments_evaluation": r"experiment|experimental setup|evaluation protocol",
    "results": r"results|evaluation results",
    "discussion": r"discussion",
    "limitations": r"limitations|validity threats",
    "conclusion": r"conclusion",
    "references": r"references|bibliography",
}


def audit(path: Path) -> dict[str, str | int]:
    text = path.read_text(encoding="utf-8")
    headings = [line.lstrip("#").strip() for line in text.splitlines()
                if re.match(r"^#{1,4}\s+", line)]
    joined = " | ".join(headings)
    row: dict[str, str | int] = {
        "topic": path.stem,
        "lexical_tokens": len(TOKEN_RE.findall(text)),
    }
    for name, pattern in SECTION_PATTERNS.items():
        row[name] = "PRESENT" if re.search(pattern, joined, re.IGNORECASE) else "MISSING"
    return row


def main() -> int:
    rows = []
    missing_files = []
    for topic in TOPICS:
        path = PAPER_DIR / f"{topic}.md"
        if not path.is_file():
            missing_files.append(str(path.relative_to(ROOT)))
            continue
        rows.append(audit(path))
    if missing_files:
        print("Missing manuscript files:", *missing_files, sep="\n- ", file=sys.stderr)
        return 2
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fields = ["topic", "lexical_tokens", *SECTION_PATTERNS]
    with OUTPUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Audited {len(rows)}/12 manuscript files; wrote {OUTPUT.relative_to(ROOT)}")
    for row in rows:
        missing = [key for key in SECTION_PATTERNS if row[key] == "MISSING"]
        print(f"{row['topic']}: {row['lexical_tokens']} tokens; missing={','.join(missing) or 'none'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
