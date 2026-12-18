"""Run a small synthetic benchmark for the AI NOMAD N02 candidate."""
import json
from nomad_motion_compensation import run_benchmark


if __name__ == "__main__":
    print(json.dumps(run_benchmark(), indent=2, sort_keys=True))
