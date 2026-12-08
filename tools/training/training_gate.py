#!/usr/bin/env python3
"""Fail-closed gate: verify required clearances before any training runner starts."""
import argparse, json, sys
from pathlib import Path

REQUIRED = ('rights_reviewed', 'commercial_ml_cleared', 'asset_provenance_reviewed',
            'privacy_reviewed', 'training_approved')

def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--manifest', required=True, type=Path)
    args = ap.parse_args()
    if not args.manifest.is_file():
        print('BLOCKED: intake manifest not found', file=sys.stderr); return 2
    try:
        data = json.loads(args.manifest.read_text(encoding='utf-8'))
    except Exception as exc:
        print(f'BLOCKED: invalid manifest: {exc}', file=sys.stderr); return 2
    missing = [k for k in REQUIRED if data.get(k) is not True]
    if not data.get('files'): missing.append('nonempty_file_inventory')
    if missing:
        print('BLOCKED: training prerequisites are not cleared: ' + ', '.join(missing), file=sys.stderr)
        return 3
    print('PASS: manifest gates are marked clear. This gate does not validate model design, labels, splits, or compute readiness.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
