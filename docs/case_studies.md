# Case Studies

These examples show how reviewer judgment is applied beyond simple word matching.

## Case 1: Clean Standard Mandarin

`MSQA_001` is a clean read-speech sample:

- Original and corrected transcripts match.
- Audio is clean.
- Prosody is neutral and professional.
- Reviewer confidence is high.

Decision: `Accept`

This sample can serve as a high-quality reference case for calibration.

## Case 2: Accent Is Not an Error

`MSQA_003`, `MSQA_004`, and `MSQA_005` include regional Mandarin features:

- Mild southwestern Mandarin
- Southern Mandarin retroflex reduction
- Northern 儿化

The key reviewer task is to distinguish accent variation from transcription error. These samples remain usable because the spoken meaning is recoverable and the accent notes improve training-data diversity.

Decision pattern: `Accept with minor notes`

## Case 3: Noisy Audio With Missing Content

`MSQA_008` contains public-transit noise. The initial transcript misses `A 出口`, which is action-critical because it changes the meeting location.

Decision: `Revise transcript`

The audio is still usable, but the corrected transcript must restore the missing location detail and the sample should be tagged for noisy-speech robustness.

## Case 4: Overlap and Speaker Attribution

`MSQA_009` merges two speakers into one sentence. The corrected transcript separates:

- Speaker A: `这个菜有点辣。`
- Speaker B: `那我们再点一个汤吧。`

Decision: `Needs second review`

The semantic content is clear, but speaker turn attribution matters for dialogue data and should be confirmed.

## Case 5: Prosody Changes Meaning

`MSQA_014` contains a literal praise sentence, but the flattened pitch and elongated stress make the intended meaning sarcastic.

Decision: `Needs second review`

This is not a normal transcript error. It is a pragmatic interpretation issue, so a second reviewer should confirm whether the annotation convention supports marking sarcasm with quotation marks.

## Case 6: Command vs Question

`MSQA_015` shows why punctuation is part of speech QA. The original transcript uses a question mark, but the audio has a falling imperative contour.

Decision: `Revise transcript`

For voice assistant or navigation data, the difference between a question and a command can change downstream behavior.

## Case 7: Homophones and Domain Knowledge

`MSQA_020` contrasts `做市` and `做事`. A general transcription system might prefer the common word `做事`, but the finance context supports `做市`.

Decision: `Accept with minor notes`

This demonstrates why Mandarin speech review needs both tone sensitivity and contextual interpretation.

## Case 8: Truncated Audio

`MSQA_027` cuts off after `回个...`. The reviewer cannot safely infer whether the missing object was `电话`, `消息`, or another word.

Decision: `Needs second review`

The correct response is to mark truncation and ambiguity, not to hallucinate the likely completion.

## Case 9: Bilingual Technical Speech

`MSQA_006`, `MSQA_007`, and `MSQA_029` include Mandarin-English code-switching:

- `review`
- `feature`
- `priority`
- `online quiz`
- `API`
- `timeout`

Decision pattern: `Accept with minor notes`

The main QA issue is consistent formatting and token treatment, not replacing English terms with Chinese paraphrases.
