#!/usr/bin/env python3
"""Deprecated compatibility entry point.

The former P01-P12 smoke harness is retired. This wrapper now runs only the
canonical 12-topic metadata contract check; it does not synthesize training
rows, train models or report model-performance metrics.
"""
from run_canonical_task_contract_smoke import main, run_smoke

if __name__=="__main__":
    raise SystemExit(main())
