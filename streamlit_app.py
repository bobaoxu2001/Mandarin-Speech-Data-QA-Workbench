from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import streamlit as st


ROOT = Path(__file__).resolve().parent
SYNTHETIC_DATA_PATH = ROOT / "data" / "sample_audio_annotations.jsonl"
PUBLIC_DATA_PATH = ROOT / "public_data_extension" / "real_audio_review_sample.jsonl"


@st.cache_data
def load_jsonl(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def public_note_categories(case: dict) -> list[str]:
    categories = ["public_dataset_review"]
    fields = [
        "transcript_review_notes",
        "pronunciation_review_notes",
        "prosody_review_notes",
        "accent_or_variation_notes",
        "audio_quality_notes",
        "noise_or_recording_condition",
    ]
    text = " ".join(case.get(field, "") for field in fields).lower()
    mapping = {
        "number": "number/date normalization",
        "digit": "number/date normalization",
        "date": "number/date normalization",
        "named entity": "named entity",
        "accent": "accent/variation",
        "tone": "pronunciation/tone",
        "pronunciation": "pronunciation/tone",
        "prosody": "prosody",
        "audio": "audio quality",
        "noise": "audio quality",
        "unclear": "ambiguity",
    }
    for keyword, category in mapping.items():
        if keyword in text and category not in categories:
            categories.append(category)
    return categories


def flatten_categories(cases: list[dict], public_view: bool = False) -> Counter:
    counter: Counter = Counter()
    for case in cases:
        if "error_types" in case:
            counter.update(case["error_types"])
        elif public_view:
            counter.update(public_note_categories(case))
    return counter


def decision_distribution(cases: list[dict]) -> Counter:
    return Counter(case["reviewer_decision"] for case in cases)


def accent_options(cases: list[dict]) -> list[str]:
    options = set()
    for case in cases:
        if "accent_or_dialect_background" in case:
            options.add(case["accent_or_dialect_background"])
        elif "accent_or_variation_notes" in case:
            options.add(case["accent_or_variation_notes"])
    return sorted(options)


def audio_review_status_options(cases: list[dict]) -> list[str]:
    return sorted(
        {
            case["audio_review_status"]
            for case in cases
            if "audio_review_status" in case
        }
    )


def case_score(case: dict) -> float:
    return float(case["final_quality_score"])


def case_confidence(case: dict) -> float:
    return float(case["reviewer_confidence"])


def resolve_audio_path(reference: str) -> Path:
    path = Path(reference)
    if path.is_absolute():
        return path
    return ROOT / reference


def synthetic_case_label(case: dict) -> str:
    return f"{case['audio_id']} | {case['reviewer_decision']} | score {case['final_quality_score']}"


def public_case_label(index: int, case: dict) -> str:
    return (
        f"PUBLIC_{index:03d} | {case['reviewer_decision']} | "
        f"score {case['final_quality_score']}"
    )


def main() -> None:
    st.set_page_config(
        page_title="Mandarin Speech Data QA Workbench",
        layout="wide",
    )

    synthetic_cases = load_jsonl(SYNTHETIC_DATA_PATH)
    public_cases = load_jsonl(PUBLIC_DATA_PATH)

    view_mode = st.sidebar.radio(
        "Dataset view",
        ["Synthetic QA Cases", "Public Dataset Review Cases", "Combined View"],
    )

    if view_mode == "Synthetic QA Cases":
        cases = synthetic_cases
        public_view = False
    elif view_mode == "Public Dataset Review Cases":
        cases = public_cases
        public_view = True
    else:
        cases = synthetic_cases + public_cases
        public_view = False

    error_counts = flatten_categories(cases, public_view=True)
    decisions = decision_distribution(cases)

    st.title("Mandarin Speech Data QA Workbench")
    st.caption(
        "Portfolio workflow for Mandarin speech/audio QA, combining controlled synthetic "
        "coverage with a lightweight public-data review extension for Mozilla Common Voice."
    )

    metric_cols = st.columns(4)
    metric_cols[0].metric("Total cases", len(cases))
    metric_cols[1].metric(
        "Average score",
        f"{sum(case_score(case) for case in cases) / len(cases):.2f}",
    )
    metric_cols[2].metric(
        "Second-review queue",
        sum(1 for case in cases if case["reviewer_decision"] == "Needs second review"),
    )
    metric_cols[3].metric(
        "Low-confidence cases",
        sum(1 for case in cases if case_confidence(case) < 0.85),
    )

    st.sidebar.header("Filters")
    selected_decisions = st.sidebar.multiselect(
        "Reviewer decision",
        options=sorted(decisions),
        default=sorted(decisions),
    )
    selected_categories = st.sidebar.multiselect(
        "Error / review category",
        options=sorted(error_counts),
    )
    selected_accents = st.sidebar.multiselect(
        "Accent / dialect background",
        options=accent_options(cases),
    )
    selected_audio_statuses = st.sidebar.multiselect(
        "Public audio review status",
        options=audio_review_status_options(cases),
    )

    filtered_cases = []
    for case in cases:
        if case["reviewer_decision"] not in selected_decisions:
            continue
        categories = (
            case.get("error_types", [])
            if "error_types" in case
            else public_note_categories(case)
        )
        if selected_categories and not set(selected_categories).intersection(categories):
            continue
        accent_value = case.get(
            "accent_or_dialect_background",
            case.get("accent_or_variation_notes", ""),
        )
        if selected_accents and accent_value not in selected_accents:
            continue
        if selected_audio_statuses:
            if case.get("audio_review_status") not in selected_audio_statuses:
                continue
        filtered_cases.append(case)

    dist_col, err_col = st.columns(2)
    with dist_col:
        st.subheader("Decision Distribution")
        st.bar_chart(dict(decision_distribution(filtered_cases)))
    with err_col:
        st.subheader("Error / Review Category Distribution")
        st.bar_chart(dict(flatten_categories(filtered_cases, public_view=True).most_common(15)))

    st.subheader("Low-Confidence Review Queue")
    low_confidence = [
        case
        for case in filtered_cases
        if case_confidence(case) < 0.85
        or case["reviewer_decision"] == "Needs second review"
    ]
    if low_confidence:
        st.dataframe(
            [
                {
                    "case_id": case.get("audio_id", case.get("clip_id_or_local_path", "public_case")),
                    "decision": case["reviewer_decision"],
                    "confidence": case["reviewer_confidence"],
                    "score": case["final_quality_score"],
                    "severity": case.get("severity", "public_review"),
                    "audio_review_status": case.get("audio_review_status", "synthetic_case"),
                }
                for case in low_confidence
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No low-confidence cases in the current filter.")

    st.subheader("Annotation Case Browser")
    case_labels = []
    for index, case in enumerate(filtered_cases, start=1):
        if "audio_id" in case:
            case_labels.append(synthetic_case_label(case))
        else:
            case_labels.append(public_case_label(index, case))

    if not case_labels:
        st.warning("No cases match the current filters.")
        return

    selected_label = st.selectbox("Select case", case_labels)
    selected_case = filtered_cases[case_labels.index(selected_label)]

    if "audio_id" in selected_case:
        left, right = st.columns(2)
        with left:
            st.markdown("#### Original Transcript")
            st.write(selected_case["transcript_original"])
        with right:
            st.markdown("#### Corrected Transcript")
            st.write(selected_case["transcript_corrected"])

        st.markdown("#### English Translation")
        st.write(selected_case["english_translation"])

        detail_cols = st.columns(3)
        detail_cols[0].metric("Reviewer confidence", selected_case["reviewer_confidence"])
        detail_cols[1].metric("Final quality score", selected_case["final_quality_score"])
        detail_cols[2].metric("Severity", selected_case["severity"])

        st.markdown("#### Review Notes")
        st.write(f"**Pronunciation:** {selected_case['pronunciation_notes']}")
        st.write(f"**Prosody:** {selected_case['prosody_notes']}")
        st.write(f"**Accent / dialect:** {selected_case['accent_or_dialect_notes']}")
        st.write(f"**Audio quality:** {selected_case['audio_quality_notes']}")
        st.write(f"**Ambiguity:** {selected_case['ambiguity_notes']}")
        st.write(f"**Cultural/context:** {selected_case['cultural_or_context_notes']}")
        st.write(f"**Recommended action:** {selected_case['recommended_action']}")
    else:
        st.markdown("#### Public Dataset Source")
        st.write(f"**Dataset:** {selected_case['source_dataset']}")
        st.write(f"**License:** {selected_case['source_license']}")
        st.write(f"**Locale:** {selected_case['locale']}")
        st.write(f"**Clip reference:** `{selected_case['clip_id_or_local_path']}`")
        st.write(f"**Speaker metadata:** {selected_case['speaker_metadata_if_available']}")
        st.write(f"**Audio review status:** `{selected_case['audio_review_status']}`")
        st.write(f"**Local audio played:** {selected_case['local_audio_played']}")

        audio_path = resolve_audio_path(selected_case["clip_id_or_local_path"])
        if audio_path.exists():
            st.audio(str(audio_path))
        else:
            st.info(
                "Audio files are not committed to keep the repo lightweight. "
                "Download Common Voice locally and regenerate the manifest to enable playback."
            )

        left, right = st.columns(2)
        with left:
            st.markdown("#### Original Sentence")
            st.write(selected_case["original_sentence"])
        with right:
            st.markdown("#### Normalized Transcript")
            st.write(selected_case["normalized_transcript"])

        detail_cols = st.columns(3)
        detail_cols[0].metric("Reviewer confidence", selected_case["reviewer_confidence"])
        detail_cols[1].metric("Final quality score", selected_case["final_quality_score"])
        detail_cols[2].metric("Decision", selected_case["reviewer_decision"])

        st.markdown("#### Public Review Notes")
        st.write(f"**Transcript:** {selected_case['transcript_review_notes']}")
        st.write(f"**Pronunciation:** {selected_case['pronunciation_review_notes']}")
        st.write(f"**Prosody:** {selected_case['prosody_review_notes']}")
        st.write(f"**Accent / variation:** {selected_case['accent_or_variation_notes']}")
        st.write(f"**Audio quality:** {selected_case['audio_quality_notes']}")
        st.write(f"**Recording condition:** {selected_case['noise_or_recording_condition']}")
        st.write(f"**Listening summary:** {selected_case['listening_review_summary']}")
        st.write(f"**Review limitations:** {selected_case['review_limitations']}")
        st.write(f"**Recommended action:** {selected_case['recommended_action']}")


if __name__ == "__main__":
    main()
