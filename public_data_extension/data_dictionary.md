# Public Data Review Data Dictionary

The public dataset extension uses Common Voice-style fields plus reviewer QA fields.

## Source Fields

- `source_dataset`: Public dataset name and locale.
- `source_license`: Dataset license. For Common Voice Chinese (China), use `CC0-1.0`.
- `clip_id_or_local_path`: Clip filename or local relative path, such as `clips/common_voice_zh-CN_00000001.mp3`.
- `locale`: Common Voice locale, usually `zh-CN` for Chinese (China).
- `speaker_metadata_if_available`: Speaker metadata available in the TSV, such as age, gender, accent, variant, or `not provided`.
- `original_sentence`: Sentence text from Common Voice metadata.

## Review Fields

- `normalized_transcript`: Reviewer-normalized transcript. This may match the original sentence or apply spacing, punctuation, numeral, or text-normalization conventions.
- `transcript_review_notes`: Notes about transcript fidelity, text normalization, punctuation, named entities, or potential mismatch.
- `pronunciation_review_notes`: Notes about articulation, tone clarity, mispronunciation, or intelligibility.
- `prosody_review_notes`: Notes about intonation, rhythm, stress, emotion, pauses, or read-speech naturalness.
- `accent_or_variation_notes`: Accent, dialect, or Mandarin variation observations.
- `audio_quality_notes`: Notes about volume, clipping, compression, reverberation, masking, or microphone quality.
- `noise_or_recording_condition`: Short category for the acoustic setting.
- `reviewer_confidence`: Reviewer confidence from 0 to 1.
- `final_quality_score`: Overall quality from 1 to 5.
- `reviewer_decision`: One of `Accept`, `Accept with minor notes`, `Revise transcript`, `Needs second review`, or `Reject audio sample`.
- `recommended_action`: Concrete QA action for the sample.
- `audio_review_status`: `completed_local_review` when local playback has been documented, or `metadata_only_starter_review` when the committed record is a starter review.
- `local_audio_played`: Boolean indicating whether the reviewer documented local playback for this case.
- `listening_review_summary`: Short summary of what the reviewer heard, or a note that playback is still required.
- `review_limitations`: Responsible-use note explaining what remains unverified, especially when raw audio is not committed.

## Notes

Common Voice TSV fields can vary by release. The sampler script preserves the most useful available fields and uses `not provided` when a field is absent.
