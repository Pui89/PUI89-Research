"""Dependency-free integrity checks for paired English/Thai technical text.

This tool checks preservation of protected technical spans. It does not assess
translation quality, legal meaning, safety adequacy or semantic equivalence.
"""
import argparse
import re
import sys
from collections import Counter

# Inline code, URLs, stable IDs / identifiers, and numeric values with units.
PATTERNS = (
    re.compile(r"`[^`]*`"),
    re.compile(r"https?://[^\s)]+"),
    re.compile(r"\b(?:[A-Z][A-Z0-9_]{1,}|[A-Za-z]+[0-9]+[A-Za-z0-9_]*|[a-z]+_[a-z0-9_]+)\b"),
    re.compile(r"(?<!\w)[+-]?\d+(?:[.,]\d+)?\s?(?:%|°[CF]|mm|cm|m|km|mg|g|kg|ms|s|Hz|kHz|MHz|GHz|V|kV|A|mA|W|kW|Wh|kWh|GB|MB|FPS|rpm)?\b"),
)


def protected_spans(text, extra_terms=()):
    spans = []
    for pattern in PATTERNS:
        spans.extend(match.group(0) for match in pattern.finditer(text))
    spans.extend(term for term in extra_terms if term and term in text)
    return spans


def validate_pair(source, target, extra_terms=()):
    """Return a list of integrity errors; an empty list means checks passed."""
    errors = []
    if not isinstance(source, str) or not source.strip():
        return ["source text is empty or not a string"]
    if not isinstance(target, str) or not target.strip():
        return ["target text is empty or not a string"]

    source_spans = Counter(protected_spans(source, extra_terms))
    target_spans = Counter(protected_spans(target, extra_terms))
    missing = source_spans - target_spans
    if missing:
        details = ", ".join(f"{token!r} (x{count})" for token, count in sorted(missing.items()))
        errors.append("protected technical spans missing or changed: " + details)
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", help="source-language text")
    parser.add_argument("target", help="translated text")
    parser.add_argument("--protect", action="append", default=[], help="additional exact span to preserve; repeatable")
    args = parser.parse_args()
    errors = validate_pair(args.source, args.target, args.protect)
    if errors:
        for error in errors:
            print("FAIL:", error)
        return 1
    print("PASS: protected technical spans are preserved.")
    print("NOTE: semantic translation quality still requires human/contextual review.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
