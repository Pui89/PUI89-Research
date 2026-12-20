# PUI89 Fast-Track Parallel Execution

## Scope

The coordinator covers the complete 6 products × 12 canonical topics = 72 workstreams.
It creates one independently identifiable packet per product-topic pair and supports
concurrent screening with a bounded worker pool.

## Parallel lanes

- **12 PRIMARY_FAST_TRACK packets:** the topic's owner-product combination proceeds
  directly to parallel topic screening.
- **60 ADAPTATION_GATE packets:** run an adaptation-compatibility screen in parallel,
  but do not start product-specific implementation until applicability is explicitly
  approved. This avoids treating every cross-product pairing as scientifically valid.
- Any unspecified applicability is held for resolution.

The current registry is expected to produce 12 primary and 60 adaptation-review packets.
The coordinator validates the complete 72-pair matrix, canonical six-product names, topic-owner assignments and the 12/60 lane split before emitting packets. A non-owner product cannot be marked PRIMARY; any owner/applicability mismatch fails closed.

## Fast-track execution order

1. **Parallel screening:** all 72 packets can be screened concurrently.
2. **Rights and provenance:** verify commercial-use and AI-training rights, provenance,
   privacy, and file-level SHA-256 before any dataset enters training.
3. **Synthetic ground truth:** approve topic-specific deterministic/physics/simulator
   ground-truth methods. No human annotation, manual correction, or AI pseudo-labels.
4. **Wave 1:** video, segmentation, temporal processing.
5. **Wave 2:** depth, LiDAR, ROS bag processing.
6. **Wave 3:** sensor-fusion orchestration, timestamp alignment, calibration,
   coordinate transforms, uncertainty and missing-sensor handling.
7. **Training and independent validation:** only after all required gates pass.

Waves define reusable pipeline priority. Independent workstreams progress in parallel;
a blocked workstream does not stop unrelated screening.

## Execution gates

The coordinator requires all five approvals before a caller may mark a workstream
eligible for execution:

- rights_approved
- provenance_verified
- privacy_screened
- dataset_hash_verified
- ground_truth_method_approved

The module reports gate state; it does not grant approvals. Missing approval is a block,
not an inferred pass.

## Run locally (Python standard library only)

From the repository root:

    python -m unittest discover -s tools/shared_ai_core/tests -p "test_fast_track_coordinator.py" -v

To inspect a plan:

    python -c "import json; from tools.shared_ai_core.fast_track_coordinator import build_execution_blueprint; p=json.load(open('tools/shared_ai_core/portfolio_12x6.json', encoding='utf-8')); print(json.dumps(build_execution_blueprint(p), indent=2))"

## Evidence boundary

IMPLEMENTED IN SOURCE means the coordinator and tests have been authored in this branch.
Tests must be run before claiming PASS. The parallel callback runner executes only the
caller-supplied screening function. It does not download datasets, run renderers, train
models, start GitHub Actions, use paid services, or validate physical products. No dataset
rights, training, Q1 novelty, scientific result, or physical-product performance is implied.


## Deterministic plan CLI

Generate a machine-readable plan for all 72 product-topic pairs:

    python -m tools.shared_ai_core.run_fast_track_plan --workers 12 --output runs/pui89_fast_track/plan.json

The CLI defaults to 12 workers and accepts 1–72. Use `--workers 72` to request the full workstream concurrency ceiling; reduce it when local CPU or memory is constrained. This command emits a plan only. It does not execute screening callbacks, download datasets, approve rights, render, train, or validate products. The output explicitly records `PLAN_GENERATED_NOT_EXECUTED`.

A dedicated test module covers 72-pair coverage, 12/60 lane counts, exact canonical product names, topic-owner consistency, owner/applicability matching, worker limits, isolated screening failures and execution gates. Tests are authored; execution remains NOT YET VERIFIED.


## Parallel evidence-readiness screening

Run a fail-closed screen across all 72 product-topic packets:

    python -m tools.shared_ai_core.screen_fast_track --workers 72 --output runs/pui89_fast_track/screening_report.json

Optional input manifest: `runs/pui89_fast_track/evidence_manifest.json`. It must use this shape:

    {
      "workstreams": {
        "WS-01-C01": {
          "approvals": {
            "rights_approved": true,
            "provenance_verified": true,
            "privacy_screened": true,
            "dataset_hash_verified": true,
            "ground_truth_method_approved": true
          },
          "evidence_refs": {
            "rights_approved": "internal-review-reference",
            "provenance_verified": "internal-review-reference",
            "privacy_screened": "internal-review-reference",
            "dataset_hash_verified": "internal-review-reference",
            "ground_truth_method_approved": "internal-review-reference"
          }
        }
      }
    }

A missing manifest or missing gate evidence remains blocked. A complete manifest is only
a declaration requiring independent verification; it does not authorize training. The
runner screens all 72 packets concurrently, keeps the 60 cross-product adaptations in
their own review lane, and writes a deterministic-order JSON report atomically. It does
not download data, verify external licence terms or file bytes, create labels, train, or
validate physical products. The test suite is authored but must be run before claiming PASS.


## Evidence-intake queue template

Generate a structured evidence-intake queue for every product-topic pair:

    python -m tools.shared_ai_core.prepare_fast_track_intake --output runs/pui89_fast_track/evidence_intake_queue.json

The queue contains all 72 workstreams, carries each topic's declared scope and
automatic-ground-truth strategy, and creates five evidence requests per workstream:
rights, provenance, privacy, file-level SHA-256, and topic-specific ground-truth method.
Each gate starts as NOT_REVIEWED with no approval and no evidence references.
The 12 owner-product lanes enter evidence collection; the 60 cross-product lanes remain
ADAPTATION_REVIEW_REQUIRED. The queue is a template, not evidence: it does not discover
or download datasets, approve licences, verify file hashes, or authorize training.

Tests:

    python -m unittest tools.shared_ai_core.tests.test_prepare_fast_track_intake -v

