#!/usr/bin/env python3
"""Static completeness gate for the 12 PUI89 manuscript drafts.

This checks document structure and scope markers only. It does not judge scientific
validity, verify citations, execute experiments, or certify journal readiness.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = ROOT / "papers" / "q1_12_topic_parallel"
TOPICS = ("C01", "C02", "S01", "S02", "H01", "H02",
          "N01", "N02", "V01", "V02", "M01", "M02")
ORDERED_HEADINGS = (
    "## Abstract",
    "## 1. Introduction",
    "## 2. Research gap and questions",
    "## 2.1 Related work",
    "## 3. Contributions",
    "## 4. Methodology",
    "## 5. Results",
    "## 6. Discussion",
    "## 7. Limitations",
    "## 8. Reproducibility",
    "## 9. Conclusion",
    "## 10.",
    "## 11.",
    "## 12.",
    "## 13. Topic-specific",
    "## References",
    "## Author completion checklist",
)
REQUIRED = {
    "abstract": ("## Abstract",),
    "introduction": ("## 1. Introduction",),
    "research_questions": ("## 2. Research gap and questions",),
    "contributions": ("## 3. Contributions",),
    "methodology": ("## 4. Methodology",),
    "results": ("## 5. Results",),
    "discussion": ("## 6. Discussion",),
    "limitations": ("## 7. Limitations",),
    "reproducibility": ("## 8. Reproducibility",),
    "conclusion": ("## 9. Conclusion",),
    "references": ("## References",),
    "topic_specific_protocol": ("## 13. Topic-specific",),
    "related_work": ("## 2.1 Related work",),
}

def audit_one(topic: str) -> dict:
    path = PAPER_DIR / f"{topic}.md"
    if not path.is_file():
        return {"topic": topic, "status": "MISSING", "missing": list(REQUIRED)}
    text = path.read_text(encoding="utf-8")
    missing = [name for name, headings in REQUIRED.items()
               if not any(heading in text for heading in headings)]
    positions = [text.find(heading) for heading in ORDERED_HEADINGS]
    order_ok = all(position >= 0 for position in positions) and positions == sorted(positions)
    h2 = [line for line in text.splitlines() if line.startswith("## ")]
    duplicate_h2 = sorted({heading for heading in h2 if h2.count(heading) > 1})
    words = len(text.split())
    return {
        "topic": topic,
        "status": "STRUCTURE_PASS_NOT_SCIENTIFIC_VALIDATION" if not missing and order_ok and not duplicate_h2 else "HOLD",
        "section_order_valid": order_ok,
        "duplicate_level2_headings": duplicate_h2,
        "word_count": words,
        "rough_pages_at_450_words": round(words / 450, 2),
        "missing_sections": missing,
        "results_are_unverified": "No numerical result is asserted" in text or "Not yet available" in text,
        "references_are_initial_leads_only": "Bibliography status:" in text,
        "scope_locked": "Canonical scope lock" in text,
    }

def main() -> int:
    rows = [audit_one(topic) for topic in TOPICS]
    report = {
        "schema_version": "1.0",
        "status": "STRUCTURE_PASS_NOT_SCIENTIFIC_VALIDATION"
                  if all(row["status"] == "STRUCTURE_PASS_NOT_SCIENTIFIC_VALIDATION" for row in rows)
                  else "HOLD",
        "portfolio": {"products": 6, "topics": len(TOPICS)},
        "topics": rows,
        "limitations": [
            "Static heading and marker checks only; no semantic peer review.",
            "No citation metadata, DOI, journal indexing or APC/fee information is verified.",
            "No experiments, numerical results, physical validation or novelty clearance are established.",
            "Rough page estimates are word-count heuristics and do not replace journal templates."
        ]
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "STRUCTURE_PASS_NOT_SCIENTIFIC_VALIDATION" else 1

if __name__ == "__main__":
    raise SystemExit(main())
