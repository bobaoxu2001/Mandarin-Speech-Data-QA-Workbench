"""Analyze synthetic Mandarin speech QA annotations.

This script intentionally uses only the Python standard library so the
core QA checks can run without installing dashboard dependencies.
"""

from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path
from statistics import mean


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "sample_audio_annotations.jsonl"
OUTPUT_DIR = ROOT / "output"
SUMMARY_PATH = OUTPUT_DIR / "annotation_summary.csv"


def load_cases(path: Path) -> list[dict]:
    """Load JSONL annotation cases and fail loudly on malformed lines."""
    cases: list[dict] = []
    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()
            if not line:
                continue
            try:
                cases.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"Invalid JSON on line {line_number}: {exc}") from exc
    return cases


def count_error_types(cases: list[dict]) -> Counter:
    counts: Counter = Counter()
    for case in cases:
        counts.update(case.get("error_types", []))
    return counts


def write_summary(cases: list[dict], error_counts: Counter) -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    with SUMMARY_PATH.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "metric",
                "value",
                "notes",
            ],
        )
        writer.writeheader()

        decision_counts = Counter(case["reviewer_decision"] for case in cases)
        severity_counts = Counter(case["severity"] for case in cases)
        low_confidence_cases = [
            case["audio_id"] for case in cases if float(case["reviewer_confidence"]) < 0.85
        ]
        second_review_cases = [
            case["audio_id"]
            for case in cases
            if case["reviewer_decision"] == "Needs second review"
            or float(case["reviewer_confidence"]) < 0.75
        ]

        writer.writerow({"metric": "total_cases", "value": len(cases), "notes": ""})
        writer.writerow(
            {
                "metric": "average_quality_score",
                "value": f"{mean(float(case['final_quality_score']) for case in cases):.2f}",
                "notes": "Scale: 1 low quality to 5 high quality",
            }
        )
        writer.writerow(
            {
                "metric": "low_confidence_cases",
                "value": len(low_confidence_cases),
                "notes": "; ".join(low_confidence_cases),
            }
        )
        writer.writerow(
            {
                "metric": "second_review_queue",
                "value": len(second_review_cases),
                "notes": "; ".join(second_review_cases),
            }
        )

        for decision, count in decision_counts.most_common():
            writer.writerow(
                {
                    "metric": f"decision::{decision}",
                    "value": count,
                    "notes": "Reviewer final decision",
                }
            )

        for severity, count in severity_counts.most_common():
            writer.writerow(
                {
                    "metric": f"severity::{severity}",
                    "value": count,
                    "notes": "Case severity label",
                }
            )

        for error_type, count in error_counts.most_common():
            writer.writerow(
                {
                    "metric": f"error_type::{error_type}",
                    "value": count,
                    "notes": "Synthetic annotation category",
                }
            )


def print_report(cases: list[dict], error_counts: Counter) -> None:
    decision_counts = Counter(case["reviewer_decision"] for case in cases)
    low_confidence = [
        case for case in cases if float(case["reviewer_confidence"]) < 0.85
    ]
    second_review = [
        case
        for case in cases
        if case["reviewer_decision"] == "Needs second review"
        or float(case["reviewer_confidence"]) < 0.75
    ]

    print("Mandarin Speech Data QA Workbench")
    print("=" * 39)
    print(f"Total cases: {len(cases)}")
    print(
        "Average quality score: "
        f"{mean(float(case['final_quality_score']) for case in cases):.2f}"
    )

    print("\nCount by reviewer decision:")
    for decision, count in decision_counts.most_common():
        print(f"- {decision}: {count}")

    print("\nCount by error type:")
    for error_type, count in error_counts.most_common():
        print(f"- {error_type}: {count}")

    print("\nLow-confidence cases (< 0.85):")
    for case in low_confidence:
        print(
            f"- {case['audio_id']}: confidence={case['reviewer_confidence']}, "
            f"decision={case['reviewer_decision']}"
        )

    print("\nCases requiring second review:")
    for case in second_review:
        print(
            f"- {case['audio_id']}: confidence={case['reviewer_confidence']}, "
            f"score={case['final_quality_score']}, issue={', '.join(case['error_types'])}"
        )

    print("\nMost frequent error categories:")
    for error_type, count in error_counts.most_common(10):
        print(f"- {error_type}: {count}")

    print(f"\nSummary table exported to: {SUMMARY_PATH}")


def main() -> None:
    cases = load_cases(DATA_PATH)
    error_counts = count_error_types(cases)
    write_summary(cases, error_counts)
    print_report(cases, error_counts)


if __name__ == "__main__":
    main()
