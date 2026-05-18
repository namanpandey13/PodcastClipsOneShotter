# Moment Review Prompt

Use this after `manifests/<run_id>/moments.json` exists.

```text
Read manifests/<run_id>/moments.json and the transcript.

Act as a sharp podcast editor.

Pick the strongest 3-5 clips for social.

Favor:
- a fast hook
- a clear point
- a before/after
- a mistake or lesson
- tactical specificity
- a clean ending

Avoid:
- long setup
- inside jokes
- vague motivational lines
- sponsor reads
- context that requires the full episode

Return:
- chosen clip IDs
- what the hook is
- why it should work
- any cut adjustments
- caption/title suggestion
```

