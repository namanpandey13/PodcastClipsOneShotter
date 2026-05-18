# Pipeline Map

This is the detailed map of the local edit system.

## 1. Drop Raw Footage

Put one raw episode file in:

```text
data/inbox/
```

Supported extensions:

- `.mp4`
- `.mov`
- `.m4v`
- `.mp3`
- `.wav`

If you run the pipeline without an argument, it picks the newest supported file in `data/inbox/`.

## 2. Run The Pipeline

```bash
./scripts/run-pipeline.sh
```

Or specify the input:

```bash
./scripts/run-pipeline.sh data/inbox/episode_101_raw.mp4
```

## 3. Extract Audio

Script:

```text
scripts/transcribe.sh
```

It creates:

```text
data/work/<run_id>/audio/audio.wav
```

The audio is mono, 16kHz, and ready for Whisper.

## 4. Transcribe With Whisper

Script:

```text
scripts/transcribe.sh
```

It runs:

```bash
whisper audio.wav --model small --language English --task transcribe --output_format json
```

It creates:

```text
data/work/<run_id>/transcript/audio.json
```

Change the Whisper model in:

```text
config/pipeline.config.json
```

## 5. Detect Candidate Moments

Script:

```text
scripts/detect-moments.py
```

It reads Whisper segments and creates scored windows.

It favors:

- clear claims
- before/after turns
- lessons
- mistakes
- tactical explanations
- short self-contained arcs
- keywords from `config/pipeline.config.json`

It creates:

```text
manifests/<run_id>/moments.json
```

## 6. Cut Source Clips

Script:

```text
scripts/cut-clips.py
```

It uses ffmpeg to:

- cut each selected timestamp range
- normalize to 9:16 vertical output
- pad rather than distort when the source aspect ratio does not match
- encode a clean source clip for Remotion

It creates:

```text
public/runs/<run_id>/clip_001_source.mp4
public/runs/<run_id>/clip_001.props.json
```

The `.props.json` file tells Remotion:

- which source clip to use
- how long the clip is
- what captions to display
- what brand/caption style to use

## 7. Render Burned Captions

Script:

```text
scripts/render-clips.sh
```

It runs Remotion:

```bash
npx remotion render src/index.tsx CaptionedClip data/output/<run_id>/clip_001_captioned.mp4 --props=public/runs/<run_id>/clip_001.props.json
```

It creates:

```text
data/output/<run_id>/clip_001_captioned.mp4
```

## 8. Write Run Summary

Script:

```text
scripts/write-run-summary.py
```

It creates:

```text
manifests/<run_id>/run-summary.md
```

The summary includes:

- input file
- output files
- candidate moments
- scores
- timestamps
- human QA checklist

## 9. Human Review

Watch the clips before publishing.

Check:

- the hook starts fast
- the clip has enough context
- captions are accurate
- no private/off-record material appears
- audio is present
- the title pill is not distracting
- the clip is worth posting

## 10. Optional Cron

Preview the cron entry:

```bash
./scripts/schedule-cron.sh --print
```

Install it:

```bash
./scripts/schedule-cron.sh --install
```

By default it runs at 9:00 every morning and logs to:

```text
logs/cron.log
```
