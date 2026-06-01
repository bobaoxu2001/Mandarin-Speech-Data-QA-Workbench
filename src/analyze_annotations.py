"""Analyze Mandarin speech QA annotations.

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
SYNTHETIC_DATA_PATH = ROOT / "data" / "sample_audio_annotations.jsonl"
PUBLIC_DATA_PATH = ROOT / "public_data_extension" / "real_audio_review_sample.jsonl"
OUTPUT_DIR = ROOT / "output"
SUMMARY_PATH = OUTPUT_DIR / "annotation_summary.csv"

SYNTHETIC_REQUIRED_FIELDS = {
    "audio_id",
    "language",
    "speaker_profile",
    "accent_or_dialect_background",
    "recording_condition",
    "task_type",
    "transcript_original",
    "transcript_corrected",
    "english_translation",
    "error_types",
    "severity",
    "pronunciation_notes",
    "prosody_notes",
    "accent_or_dialect_notes",
    "audio_quality_notes",
    "ambiguity_notes",
    "cultural_or_context_notes",
    "reviewer_confidence",
    "final_quality_score",
    "reviewer_decision",
    "recommended_action",
}

PUBLIC_REQUIRED_FIELDS = {
    "source_dataset",
    "source_license",
    "clip_id_or_local_path",
    "locale",
    "speaker_metadata_if_available",
    "original_sentence",
    "normalized_transcript",
    "transcript_review_notes",
    "pronunciation_review_notes",
    "prosody_review_notes",
    "accent_or_variation_notes",
    "audio_quality_notes",
    "noise_or_recording_condition",
    "reviewer_confidence",
    "final_quality_score",
    "reviewer_decision",
    "recommended_action",
    "audio_review_status",
    "local_audio_played",
    "listening_review_summary",
    "review_limitations",
}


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


def validate_cases(cases: list[dict], required_fields: set[str], label: str) -> None:
    for index, case in enumerate(cases, start=1):
        missing = sorted(required_fields - set(case))
        if missing:
            raise ValueError(
                f"{label} case {index} is missing required fields: {', '.join(missing)}"
            )


def normalize_synthetic_case(case: dict) -> dict:
    return {
        "dataset_group": "synthetic",
        "case_id": case["audio_id"],
        "reviewer_decision": case["reviewer_decision"],
        "reviewer_confidence": float(case["reviewer_confidence"]),
        "final_quality_score": float(case["final_quality_score"]),
        "severity": case["severity"],
        "error_types": case.get("error_types", []),
    }


def infer_public_error_types(case: dict) -> list[str]:
    tags: list[str] = ["public_dataset_review"]
    notes = " ".join(
        [
            case.get("transcript_review_notes", ""),
            case.get("pronunciation_review_notes", ""),
            case.get("prosody_review_notes", ""),
            case.get("accent_or_variation_notes", ""),
            case.get("audio_quality_notes", ""),
            case.get("noise_or_recording_condition", ""),
        ]
    ).lower()

    keyword_tags = {
        "number": "number_or_date_normalization",
        "digit": "number_or_date_normalization",
        "date": "number_or_date_normalization",
        "named entity": "named_entity",
        "accent": "accent_or_variation",
        "tone": "pronunciation_or_tone",
        "pronunciation": "pronunciation_or_tone",
        "prosody": "prosody_review",
        "audio": "audio_quality",
        "noise": "audio_quality",
        "second-review": "second_review_risk",
        "unclear": "ambiguity_or_low_confidence",
    }
    for keyword, tag in keyword_tags.items():
        if keyword in notes and tag not in tags:
            tags.append(tag)
    return tags


def normalize_public_case(case: dict, index: int) -> dict:
    return {
        "dataset_group": "public_common_voice",
        "case_id": f"PUBLIC_{index:03d}",
        "reviewer_decision": case["reviewer_decision"],
        "reviewer_confidence": float(case["reviewer_confidence"]),
        "final_quality_score": float(case["final_quality_score"]),
        "severity": "public_review",
        "error_types": infer_public_error_types(case),
        "audio_review_status": case["audio_review_status"],
    }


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
        dataset_counts = Counter(case["dataset_group"] for case in cases)
        public_status_counts = Counter(
            case["audio_review_status"]
            for case in cases
            if case["dataset_group"] == "public_common_voice"
        )
        severity_counts = Counter(case["severity"] for case in cases)
        low_confidence_cases = [
            case["case_id"] for case in cases if float(case["reviewer_confidence"]) < 0.85
        ]
        second_review_cases = [
            case["case_id"]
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
        writer.writerow(
            {
                "metric": "completed_local_review_count",
                "value": public_status_counts.get("completed_local_review", 0),
                "notes": "Public dataset cases with documented local playback review",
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

        for dataset_group, count in dataset_counts.most_common():
            writer.writerow(
                {
                    "metric": f"dataset_group::{dataset_group}",
                    "value": count,
                    "notes": "Synthetic vs public dataset extension",
                }
            )

        for status, count in public_status_counts.most_common():
            writer.writerow(
                {
                    "metric": f"audio_review_status::{status}",
                    "value": count,
                    "notes": "Public dataset audio review status",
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
                    "notes": "Annotation or inferred public-review category",
                }
            )


def print_report(cases: list[dict], error_counts: Counter) -> None:
    decision_counts = Counter(case["reviewer_decision"] for case in cases)
    dataset_counts = Counter(case["dataset_group"] for case in cases)
    public_status_counts = Counter(
        case["audio_review_status"]
        for case in cases
        if case["dataset_group"] == "public_common_voice"
    )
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

    print("\nCount by dataset group:")
    for dataset_group, count in dataset_counts.most_common():
        print(f"- {dataset_group}: {count}")

    print("\nCount by reviewer decision:")
    for decision, count in decision_counts.most_common():
        print(f"- {decision}: {count}")

    print("\nCount by public audio review status:")
    for status, count in public_status_counts.most_common():
        print(f"- {status}: {count}")

    print("\nCount by error type:")
    for error_type, count in error_counts.most_common():
        print(f"- {error_type}: {count}")

    print("\nLow-confidence cases (< 0.85):")
    for case in low_confidence:
        print(
            f"- {case['case_id']}: confidence={case['reviewer_confidence']}, "
            f"decision={case['reviewer_decision']}"
        )

    print("\nCases requiring second review:")
    for case in second_review:
        print(
            f"- {case['case_id']}: confidence={case['reviewer_confidence']}, "
            f"score={case['final_quality_score']}, issue={', '.join(case['error_types'])}"
        )

    print("\nMost frequent error categories:")
    for error_type, count in error_counts.most_common(10):
        print(f"- {error_type}: {count}")

    print(f"\nSummary table exported to: {SUMMARY_PATH}")


def main() -> None:
    synthetic_cases = load_cases(SYNTHETIC_DATA_PATH)
    public_cases = load_cases(PUBLIC_DATA_PATH)
    validate_cases(synthetic_cases, SYNTHETIC_REQUIRED_FIELDS, "synthetic")
    validate_cases(public_cases, PUBLIC_REQUIRED_FIELDS, "public")

    combined_cases = [
        *(normalize_synthetic_case(case) for case in synthetic_cases),
        *(normalize_public_case(case, index) for index, case in enumerate(public_cases, start=1)),
    ]
    error_counts = count_error_types(combined_cases)
    write_summary(combined_cases, error_counts)
    print_report(combined_cases, error_counts)


if __name__ == "__main__":
    main()
