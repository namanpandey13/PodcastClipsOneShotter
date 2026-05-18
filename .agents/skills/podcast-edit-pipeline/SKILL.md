---
name: podcast-edit-pipeline
description: Run and maintain a local podcast clipping pipeline using Whisper, ffmpeg, Remotion, manifests, QA checks, and optional cron scheduling.
---

# Podcast Edit Pipeline Skill

Use this skill when the user asks to set up, run, debug, or extend the podcast edit pipeline.

## Core Promise

Raw episode in. Reviewable publish package out.

The pipeline should:

- Transcribe the raw episode locally.
- Identify candidate moments.
- Cut tight vertical clips.
- Burn captions into the rendered files.
- Save manifests and logs.
- Leave final publishing to the human.

## Required First Step

Before running scripts, produce a readiness report.

Inspect:

- `START_HERE.md`
- `config/pipeline.config.json`
- `profiles/show.json` or `profiles/show.template.json`
- `scripts/check-prereqs.sh`
- `scripts/run-pipeline.sh`
- `scripts/transcribe.sh`
- `scripts/detect-moments.py`
- `scripts/cut-clips.py`
- `scripts/render-clips.sh`
- `src/Root.tsx`
- `src/CaptionedClip.tsx`
- `data/inbox/`
- `data/output/`

Report:

- Prerequisites present or missing.
- Input files found.
- Config values that affect output.
- Whether npm dependencies appear installed.
- The exact next command.
- Any risk.

## Run Modes

### DRY_RUN

Use by default.

Allowed:

- Inspect files.
- Check prerequisites.
- Report planned actions.

Not allowed:

- Transcribe.
- Render.
- Install.
- Schedule cron.
- Archive raw footage.

### RENDER_REVIEW

Allowed after user approval.

Allowed:

- Run transcription.
- Generate candidate moments.
- Cut source clips.
- Render captioned clips.
- Write manifests and logs.

Not allowed:

- Publish or upload.
- Delete raw footage.
- Install cron.

### AUTO_RUN

Allowed only after explicit approval.

Allowed:

- Install or update a cron entry.
- Run the normal render workflow on a schedule.

Not allowed:

- Publish or upload.
- Delete raw footage permanently.

## Pipeline Commands

Prerequisite check:

```bash
./scripts/check-prereqs.sh
```

Install local dependencies on macOS:

```bash
./scripts/setup-macos.sh
npm install
```

Run newest inbox file:

```bash
./scripts/run-pipeline.sh
```

Run a specific file:

```bash
./scripts/run-pipeline.sh data/inbox/episode_101_raw.mp4
```

Print cron entry:

```bash
./scripts/schedule-cron.sh --print
```

Install cron entry:

```bash
./scripts/schedule-cron.sh --install
```

## QA Checklist

After a render, verify:

- `manifests/<run_id>/moments.json` exists.
- `public/runs/<run_id>/clip_*_source.mp4` exists.
- `public/runs/<run_id>/clip_*.props.json` exists.
- `data/output/<run_id>/clip_*_captioned.mp4` exists.
- The output file sizes are nonzero.
- Captions are readable.
- Audio is present.
- The clip starts fast.
- No source footage was modified.

## Editing Rules

- Keep scripts inspectable.
- Prefer config values over hard-coded magic numbers.
- Preserve raw files.
- Add logs for every generated output.
- Do not introduce cloud services unless the user asks.
- Do not add publishing automation unless the user asks.

