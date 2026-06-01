from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import streamlit as st


ROOT = Path(__file__).resolve().parent
DATA_PATH = ROOT / "data" / "sample_audio_annotations.jsonl"


@st.cache_data
def load_cases() -> list[dict]:
    with DATA_PATH.open("r", encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def flatten_error_types(cases: list[dict]) -> Counter:
    counter: Counter = Counter()
    for case in cases:
        counter.update(case["error_types"])
    return counter


def decision_distribution(cases: list[dict]) -> Counter:
    return Counter(case["reviewer_decision"] for case in cases)


def accent_options(cases: list[dict]) -> list[str]:
    return sorted({case["accent_or_dialect_background"] for case in cases})


def main() -> None:
    st.set_page_config(
        page_title="Mandarin Speech Data QA Workbench",
        layout="wide",
    )

    cases = load_cases()
    error_counts = flatten_error_types(cases)
    decisions = decision_distribution(cases)

    st.title("Mandarin Speech Data QA Workbench")
    st.caption(
        "Synthetic portfolio workflow for Mandarin speech/audio QA, transcription review, "
        "pronunciation/prosody evaluation, and human-in-the-loop annotation decisions."
    )

    metric_cols = st.columns(4)
    metric_cols[0].metric("Total cases", len(cases))
    metric_cols[1].metric(
        "Average score",
        f"{sum(float(case['final_quality_score']) for case in cases) / len(cases):.2f}",
    )
    metric_cols[2].metric(
        "Second-review queue",
        sum(1 for case in cases if case["reviewer_decision"] == "Needs second review"),
    )
    metric_cols[3].metric(
        "Low-confidence cases",
        sum(1 for case in cases if float(case["reviewer_confidence"]) < 0.85),
    )

    st.sidebar.header("Filters")
    selected_decisions = st.sidebar.multiselect(
        "Reviewer decision",
        options=sorted(decisions),
        default=sorted(decisions),
    )
    selected_errors = st.sidebar.multiselect(
        "Error type",
        options=sorted(error_counts),
    )
    selected_accents = st.sidebar.multiselect(
        "Accent / dialect background",
        options=accent_options(cases),
    )

    filtered_cases = []
    for case in cases:
        if case["reviewer_decision"] not in selected_decisions:
            continue
        if selected_errors and not set(selected_errors).intersection(case["error_types"]):
            continue
        if selected_accents and case["accent_or_dialect_background"] not in selected_accents:
            continue
        filtered_cases.append(case)

    dist_col, err_col = st.columns(2)
    with dist_col:
        st.subheader("Decision Distribution")
        st.bar_chart(dict(decision_distribution(filtered_cases)))
    with err_col:
        st.subheader("Error Distribution")
        st.bar_chart(dict(flatten_error_types(filtered_cases).most_common(15)))

    st.subheader("Low-Confidence Review Queue")
    low_confidence = [
        case
        for case in filtered_cases
        if float(case["reviewer_confidence"]) < 0.85
        or case["reviewer_decision"] == "Needs second review"
    ]
    if low_confidence:
        st.dataframe(
            [
                {
                    "audio_id": case["audio_id"],
                    "decision": case["reviewer_decision"],
                    "confidence": case["reviewer_confidence"],
                    "score": case["final_quality_score"],
                    "severity": case["severity"],
                }
                for case in low_confidence
            ],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No low-confidence cases in the current filter.")

    st.subheader("Annotation Case Browser")
    case_labels = [
        f"{case['audio_id']} | {case['reviewer_decision']} | score {case['final_quality_score']}"
        for case in filtered_cases
    ]
    if not case_labels:
        st.warning("No cases match the current filters.")
        return

    selected_label = st.selectbox("Select case", case_labels)
    selected_case = filtered_cases[case_labels.index(selected_label)]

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


if __name__ == "__main__":
    main()
