# Shared AI Core Runtime — portfolio implementation tranche

This tranche adds reusable, standard-library-only building blocks for the six-product,
12-topic portfolio. It is designed for fast replication: one shared implementation,
topic-specific configuration and evidence, not 72 copied codebases.

## Portfolio scope

- 6 product identities
- 12 canonical research topics
- 72 product-topic workstreams in the portfolio register
- Machine-readable register: \`portfolio_12x6.json\`
- Runtime: \`shared_runtime.py\`

## Modules delivered

| Capability | Implementation | What it does not claim |
|---|---|---|
| Label validator | \`validate_labels\` | Does not prove physical truth or legal provenance |
| Training runner gate | \`training_preflight\` | Creates a gated plan only; never launches training |
| LoRA / PEFT | \`lora_plan\` | Configuration plan only; no adapter trained |
| Sensor fusion | \`align_streams\` | Nearest-timestamp matching only; no calibration/transform/interpolation |
| Temporal AI | \`temporal_windows\` | Sequence windowing only; no temporal model trained |
| OOD screening | \`robust_ood_score\` | Robust-z screening only; no calibrated threshold/probability |
| Edge deployment | \`edge_package_manifest\` | Package preflight only; no export, device deployment or benchmark |
| Safety controller | \`safety_interlock\` | Pure decision function; no actuator/PLC/watchdog hardware |
| Evaluation | \`evaluate_classification\` | Metrics computation only; no independent validation or acceptance criteria |

## Run tests

From repository root:

\`\`\`bash
python -m unittest tools.shared_ai_core.test_shared_runtime -v
python -m unittest tools.shared_ai_core.test_synthetic_vertical_slice -v
\`\`\`

Tests are committed as source but have **NOT YET BEEN RUN in this GitHub change**.
Do not infer a PASS from the presence of test files.

## Usage examples

\`\`\`python
from tools.shared_ai_core.shared_runtime import (
    portfolio_matrix, validate_labels, training_preflight,
    lora_plan, align_streams, temporal_windows, robust_ood_score,
    edge_package_manifest, safety_interlock, evaluate_classification,
)

print(portfolio_matrix()["workstream_count"])  # 72

# Only deterministic/measured/simulator-derived labels are admissible.
label_check = validate_labels(label_rows)

# Explicit approvals are required. This returns a plan; it does not train.
plan = training_preflight(
    dataset_manifest=manifest_path, model_card=model_card_path,
    topic_id="S01", rights_approved=False, privacy_approved=False,
    origin_control_approved=False, split_approved=False,
)

# Safety decision is fail-closed; it does not actuate hardware.
decision = safety_interlock(
    sensors_healthy=sensors_ok, watchdog_healthy=watchdog_ok,
    emergency_stop=estop, within_operating_limits=limits_ok,
    command_valid=command_ok,
)
\`\`\`

## Stage status after this tranche

- Stages 01–03: existing synthetic vertical-slice prototype; local verification was
  previously recorded for that earlier implementation only.
- Stage 04: training admission/preflight gate implemented; model training NOT RUN.
- Stage 05: LoRA/PEFT plan and policy blockers implemented; no adapter trained.
- Stage 06: timestamp-nearest alignment implemented; sensor calibration and physical
  synchronization NOT VERIFIED.
- Stage 07: sequence-safe temporal windowing implemented; no temporal network trained.
- Stage 08: robust standardized-distance OOD screening implemented; calibration,
  threshold selection and OOD benchmark NOT VERIFIED.
- Stage 09: edge artifact/package manifest preflight implemented; export, target-device
  runtime, latency, memory, power and thermal benchmarks NOT RUN.
- Stage 10: local fail-closed safety decision function implemented; no hardware,
  safety PLC, actuator, watchdog or hazard-analysis validation.
- Stage 11: classification metrics with abstention accounting implemented;
  independent evaluation, statistical confidence intervals and acceptance thresholds
  NOT VERIFIED.

## Non-negotiable gates

1. No human annotation and no pseudo-labels. AI predictions are never ground truth.
2. Unsupported targets remain \`UNKNOWN\`.
3. File-level commercial-use and AI-training rights, privacy, provenance and origin/control
   screening must pass before real data or models are admitted.
4. LoRA is optional and blocked without adaptation rights, a baseline, model hash and
   confirmed compute.
5. Sensor fusion is only used where the topic requires it; timestamp alignment is not
   calibration.
6. OOD scores are not probabilities and cannot independently authorize actions.
7. AI outputs never override a separate local safety mechanism.
8. No paid API/cloud/GPU/services, Kaggle, purchases or unapproved automation.
9. Never promote DOCUMENTED/IMPLEMENTED to TRAINED/TESTED/VALIDATED without actual logs,
   artifacts, target hardware and explicit acceptance evidence.

This tranche increases implementation coverage; it does not make 72 workstreams
trained, tested, validated, physically safe or publication-ready.
