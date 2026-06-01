# Public Dataset Extension

This extension adds a public-data-backed workflow for reviewing Mandarin/Chinese speech clips from Mozilla Common Voice while keeping the repository lightweight and license-conscious.

## Dataset Source

Preferred source:

- Mozilla Common Voice Scripted Speech
- Locale: Chinese (China), `zh-CN`
- Current access path: Mozilla Data Collective
- License: Creative Commons Zero v1.0 Universal, `CC0-1.0`

Common Voice is appropriate for this project because it provides public speech recordings, transcripts, locale metadata, validation metadata, and speaker-provided demographic fields when available.

## What Is Committed

This folder commits only:

- Dataset documentation and license notes
- A selected-case manifest with clip references and local path placeholders
- A JSONL review sample using Common Voice-style fields
- Reproducible download and sampling instructions

Raw Common Voice audio clips are not committed. Keeping audio local avoids bloating the repo and respects Mozilla's preference that dataset access happen through Mozilla Data Collective.

## Files

- `data_dictionary.md`: Field definitions for the public-data review schema.
- `selected_cases_manifest.csv`: A small 15-row manifest template for local Common Voice review.
- `real_audio_review_sample.jsonl`: Starter annotation examples for 15 public-dataset review cases.
- `download_instructions.md`: How to download and prepare a small local sample.
- `license_notes.md`: License and responsible-use notes.

## Responsible Framing

The original `data/sample_audio_annotations.jsonl` file remains a synthetic controlled QA set. This extension adds a public dataset workflow for Common Voice Mandarin/Chinese clips, but the committed JSONL should be treated as a review template until regenerated against local downloaded clips with `src/prepare_common_voice_sample.py`.

This project does not use xAI, Grok, scraped, private, or proprietary data and does not claim production audio model training experience.
