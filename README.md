# Mandarin Speech Data QA Workbench

Structured reviewer workflow for Mandarin speech/audio data quality evaluation, designed for AI voice model training and multilingual audio annotation tasks.

## Project Snapshot

| Area | What This Repo Includes |
| --- | --- |
| Controlled QA coverage | 30 synthetic controlled QA cases |
| Public dataset workflow | 15 Common Voice public-data review templates |
| Completed audio reviews | 5 completed local audio reviews documented without raw audio uploads |
| Analysis tooling | Python JSONL validation + summary analysis |
| Review dashboard | Streamlit dashboard with dataset/status filters |
| Data responsibility | Responsible license/data handling with no proprietary or raw audio committed |

## Recruiter Quick View

- Demonstrates Mandarin speech judgment across transcription fidelity, ambiguity, and spoken meaning.
- Shows transcription and pronunciation QA practices for Mandarin/Chinese speech samples.
- Covers prosody, accent variation, audio quality, noisy speech, and reviewer confidence.
- Adds a public dataset workflow using Mozilla Common Voice with responsible license and data handling.

## Why This Matters

AI voice systems depend on high-quality speech data. Mandarin speech QA is especially sensitive because tone, accent variation, code-switching, word boundaries, politeness, pragmatic meaning, and noisy recording conditions can all change how an utterance should be transcribed or interpreted.

This project demonstrates how a human reviewer can evaluate synthetic Mandarin/English speech cases with consistent annotation rules, clear escalation criteria, and measurable QA outputs.

## Problem Statement

Speech datasets often contain more than clean sentences. Realistic audio review must handle:

- Mandarin transcription accuracy
- Pronunciation quality and tone confusion
- Intonation, rhythm, stress, emotion, and prosody
- Accent and regional variation
- Chinese/English code-switching
- Noisy, muffled, low-volume, or overlapping speech
- Fillers, pauses, repetitions, false starts, and unclear word boundaries
- Ambiguous spoken meaning and pragmatic intent
- Consistent reviewer decisions for human-in-the-loop QA

## What The Workbench Evaluates

The workbench evaluates whether a speech sample is suitable for AI training data, needs transcript revision, should receive a second human review, or should be rejected. It separates language understanding from audio quality, and it treats regional Mandarin variation as useful speaker diversity rather than an automatic defect.

## Data Design

The dataset contains 30 synthetic but realistic Mandarin/English annotation cases in `data/sample_audio_annotations.jsonl`. The cases cover:

- Standard Mandarin, clean audio
- Mild regional accent
- Southern and northern accent features
- Mandarin-English code-switching
- Noisy background and low-quality speech
- Overlapping speakers
- Fillers, disfluencies, repetitions, and false starts
- Emotional tone, sarcasm, and intonation mismatch
- Mispronunciation and tone confusion
- Named entities, homophones, numbers, dates, and addresses
- Voice assistant commands and customer-service speech
- Multi-turn context, ambiguous intent, and partial transcripts

The original 30-case set is synthetic and designed for controlled QA coverage. The project does not use or claim access to proprietary audio data.

## Public Dataset Extension

The folder `public_data_extension/` adds a public-data-backed review workflow for Mozilla Common Voice Chinese (China), `zh-CN`.

Common Voice is used because it provides public speech recordings and transcripts suitable for speech recognition, voice technology research, and reviewer calibration. Mozilla Data Collective documents the Chinese (China) Common Voice Scripted Speech dataset under Creative Commons Zero v1.0 Universal, `CC0-1.0`.

This extension keeps the project lightweight and responsible:

- Raw audio clips are not committed to GitHub.
- The repo includes 30 synthetic controlled QA cases, 15 public-data review templates, and 5 locally reviewed Common Voice-style cases documented without committing raw audio.
- The public-data examples include metadata, local clip path placeholders, review status, listening summaries, review limitations, and reproducible download/sample instructions.
- `src/prepare_common_voice_sample.py` can regenerate a 15-case local review manifest from a downloaded `validated.tsv`.
- Synthetic and public dataset examples are clearly separated.
- License, source, limitations, and responsible use are documented in `public_data_extension/license_notes.md`.

This improves the project's relevance to AI Tutor - Chinese work because it moves beyond controlled examples into a workflow for real public Mandarin/Chinese voice clips, where reviewers must judge transcription accuracy, pronunciation, accent variation, prosody, noisy recordings, confidence, and audio quality.

## Annotation Schema

Each case includes:

- `audio_id`
- `language`
- `speaker_profile`
- `accent_or_dialect_background`
- `recording_condition`
- `task_type`
- `transcript_original`
- `transcript_corrected`
- `english_translation`
- `error_types`
- `severity`
- `pronunciation_notes`
- `prosody_notes`
- `accent_or_dialect_notes`
- `audio_quality_notes`
- `ambiguity_notes`
- `cultural_or_context_notes`
- `reviewer_confidence`
- `final_quality_score`
- `reviewer_decision`
- `recommended_action`

The companion file `data/reviewer_decisions.csv` provides a compact decision table for quick review.

## QA Rubric

The rubric in `docs/qa_rubric.md` scores each sample from 1 to 5 across:

- Transcription accuracy
- Pronunciation clarity
- Prosody capture
- Accent/dialect handling
- Audio quality
- Annotation consistency
- Contextual interpretation

Final decisions use this logic:

- `Accept`: High-quality sample with no material issues.
- `Accept with minor notes`: Usable sample with light notes or normalization.
- `Revise transcript`: Audio is usable but transcript correction is required.
- `Needs second review`: Low confidence, ambiguity, overlap, or pragmatic interpretation risk.
- `Reject audio sample`: Audio is too degraded or unsuitable for the intended dataset.

## Reviewer Workflow

The workflow in `docs/reviewer_workflow.md` follows a human-in-the-loop review pattern:

1. Inspect metadata and task context.
2. Listen for global meaning and audio quality.
3. Compare original vs corrected transcript.
4. Add pronunciation, prosody, accent, audio, ambiguity, and cultural notes.
5. Assign severity, confidence, quality score, and final decision.
6. Escalate uncertain or high-risk cases for second review.

## Example Case

```json
{
  "audio_id": "MSQA_008",
  "task_type": "Voice message",
  "recording_condition": "Noisy background with train announcement and crowd noise",
  "transcript_original": "我已经到站了，你在出口等我。",
  "transcript_corrected": "我已经到站了，你在 A 出口等我。",
  "error_types": ["omission", "background_noise", "named_entity"],
  "severity": "major",
  "reviewer_confidence": 0.78,
  "final_quality_score": 3.2,
  "reviewer_decision": "Revise transcript",
  "recommended_action": "Revise transcript and flag as noisy-location sample for robustness training."
}
```

This case shows why Mandarin audio QA cannot rely on text similarity alone. The omitted `A` changes the meeting location, and the reviewer must connect acoustic masking, transcript correction, and downstream data risk.

## Dashboard And Analysis Features

`src/analyze_annotations.py` loads the synthetic JSONL file and the public-data review JSONL file, then reports:

- Total cases
- Average quality score
- Count by dataset group
- Count by reviewer decision
- Count by error or review category
- Low-confidence cases
- Cases requiring second review
- Most frequent error categories
- Exported summary table at `output/annotation_summary.csv`

`streamlit_app.py` provides an optional dashboard to:

- Switch between `Synthetic QA Cases`, `Public Dataset Review Cases`, and `Combined View`
- Browse annotation cases
- Filter by reviewer decision
- Filter by error or review category
- Filter by accent/dialect category
- Compare original vs corrected transcript
- Compare Common Voice original sentence vs normalized transcript
- Review public dataset source, license, clip reference, and local audio availability
- Review pronunciation, prosody, audio-quality, ambiguity, and cultural notes
- View summary metrics
- View error and decision distributions
- Inspect the low-confidence review queue

## Key Takeaways

- Mandarin speech QA needs linguistic, acoustic, cultural, and contextual judgment.
- Accent variation should be annotated carefully without treating it as a defect.
- Code-switching and named entities need consistent formatting rules.
- Prosody can change intent, especially for questions, commands, emotion, and sarcasm.
- Low-confidence and ambiguous cases should move through a second-review queue.

## Relevance To xAI AI Tutor - Chinese

This portfolio project is relevant to an AI Tutor - Chinese role because it demonstrates:

- Mandarin native speech judgment
- English fluency and bilingual Chinese/English review
- Transcription QA and correction
- Accent and pronunciation sensitivity
- Prosody, emotion, rhythm, and audio-quality feedback
- Ambiguity handling for spoken meaning
- Consistent independent reviewer decisions
- AI training data quality mindset

This is a synthetic portfolio-grade workflow. It does not claim prior work with xAI, Grok, or proprietary xAI data, and it does not overstate production audio model training experience.

## Skills Demonstrated

- Mandarin speech and transcription evaluation
- Audio annotation schema design
- Human-in-the-loop QA workflow design
- Error taxonomy development
- Reviewer calibration and decision logic
- Python data analysis with JSONL and CSV
- Streamlit dashboard prototyping
- Technical writing for AI data quality projects

## How To Run Locally

Create a virtual environment if desired, then install the dashboard dependency:

```bash
pip install -r requirements.txt
```

Run the analysis script:

```bash
python3 src/analyze_annotations.py
```

Run the Streamlit dashboard:

```bash
streamlit run streamlit_app.py
```

The analysis script writes `output/annotation_summary.csv`.

Prepare a local Common Voice sample after downloading the dataset:

```bash
python3 src/prepare_common_voice_sample.py /path/to/cv-corpus-*/zh-CN --sample-size 15
```

You can also pass the TSV directly:

```bash
python3 src/prepare_common_voice_sample.py /path/to/validated.tsv --sample-size 15
```

See `public_data_extension/download_instructions.md` for details.

## Project Structure

```text
mandarin-speech-data-qa-workbench/
  README.md
  data/
    sample_audio_annotations.jsonl
    reviewer_decisions.csv
  docs/
    annotation_guidelines.md
    qa_rubric.md
    error_taxonomy.md
    reviewer_workflow.md
    case_studies.md
  public_data_extension/
    README.md
    data_dictionary.md
    selected_cases_manifest.csv
    real_audio_review_sample.jsonl
    download_instructions.md
    license_notes.md
  src/
    analyze_annotations.py
    prepare_common_voice_sample.py
  streamlit_app.py
  requirements.txt
  screenshots/
    README.md
  portfolio_summary.md
```

## Limitations And Responsible Framing

- The original 30-case dataset is synthetic and intended for controlled portfolio demonstration.
- The public dataset extension is designed for Mozilla Common Voice Chinese (China), but raw audio is not committed.
- No xAI, Grok, private, scraped, or proprietary data is included.
- The project demonstrates reviewer workflow design and speech data QA judgment, not deployed production model training.
- The dashboard plays public dataset audio only when local Common Voice clips exist on the user's machine.
- Real deployment would require actual audio files, privacy review, inter-annotator agreement measurement, and calibration across multiple reviewers.
