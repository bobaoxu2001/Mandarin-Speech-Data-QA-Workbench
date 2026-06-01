# QA Rubric

Scores use a 1 to 5 scale. A score of 5 means the sample is highly reliable for training or evaluation. A score of 1 means it is unsuitable without major intervention.

## Transcription Accuracy

| Score | Description |
| --- | --- |
| 5 | Transcript fully matches spoken content, including important fillers, pauses, repetitions, and code-switching. |
| 4 | Minor punctuation, spacing, or normalization issue; meaning and wording remain accurate. |
| 3 | One or more correctable omissions, substitutions, or segmentation issues. |
| 2 | Multiple errors affect meaning, speaker turns, named entities, or action-critical content. |
| 1 | Transcript is unreliable or largely unrelated to the speech. |

## Pronunciation Clarity

| Score | Description |
| --- | --- |
| 5 | Clear Mandarin pronunciation with stable tones and high intelligibility. |
| 4 | Minor accent or articulation variation that does not affect understanding. |
| 3 | Noticeable mispronunciation or tone uncertainty, but context supports recovery. |
| 2 | Pronunciation problems materially reduce confidence in the transcript. |
| 1 | Speech is not intelligible enough for reliable review. |

## Prosody Capture

| Score | Description |
| --- | --- |
| 5 | Intonation, stress, emotion, rhythm, and sentence mood are accurately reflected. |
| 4 | Prosody is mostly captured with minor note or punctuation adjustment needed. |
| 3 | Prosody affects meaning and needs reviewer annotation. |
| 2 | Prosody-driven meaning, such as sarcasm or question intent, is uncertain. |
| 1 | Prosody cannot be evaluated due to audio quality or severe ambiguity. |

## Accent/Dialect Handling

| Score | Description |
| --- | --- |
| 5 | Accent variation is accurately recognized and not unfairly penalized. |
| 4 | Accent notes are useful but do not change the transcript. |
| 3 | Accent may affect word boundary, tone, or named-entity confidence. |
| 2 | Accent-driven uncertainty requires second review. |
| 1 | Accent/dialect content is not handled reliably enough for the target dataset. |

## Audio Quality

| Score | Description |
| --- | --- |
| 5 | Clean audio, steady volume, no meaningful noise or overlap. |
| 4 | Mild noise, compression, or reverb with no loss of intelligibility. |
| 3 | Noticeable noise, overlap, low volume, or fast speech; usable with notes. |
| 2 | Audio degradation affects action-critical words or reviewer confidence. |
| 1 | Audio is too degraded, clipped, overlapped, or truncated for reliable use. |

## Annotation Consistency

| Score | Description |
| --- | --- |
| 5 | Decision, severity, notes, and tags align with the rubric and schema. |
| 4 | Minor tag or formatting inconsistency; decision remains sound. |
| 3 | Some disagreement risk; reviewer notes should be clarified. |
| 2 | Decision logic is inconsistent and requires second review. |
| 1 | Annotation is internally contradictory or unusable. |

## Contextual Interpretation

| Score | Description |
| --- | --- |
| 5 | Cultural, domain, and dialogue context are interpreted correctly. |
| 4 | Context is mostly clear with minor note needed. |
| 3 | Context helps disambiguate but should be documented. |
| 2 | Meaning depends on uncertain or missing context. |
| 1 | Context is too ambiguous to support reliable annotation. |

## Final Decision Logic

Use the final decision that best matches the risk level:

- `Accept`: Overall score is usually 4.6 to 5.0, confidence is high, and there are no material corrections.
- `Accept with minor notes`: Overall score is usually 3.7 to 4.7, sample is usable, and issues are minor or informative.
- `Revise transcript`: Audio is usable, but the transcript needs correction for fidelity, formatting, punctuation, speaker turns, or named entities.
- `Needs second review`: Confidence is below 0.85, audio or pragmatic meaning is uncertain, or the sample affects important instructions, entities, medical/logistics content, or dialogue turns.
- `Reject audio sample`: Audio is too corrupted, truncated, overlapped, or ambiguous for the target training set.

The decision should reflect downstream data risk, not just whether a human can guess the intended meaning.
