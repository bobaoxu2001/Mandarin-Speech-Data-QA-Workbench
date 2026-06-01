# Annotation Guidelines

## Purpose

This workbench defines a structured review process for synthetic Mandarin speech/audio data quality evaluation. It is designed to demonstrate how a reviewer can make consistent human-in-the-loop decisions for multilingual voice model training data without claiming access to proprietary production audio.

## Core Review Principles

1. Preserve what was actually spoken.
2. Correct transcription errors without normalizing away meaningful speech behavior.
3. Separate speaker accent from audio or transcription quality.
4. Annotate uncertainty instead of guessing.
5. Escalate cases where ambiguity, low confidence, or audio quality could affect downstream model training.

## Annotation Schema

Each JSONL case contains:

- `audio_id`: Stable sample identifier.
- `language`: Language or bilingual mix, such as `zh-CN` or `zh-CN/en`.
- `speaker_profile`: Synthetic speaker context relevant to review.
- `accent_or_dialect_background`: Accent or regional variation category.
- `recording_condition`: Audio environment and signal condition.
- `task_type`: Speech scenario, such as voice assistant command or customer-service speech.
- `transcript_original`: Initial or model-style transcript.
- `transcript_corrected`: Human-reviewed transcript.
- `english_translation`: Translation for bilingual reviewers and recruiters.
- `error_types`: Structured list of observed issue categories.
- `severity`: `none`, `minor`, `moderate`, or `major`.
- `pronunciation_notes`: Segmental accuracy, tone production, and intelligibility observations.
- `prosody_notes`: Intonation, rhythm, stress, emotion, pause, or pragmatic meaning.
- `accent_or_dialect_notes`: Accent-sensitive interpretation without unfairly penalizing regional speech.
- `audio_quality_notes`: Noise, clipping, compression, overlap, volume, or muffling.
- `ambiguity_notes`: Meaning, intent, word-boundary, homophone, or context uncertainty.
- `cultural_or_context_notes`: Mandarin-specific usage, politeness, colloquial meaning, or domain context.
- `reviewer_confidence`: Reviewer certainty from 0 to 1.
- `final_quality_score`: Overall quality score from 1 to 5.
- `reviewer_decision`: `Accept`, `Accept with minor notes`, `Revise transcript`, `Needs second review`, or `Reject audio sample`.
- `recommended_action`: Concrete next step for data QA.

## Transcript Fidelity

Transcript fidelity asks whether the corrected text matches the spoken words. Reviewers should preserve:

- Fillers such as `嗯`, `呃`, and `那个` when audible.
- Repetitions and false starts when they affect speech realism.
- Audible code-switching and English technical terms.
- Speaker-specific pronunciations when they do not change the intended word.
- Meaningful punctuation that reflects sentence mood or turn boundaries.

Do not silently clean spontaneous speech into written Mandarin if the goal is speech model training.

## Pronunciation Accuracy

Pronunciation review should note:

- Tone confusion that could affect lexical meaning.
- Mispronounced initials or finals.
- Retroflex and non-retroflex contrasts.
- English words embedded in Mandarin.
- Recoverability from context.

Accent is not an error by itself. Mark it only when it creates intelligibility risk or reviewer uncertainty.

## Prosody Quality

Prosody review should capture:

- Question vs command intonation.
- Stress on contrastive words.
- Emotion, frustration, politeness, sarcasm, or hesitation.
- Speech rhythm, pause placement, and restarts.
- Whether punctuation should change to reflect spoken intent.

## Accent Handling

Regional Mandarin variation should be represented respectfully. Southern, northern, southwestern, Cantonese-influenced, and other accent features can be useful for model robustness. A reviewer should avoid converting accent variation into a quality penalty unless it creates actual transcription uncertainty.

## Ambiguity Handling

If an utterance is unclear, reviewers should:

1. Use local context first.
2. Check whether audio quality or pronunciation caused the uncertainty.
3. Mark ambiguity notes explicitly.
4. Escalate when the corrected transcript would require guessing.
5. Avoid hallucinating missing words in truncated or heavily masked audio.

## Decision Labels

- `Accept`: High-quality sample with no material issues.
- `Accept with minor notes`: Usable sample with informative notes or light normalization.
- `Revise transcript`: Transcript needs correction but audio remains usable.
- `Needs second review`: Reviewer confidence is limited or interpretation has material risk.
- `Reject audio sample`: Audio is too degraded or unsuitable for the target dataset.
