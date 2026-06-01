"""Prepare a small Common Voice Mandarin review sample.

The script reads a downloaded Mozilla Common Voice `validated.tsv` file and
creates lightweight review artifacts without copying audio into this repo.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = ROOT / "public_data_extension"
DEFAULT_LOCALE = "zh-CN"
DEFAULT_LICENSE = "CC0-1.0"
DEFAULT_DATASET = "Mozilla Common Voice Scripted Speech Chinese (China)"


def find_validated_tsv(input_path: Path) -> Path:
    """Accept a TSV file or search a provided directory for validated.tsv."""
    if input_path.is_file():
        if input_path.name != "validated.tsv":
            raise ValueError(
                f"Expected a Common Voice validated.tsv file, got: {input_path}"
            )
        return input_path

    if not input_path.exists():
        raise FileNotFoundError(f"Input path does not exist: {input_path}")

    if input_path.is_dir() and input_path.name == "clips":
        sibling_tsv = input_path.parent / "validated.tsv"
        if sibling_tsv.exists():
            return sibling_tsv
        raise FileNotFoundError(
            "You passed a clips/ folder, but no sibling validated.tsv was found. "
            "Pass the extracted locale folder or the validated.tsv file directly."
        )

    candidates = sorted(input_path.rglob("validated.tsv"))
    if not candidates:
        raise FileNotFoundError(
            "Could not find validated.tsv under the input path. "
            "Pass either the TSV file itself or the extracted Common Voice locale folder."
        )
    if len(candidates) > 1:
        print(
            "Multiple validated.tsv files found; using the first one:\n"
            f"  {candidates[0]}",
            file=sys.stderr,
        )
    return candidates[0]


def read_rows(tsv_path: Path, locale: str) -> list[dict]:
    with tsv_path.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file, delimiter="\t")
        if not reader.fieldnames:
            raise ValueError(f"No TSV header found in {tsv_path}")
        if "sentence" not in reader.fieldnames or "path" not in reader.fieldnames:
            raise ValueError(
                "Common Voice TSV must include at least 'path' and 'sentence' columns."
            )

        rows = []
        for row in reader:
            row_locale = row.get("locale") or locale
            if row_locale == locale:
                rows.append(row)

    if not rows:
        raise ValueError(
            f"No rows found for locale {locale}. Check the TSV release and locale folder."
        )
    return rows


def speaker_metadata(row: dict) -> str:
    parts = []
    for key in ("age", "gender", "accents", "accent", "variant"):
        value = (row.get(key) or "").strip()
        if value:
            parts.append(f"{key}={value}")
    return "; ".join(parts) if parts else "not provided"


def normalize_transcript(sentence: str) -> str:
    """Starter normalization: trim whitespace without changing Chinese content."""
    return " ".join(sentence.strip().split())


def clip_reference(row: dict, tsv_path: Path, clips_dir: Path | None) -> str:
    clip_name = row.get("path", "").strip()
    if not clip_name:
        return "clips/UNKNOWN_CLIP.mp3"

    if clips_dir:
        return str(clips_dir / clip_name)

    inferred = tsv_path.parent / "clips" / clip_name
    return str(inferred)


def make_review_case(row: dict, case_number: int, tsv_path: Path, clips_dir: Path | None, locale: str) -> dict:
    sentence = row["sentence"].strip()
    return {
        "source_dataset": DEFAULT_DATASET,
        "source_license": DEFAULT_LICENSE,
        "clip_id_or_local_path": clip_reference(row, tsv_path, clips_dir),
        "locale": locale,
        "speaker_metadata_if_available": speaker_metadata(row),
        "original_sentence": sentence,
        "normalized_transcript": normalize_transcript(sentence),
        "transcript_review_notes": "Starter case generated from Common Voice metadata; verify transcript against local audio before final use.",
        "pronunciation_review_notes": "Listen for Mandarin tone clarity, initials/finals, and recoverability of any reduced syllables.",
        "prosody_review_notes": "Review read-speech rhythm, pause placement, stress, and sentence-final intonation.",
        "accent_or_variation_notes": "Use speaker metadata if available; otherwise annotate observed accent or Mandarin variation after listening.",
        "audio_quality_notes": "Audio is referenced locally and not copied into the repo; check volume, clipping, noise, and compression.",
        "noise_or_recording_condition": "local Common Voice clip, condition to be reviewed",
        "reviewer_confidence": 0.75,
        "final_quality_score": 3.5,
        "reviewer_decision": "Needs second review",
        "recommended_action": "Open the local clip, complete human QA notes, then update confidence, score, and decision.",
        "audio_review_status": "metadata_only_starter_review",
        "local_audio_played": False,
        "listening_review_summary": "No local audio playback has been documented yet; this generated case is a starter record for human review.",
        "review_limitations": "Final acoustic judgment, pronunciation notes, prosody notes, and audio-quality score require local playback of the Common Voice clip.",
    }


def write_outputs(cases: list[dict], output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    jsonl_path = output_dir / "real_audio_review_sample.jsonl"
    manifest_path = output_dir / "selected_cases_manifest.csv"

    with jsonl_path.open("w", encoding="utf-8") as file:
        for case in cases:
            file.write(json.dumps(case, ensure_ascii=False) + "\n")

    with manifest_path.open("w", encoding="utf-8", newline="") as file:
        fieldnames = [
            "case_id",
            "source_dataset",
            "source_license",
            "locale",
            "clip_id_or_local_path",
            "original_sentence",
            "speaker_metadata_if_available",
            "local_audio_available",
            "reviewer_decision",
            "final_quality_score",
        ]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for index, case in enumerate(cases, start=1):
            clip_path = Path(case["clip_id_or_local_path"])
            writer.writerow(
                {
                    "case_id": f"CV_ZH_{index:03d}",
                    "source_dataset": case["source_dataset"],
                    "source_license": case["source_license"],
                    "locale": case["locale"],
                    "clip_id_or_local_path": case["clip_id_or_local_path"],
                    "original_sentence": case["original_sentence"],
                    "speaker_metadata_if_available": case["speaker_metadata_if_available"],
                    "local_audio_available": clip_path.exists(),
                    "reviewer_decision": case["reviewer_decision"],
                    "final_quality_score": case["final_quality_score"],
                }
            )

    print(f"Wrote {len(cases)} starter review cases:")
    print(f"- {manifest_path}")
    print(f"- {jsonl_path}")
    print("No audio files were copied into the repository.")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Sample Common Voice Mandarin rows from validated.tsv and create "
            "lightweight review artifacts without copying audio."
        )
    )
    parser.add_argument(
        "input_path",
        type=Path,
        help="Path to validated.tsv or an extracted Common Voice folder containing it.",
    )
    parser.add_argument(
        "--sample-size",
        type=int,
        default=15,
        help="Number of rows to sample. Default: 15.",
    )
    parser.add_argument(
        "--locale",
        default=DEFAULT_LOCALE,
        help="Common Voice locale to keep. Default: zh-CN.",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=42,
        help="Random seed for reproducible sampling. Default: 42.",
    )
    parser.add_argument(
        "--clips-dir",
        type=Path,
        default=None,
        help="Optional explicit path to the local clips directory.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Output directory for manifest and JSONL files.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.sample_size <= 0:
        raise ValueError("--sample-size must be a positive integer.")

    tsv_path = find_validated_tsv(args.input_path)
    rows = read_rows(tsv_path, args.locale)

    random.seed(args.seed)
    sample_size = min(args.sample_size, len(rows))
    sampled_rows = random.sample(rows, sample_size)
    cases = [
        make_review_case(row, index, tsv_path, args.clips_dir, args.locale)
        for index, row in enumerate(sampled_rows, start=1)
    ]
    write_outputs(cases, args.output_dir)


if __name__ == "__main__":
    main()
