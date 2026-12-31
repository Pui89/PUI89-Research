            "warning": "Intervals are conditional synthetic-simulator uncertainty only; they do not establish real-world or physical generalization."
        },
        "calibration": calibration_result,
        "unseen_test_labels": sorted({str(label) for label in y_test if label not in classes}),
    }

def run(root: Path, output: Path, authorize: bool):
    if not authorize:
        raise PermissionError("model fitting is gated; rerun with --authorize-synthetic-baseline to acknowledge SYNTHETIC_ONLY evaluation")
    started = time.perf_counter()
    manifest, manifest_sha, rows_by_topic = _load_and_verify(root)
    results = {topic: _score_topic(rows, topic) for topic, rows in rows_by_topic.items()}
    report = {
        "schema_version": "1.0",
        "created_utc": datetime.now(timezone.utc).isoformat(),
        "status": "COMPLETED_SYNTHETIC_CLASSICAL_BASELINE_ONLY",
        "evidence_class": "SYNTHETIC_ONLY",
        "physical_validated": False,
        "model": "topic_specific_classical_and_physics_baselines",
        "manifest_sha256": manifest_sha,
        "dataset_seed": manifest.get("seed"),
        "dataset_record_count": manifest.get("total_records"),
        "topic_count": len(results), "topics": results,
        "limitations": [
            "Classical ML and direct sensor/physics baselines only; no deep-learning weights or model checkpoint.",
            "Simulator/latent/true-state feature fields are excluded from model inputs.",
            "UNKNOWN ground truth remains UNKNOWN and is excluded from supervised scoring; coverage is reported.",
            "Confidence intervals are conditional on independent scenario-group definitions and synthetic scenario sampling.",
            "Synthetic calibration and stress tests do not establish physical validation, real-world performance, novelty or Q1 readiness.",
        ],
        "duration_seconds": round(time.perf_counter() - started, 6),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("reports/benchmarks/pui89_integrated_12topic_baseline.json"))
    parser.add_argument("--authorize-synthetic-baseline", action="store_true",
                        help="acknowledge classical model fitting on SYNTHETIC_ONLY data")
    args = parser.parse_args()
    try:
        report = run(args.dataset_dir, args.output, args.authorize_synthetic_baseline)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, PermissionError) as exc:
        print(json.dumps({"status": "HOLD", "error": str(exc), "training_authorized": False}, ensure_ascii=False))
        return 2
    print(json.dumps({"status": report["status"], "topic_count": report["topic_count"],
                      "output": str(args.output), "evidence_class": report["evidence_class"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())