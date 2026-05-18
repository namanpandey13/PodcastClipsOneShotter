# Codex Instructions

This repository is a local podcast edit pipeline.

Codex must treat it as production tooling for media files. Be careful with source footage.

## Read First

Before changing or running anything, read:

- `START_HERE.md`
- `.agents/skills/podcast-edit-pipeline/SKILL.md`
- `config/pipeline.config.json`
- `docs/pipeline-map.md`
- `docs/manual-installation.md`

## Default Mode

Default to `DRY_RUN`.

Do not run the full pipeline, install dependencies, schedule cron, archive source media, delete files, or publish/upload outputs without explicit approval.

## Files To Protect

Never delete or overwrite:

- `data/inbox/*`
- `data/archive/*`
- user-provided source footage
- user-provided brand assets
- manually edited manifests

## Expected Workflow

1. Inspect setup.
2. Report readiness.
3. Ask before dependency installation.
4. Ask before rendering.
5. Ask before cron installation.
6. Run one episode first.
7. Verify outputs.
8. Summarize generated files and next review steps.

## Verification

After script changes, run:

```bash
python3 -m py_compile scripts/detect-moments.py scripts/cut-clips.py
```

If dependencies are installed, also run:

```bash
npm run typecheck
```

## Media QA

For rendered clips, check:

- Video exists and has nonzero size.
- Duration is expected.
- Audio is present.
- Captions appear in the safe lower-third area.
- Captions do not cover faces when avoidable.
- Output aspect ratio is 9:16 by default.
- No raw files were modified.

