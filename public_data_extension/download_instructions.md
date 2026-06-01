# Download Instructions

This project is designed to work with a small local subset of Mozilla Common Voice Chinese (China), `zh-CN`.

## Recommended Source

Use Mozilla Data Collective:

<https://mozilladatacollective.com/>

Search for:

`Common Voice Scripted Speech Chinese (China) zh-CN`

Download the dataset archive for the desired release. The release page documents the license as `CC0-1.0`.

## Expected Local Files

After extracting the archive, you should have files similar to:

```text
cv-corpus-*/zh-CN/
  validated.tsv
  clips/
    common_voice_zh-CN_*.mp3
```

Depending on the release, the locale folder or archive layout may differ slightly. The sampler script accepts either:

- A path to `validated.tsv`
- A path to the `clips/` folder when a sibling `validated.tsv` exists
- A path to a locale folder containing `validated.tsv`
- A path to a broader extracted corpus folder where `validated.tsv` can be found

## Generate A Small Local Sample

From the repository root:

```bash
python3 src/prepare_common_voice_sample.py /path/to/cv-corpus-*/zh-CN --sample-size 15
```

Or pass the TSV directly:

```bash
python3 src/prepare_common_voice_sample.py /path/to/validated.tsv --sample-size 15
```

By default, the script does not copy audio into this repository. It writes:

- `public_data_extension/selected_cases_manifest.csv`
- `public_data_extension/real_audio_review_sample.jsonl`

The manifest references local clip paths so reviewers can play clips from the downloaded dataset on their own machine.

## Optional Audio Playback In Streamlit

If `clip_id_or_local_path` points to an existing local audio file, `streamlit_app.py` will show an audio player for the public dataset case. If the file is not present, the dashboard explains that audio is not committed and should be downloaded locally.

## Hugging Face Note

Some older Common Voice mirrors exist on Hugging Face. For current, license-clean access, prefer Mozilla Data Collective, because Mozilla documentation indicates Common Voice datasets are now distributed through MDC.

## Do Not Commit Raw Audio

Avoid committing raw Common Voice clips unless you have reviewed the current license and redistribution guidance. This portfolio repo intentionally keeps only lightweight metadata and review artifacts.
