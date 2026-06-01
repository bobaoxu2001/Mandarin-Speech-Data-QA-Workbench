# Error Taxonomy

This taxonomy defines the error tags used in `data/sample_audio_annotations.jsonl`. The goal is to support consistent reviewer decisions for Mandarin speech/audio QA.

## Transcription Fidelity

- `omission`: Spoken content is missing from the transcript.
- `punctuation`: Punctuation does not reflect the spoken mood, pause, or structure.
- `segmentation`: Utterance or phrase boundaries are incorrect.
- `speaker_attribution`: Speaker turns are merged or assigned incorrectly.
- `token_boundary`: Word or token boundary is unclear or inconsistently represented.
- `unclear_word_boundary`: Fast or connected speech makes boundaries difficult to judge.
- `partial_word`: The sample contains an incomplete or cut-off word.
- `ellipsis`: Transcript needs explicit marking for incomplete speech.

## Speech Behavior

- `filler`: Audible filler such as `嗯` or `呃`.
- `pause_boundary`: Pause placement matters for readability or meaning.
- `repetition`: Repeated word or phrase should be preserved.
- `false_start`: Speaker restarts or abandons an utterance.
- `fast_speech`: Speech rate compresses words or reduces clarity.

## Pronunciation and Prosody

- `mispronunciation`: Pronunciation deviates from expected form but may remain intelligible.
- `tone_confusion_risk`: Tone contour creates risk of lexical confusion.
- `homophone_contrast`: Similar-sounding words must be disambiguated.
- `homophone_ambiguity`: Homophones require context or domain knowledge.
- `intonation_mismatch`: Punctuation or intent does not match spoken intonation.
- `emotion_tone`: Emotional delivery affects interpretation.
- `sarcasm`: Literal transcript does not capture pragmatic meaning.
- `pragmatic_meaning`: Meaning depends on context, tone, or social intent.
- `prosody_annotation`: Prosody must be explicitly noted for QA.

## Accent and Dialect Variation

- `regional_accent_feature`: General regional Mandarin feature.
- `southern_accent_feature`: Southern Mandarin features such as reduced retroflex contrast.
- `northern_rhotacization`: Audible 儿化 or northern rhotic style.
- `colloquial_particle`: Spoken particle should be preserved.
- `colloquial_expression`: Informal phrasing requires contextual interpretation.

Accent tags should not imply low quality by themselves. They identify variation that may matter for multilingual speech model evaluation.

## Bilingual and Named-Entity Challenges

- `code_switching_format`: English terms require consistent spacing, casing, or token treatment.
- `named_entity`: Person, place, assistant name, or organization name is transcription-sensitive.
- `technical_term`: Technical English or domain-specific term appears in Mandarin speech.
- `domain_term`: Specialized Chinese term requires context-aware interpretation.
- `wake_word`: Voice-assistant wake word or command target must be exact.

## Audio Quality

- `background_noise`: Environmental noise competes with speech.
- `background_music`: Music affects clarity or model robustness.
- `call_center_compression`: Telephony compression affects audio quality.
- `call_quality`: Phone quality issue such as clipping or packet loss.
- `low_volume`: Speech is too quiet for confident review.
- `muffled_speech`: Speech is unclear due to microphone position, covering, or distance.
- `overlapping_speech`: Multiple speakers overlap.
- `remote_meeting_lag`: Remote call artifacts affect timing or clarity.
- `truncated_audio`: Recording cuts off before utterance completion.

## Context and Intent

- `ambiguous_intent`: Spoken request is under-specified.
- `time_reference`: Time expression needs context or clarification.
- `multi_turn_context`: Meaning depends on previous or next turn.
- `address`: Address, location, or route detail must be exact.
- `number_format`: Spoken numbers need schema-consistent normalization.
- `commercial_phrase`: Promotional expression requires domain context.

## Severity Guidance

- `none`: No issue.
- `minor`: Usable sample; issue is informative or easy to normalize.
- `moderate`: Issue affects interpretation or consistency but is recoverable.
- `major`: Issue affects action-critical content, speaker turns, or confidence.

When in doubt, choose the tag that explains the review decision most clearly.
