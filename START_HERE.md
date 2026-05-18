# Start Here

This is the operating manual for the local podcast edit pipeline.

The pipeline turns raw long-form footage into a reviewable package:

- Transcript.
- Candidate clip list.
- Trimmed source clips.
- Burned-caption vertical clips.
- Run manifest.
- QA checklist.
- Optional cron schedule.

It is designed to be run manually, with Codex, or with Claude Code.

## Default Run Mode

Start with:

```text
DRY_RUN
```

Then move to:

```text
RENDER_REVIEW
```

Only use:

```text
AUTO_RUN
```

after you have checked outputs from several episodes.

## What The Agent Must Inspect First

Before running anything, inspect:

- `README.md`
- `START_HERE.md`
- `RUN_THIS_FIRST_PROMPT.txt`
- `AGENTS.md`
- `CLAUDE.md`
- `.agents/skills/podcast-edit-pipeline/SKILL.md`
- `config/pipeline.config.json`
- `profiles/show.template.json`
- `scripts/check-prereqs.sh`
- `scripts/run-pipeline.sh`
- `scripts/transcribe.sh`
- `scripts/detect-moments.py`
- `scripts/cut-clips.py`
- `scripts/render-clips.sh`
- `scripts/schedule-cron.sh`
- `src/Root.tsx`
- `src/CaptionedClip.tsx`
- `docs/manual-installation.md`
- `docs/pipeline-map.md`

## Readiness Report

Before running the pipeline, report:

- Whether `ffmpeg` and `ffprobe` are installed.
- Whether `whisper` is installed.
- Whether Node and npm are installed.
- Whether npm dependencies are installed.
- Whether `profiles/show.json` exists.
- Whether raw video exists in `data/inbox/`.
- Which file would be processed first.
- Whether output folders exist.
- Whether Remotion can render.
- Whether cron is installed or only printable.
- What command will be run next.

## Pipeline Map

```text
data/inbox/raw_episode.mp4
        |
        v
scripts/transcribe.sh
        |
        v
data/work/<run_id>/transcript/audio.json
        |
        v
scripts/detect-moments.py
        |
        v
manifests/<run_id>/moments.json
        |
        v
scripts/cut-clips.py
        |
        v
public/runs/<run_id>/clip_001_source.mp4
public/runs/<run_id>/clip_001.props.json
        |
        v
scripts/render-clips.sh
        |
        v
data/output/<run_id>/clip_001_captioned.mp4
```

## Run Modes

### DRY_RUN

Allowed:

- Check prerequisites.
- Inspect config.
- Find the newest input file.
- Read transcript if it already exists.
- Produce a readiness report.

Not allowed:

- Install dependencies.
- Render clips.
- Write cron.
- Delete or archive raw files.

### RENDER_REVIEW

Allowed:

- Transcribe.
- Detect candidate moments.
- Cut clips.
- Render captioned outputs.
- Write manifests.
- Write logs.

Not allowed:

- Publish clips.
- Upload clips.
- Delete raw files.
- Install cron.

### AUTO_RUN

Allowed only after explicit approval.

Allowed:

- Run the full pipeline on a schedule.
- Move processed raw files to `data/archive/` if configured.

Still not allowed:

- Publish to social platforms.
- Delete source footage permanently.
- Change brand templates or caption style without review.

## First Manual Run

```bash
./scripts/check-prereqs.sh
npm install
cp profiles/show.template.json profiles/show.json
./scripts/run-pipeline.sh
```

## First Cron Preview

```bash
./scripts/schedule-cron.sh --print
```

## First Cron Install

Only after outputs look right:

```bash
./scripts/schedule-cron.sh --install
```

## Final Rule

This pipeline removes production drag. It does not remove taste. The human still reviews the clips before publishing.

