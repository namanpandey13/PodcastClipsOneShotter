# Podcast Edit Pipeline Wizard

Raw episode in. Captioned clips out.

This repo is a local-first podcast and long-form video clipping pipeline built around:

- Whisper for transcription.
- Python heuristics for candidate moment detection.
- ffmpeg for audio/video extraction, trimming, cropping, and encoding.
- Remotion for burned-in captions and platform-ready vertical renders.
- Cron for a scheduled morning run.
- Codex or Claude Code instructions for agent-assisted review and iteration.

The first version is intentionally boring and inspectable. It creates a repeatable edit package without pretending to be a full human editor.

## Quick Start

```bash
./scripts/check-prereqs.sh
./scripts/setup-macos.sh
npm install
cp profiles/show.template.json profiles/show.json
```

Drop one video file into:

```text
data/inbox/
```

Run:

```bash
./scripts/run-pipeline.sh
```

Outputs land in:

```text
data/output/
```

## First Agent Prompt

Paste this into Codex or Claude Code from the project root:

```text
Read START_HERE.md and run the setup wizard.
Operate in DRY_RUN mode first.
Inspect the repo, prerequisites, config, inbox, output folders, Remotion files, and scripts.
Give me the readiness report before running the pipeline.
```

## Safety Principle

The pipeline may cut, render, package, and log. It must not delete raw footage, overwrite source files, publish clips, upload to social platforms, or install scheduled cron jobs without explicit human approval.

