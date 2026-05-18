#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

CONFIG="config/pipeline.config.json"

if [ ! -f "$CONFIG" ]; then
  echo "Missing config: $CONFIG"
  exit 1
fi

pick_input() {
  python3 - <<'PY'
from pathlib import Path
patterns = ["*.mp4", "*.mov", "*.m4v", "*.mp3", "*.wav"]
files = []
for pattern in patterns:
    files.extend(Path("data/inbox").glob(pattern))
files = [p for p in files if p.is_file()]
if not files:
    raise SystemExit(2)
files.sort(key=lambda p: p.stat().st_mtime, reverse=True)
print(files[0])
PY
}

INPUT="${1:-}"
if [ -z "$INPUT" ]; then
  if ! INPUT="$(pick_input)"; then
    echo "No input media found in data/inbox/"
    exit 1
  fi
fi

if [ ! -f "$INPUT" ]; then
  echo "Input file does not exist: $INPUT"
  exit 1
fi

RUN_ID="$(date +"%Y%m%d-%H%M%S")"
WORK_DIR="data/work/$RUN_ID"
MANIFEST_DIR="manifests/$RUN_ID"
OUTPUT_DIR="data/output/$RUN_ID"
PUBLIC_DIR="public/runs/$RUN_ID"
LOG_FILE="logs/$RUN_ID.log"

mkdir -p "$WORK_DIR" "$MANIFEST_DIR" "$OUTPUT_DIR" "$PUBLIC_DIR" logs

echo "Run ID: $RUN_ID" | tee "$LOG_FILE"
echo "Input: $INPUT" | tee -a "$LOG_FILE"

./scripts/transcribe.sh "$INPUT" "$WORK_DIR" "$CONFIG" | tee -a "$LOG_FILE"

TRANSCRIPT_JSON="$(cat "$WORK_DIR/transcript_path.txt")"

python3 scripts/detect-moments.py \
  --transcript "$TRANSCRIPT_JSON" \
  --config "$CONFIG" \
  --out "$MANIFEST_DIR/moments.json" | tee -a "$LOG_FILE"

python3 scripts/cut-clips.py \
  --input "$INPUT" \
  --moments "$MANIFEST_DIR/moments.json" \
  --config "$CONFIG" \
  --run-id "$RUN_ID" | tee -a "$LOG_FILE"

./scripts/render-clips.sh "$RUN_ID" "$CONFIG" | tee -a "$LOG_FILE"

python3 scripts/write-run-summary.py \
  --run-id "$RUN_ID" \
  --input "$INPUT" \
  --config "$CONFIG" \
  --moments "$MANIFEST_DIR/moments.json" \
  --out "$MANIFEST_DIR/run-summary.md" | tee -a "$LOG_FILE"

echo
echo "Done."
echo "Manifest: $MANIFEST_DIR/moments.json"
echo "Summary: $MANIFEST_DIR/run-summary.md"
echo "Output: $OUTPUT_DIR"

