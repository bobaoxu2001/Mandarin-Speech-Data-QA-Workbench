# Reviewer Workflow

## 1. Intake

For each audio sample, review the metadata first:

- Speaker profile
- Accent or dialect background
- Recording condition
- Task type
- Initial transcript

This avoids treating expected regional speech or noisy scenario design as an unexpected defect.

## 2. First-Pass Listening

Listen for the overall utterance before editing text. Identify:

- Main intent
- Speaker count
- Obvious omissions or substitutions
- Audio quality issues
- Emotional or pragmatic tone

Do not correct the transcript during the first pass unless the error is obvious.

## 3. Transcript Fidelity Review

Compare the original transcript against the spoken content:

- Add missing words.
- Correct named entities.
- Preserve code-switching.
- Restore audible fillers, repetitions, and false starts when relevant.
- Adjust punctuation to match command, question, hesitation, or sarcasm.

For speech training data, readable text should not override audio fidelity.

## 4. Pronunciation and Prosody Review

Add notes for:

- Tone confusion
- Mispronunciation
- Accent-sensitive contrasts
- Stress and rhythm
- Emotional tone
- Sarcasm or pragmatic meaning
- Question vs command intonation

These notes help downstream reviewers understand why a transcript is accepted, revised, or escalated.

## 5. Audio Quality Review

Classify the recording condition:

- Clean
- Mildly noisy but usable
- Noisy with masked words
- Overlapped or diarization-sensitive
- Low volume or muffled
- Truncated or unreliable

Audio quality should influence confidence and final decision, especially when action-critical words are affected.

## 6. Ambiguity and Context Review

Document uncertainty when:

- Homophones require context.
- A named entity could have multiple spellings.
- A command is under-specified.
- A word boundary is weak.
- The recording cuts off.
- Sarcasm or emotion changes literal meaning.

If the corrected transcript would require guessing, escalate to second review.

## 7. Scoring

Assign a final quality score from 1 to 5 using the rubric:

- 5: High-quality reference sample.
- 4: Usable sample with minor notes.
- 3: Usable only after revision or with caution.
- 2: Significant uncertainty or quality risk.
- 1: Unsuitable for the intended dataset.

## 8. Decision

Choose one final decision:

- `Accept`
- `Accept with minor notes`
- `Revise transcript`
- `Needs second review`
- `Reject audio sample`

Reviewer confidence below 0.85 should trigger a second look unless the uncertainty is explicitly harmless.

## 9. Consistency Check

Before finalizing, verify:

- Error tags match the notes.
- Severity matches the decision.
- Confidence aligns with ambiguity level.
- Corrected transcript does not add unsupported words.
- Accent notes are descriptive and respectful.
- Recommended action is concrete.

## 10. Human-in-the-Loop QA Loop

Cases marked `Needs second review` should be reviewed by another human reviewer. Disagreements should be resolved by:

1. Re-listening to the disputed span.
2. Checking schema guidance.
3. Separating acoustic uncertainty from language understanding.
4. Recording the final rationale for future reviewer calibration.
