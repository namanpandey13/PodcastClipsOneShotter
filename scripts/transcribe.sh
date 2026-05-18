#!/usr/bin/env bash
set -euo pipefail

INPUT="$1"
WORK_DIR="$2"
CONFIG="$3"

mkdir -p "$WORK_DIR/audio" "$WORK_DIR/transcript"

read_config() {
  local expr="$1"
  python3 - "$CONFIG" "$expr" <<'PY'
import json
import sys

path, expr = sys.argv[1], sys.argv[2]
data = json.load(open(path))
value = data
for part in expr.split("."):
    value = value[part]
print(value)
PY
}

MODEL="$(read_config whisper.model)"
LANGUAGE="$(read_config whisper.language)"
TASK="$(read_config whisper.task)"
AUDIO="$WORK_DIR/audio/audio.wav"

echo "Extracting mono 16kHz audio..."
ffmpeg -y -i "$INPUT" -vn -ac 1 -ar 16000 "$AUDIO" >/dev/null 2>&1

echo "Running Whisper model: $MODEL"
whisper "$AUDIO" \
  --model "$MODEL" \
  --language "$LANGUAGE" \
  --task "$TASK" \
  --output_format json \
  --output_dir "$WORK_DIR/transcript"

TRANSCRIPT_JSON="$WORK_DIR/transcript/audio.json"

if [ ! -f "$TRANSCRIPT_JSON" ]; then
  echo "Whisper did not produce expected file: $TRANSCRIPT_JSON"
  exit 1
fi

printf "%s" "$TRANSCRIPT_JSON" > "$WORK_DIR/transcript_path.txt"
echo "Transcript: $TRANSCRIPT_JSON"

