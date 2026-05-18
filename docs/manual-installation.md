# Manual Installation

This guide walks through the local podcast edit pipeline from zero to first render.

## What You Need

- macOS or Linux.
- Python 3.
- Node.js 20 or newer.
- npm.
- ffmpeg and ffprobe.
- OpenAI Whisper installed locally as a command-line tool.
- Enough disk space for raw video, intermediate clips, and rendered output.

## Install On macOS

Run:

```bash
./scripts/setup-macos.sh
```

That script does three things:

- installs `ffmpeg` through Homebrew
- installs `openai-whisper` through `pip3`
- installs npm dependencies

If you prefer manual commands:

```bash
brew install ffmpeg
pip3 install -U openai-whisper
npm install
cp profiles/show.template.json profiles/show.json
```

## Install On Linux

Use your package manager for ffmpeg:

```bash
sudo apt update
sudo apt install ffmpeg python3 python3-pip nodejs npm
pip3 install -U openai-whisper
npm install
cp profiles/show.template.json profiles/show.json
```

If your system package manager installs an old Node version, install a current LTS release from NodeSource, nvm, Volta, or your preferred Node manager.

## Check Setup

Run:

```bash
./scripts/check-prereqs.sh
```

Fix every `MISS` line before rendering.

## Configure The Show

Copy the template:

```bash
cp profiles/show.template.json profiles/show.json
```

Edit:

```text
profiles/show.json
```

Use it for:

- show name
- host name
- website
- voice notes
- do-not-include rules

## Configure The Pipeline

Edit:

```text
config/pipeline.config.json
```

Important settings:

- `whisper.model`: use `tiny`, `base`, `small`, `medium`, or another installed Whisper model.
- `clips.max_clips`: number of candidate clips to render.
- `clips.min_seconds`: minimum clip duration.
- `clips.max_seconds`: maximum clip duration.
- `clips.hook_keywords`: words that increase selection score.
- `render.width`: default `1080`.
- `render.height`: default `1920`.
- `render.caption_bottom_percent`: caption position.
- `cron.hour`: default `9`.
- `cron.minute`: default `0`.

## Add Footage

Drop the raw episode into:

```text
data/inbox/
```

Example:

```text
data/inbox/episode_101_raw.mp4
```

## Run One Episode

Newest input file:

```bash
./scripts/run-pipeline.sh
```

Specific input file:

```bash
./scripts/run-pipeline.sh data/inbox/episode_101_raw.mp4
```

## Find Outputs

Rendered clips:

```text
data/output/<run_id>/
```

Run manifest:

```text
manifests/<run_id>/moments.json
```

Run summary:

```text
manifests/<run_id>/run-summary.md
```

Remotion source clips and props:

```text
public/runs/<run_id>/
```

Logs:

```text
logs/<run_id>.log
```

## Run With Codex

Open Codex from the repo root and paste:

```text
Read START_HERE.md and run the setup wizard.
Operate in DRY_RUN mode first.
Inspect the repo, prerequisites, config, inbox, output folders, Remotion files, and scripts.
Give me the readiness report before running the pipeline.
```

After the readiness report, approve:

```text
Run one RENDER_REVIEW pass on the newest file in data/inbox.
Do not archive the raw file.
Do not install cron.
Do not publish or upload anything.
```

## Run With Claude Code

Open Claude Code from the repo root.

Claude Code should load:

```text
CLAUDE.md
```

Paste:

```text
Read START_HERE.md and run the setup wizard.
Operate in DRY_RUN mode first.
Give me the readiness report before running scripts.
```

## Schedule A 9am Run

Preview:

```bash
./scripts/schedule-cron.sh --print
```

Install:

```bash
./scripts/schedule-cron.sh --install
```

Verify:

```bash
crontab -l
```

## Remove The Cron Job

Run:

```bash
crontab -e
```

Delete the line that calls:

```text
./scripts/run-pipeline.sh
```

## Common Problems

### Whisper Is Missing

Install:

```bash
pip3 install -U openai-whisper
```

If your Python install blocks global package installs, create a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -U openai-whisper
```

Then rerun:

```bash
./scripts/check-prereqs.sh
```

### ffmpeg Is Missing

macOS:

```bash
brew install ffmpeg
```

Ubuntu/Debian:

```bash
sudo apt install ffmpeg
```

### Remotion Command Fails

Run:

```bash
npm install
npm run typecheck
```

### No Clips Are Selected

Edit:

```text
config/pipeline.config.json
```

Lower:

```text
clips.minimum_score
```

or add show-specific words to:

```text
clips.hook_keywords
```

### Captions Are Too Low

Increase:

```text
render.caption_bottom_percent
```

### Captions Are Too Dense

Lower:

```text
render.caption_max_words
```

## Publishing Rule

This repository intentionally does not upload or publish clips. Review the output manually and post with human judgment.
