#!/usr/bin/env bash
set -euo pipefail

RUN_ID="$1"
CONFIG="${2:-config/pipeline.config.json}"

if [ ! -d "public/runs/$RUN_ID" ]; then
  echo "Missing public run directory: public/runs/$RUN_ID"
  exit 1
fi

mkdir -p "data/output/$RUN_ID"

CODEC="$(python3 - "$CONFIG" <<'PY'
import json, sys
print(json.load(open(sys.argv[1]))["render"].get("codec", "h264"))
PY
)"

for props in public/runs/"$RUN_ID"/clip_*.props.json; do
  [ -e "$props" ] || {
    echo "No props files found for run $RUN_ID"
    exit 1
  }

  base="$(basename "$props" .props.json)"
  out="data/output/$RUN_ID/${base}_captioned.mp4"

  echo "Rendering $out"
  npx remotion render src/index.tsx CaptionedClip "$out" \
    --props="$props" \
    --codec "$CODEC" \
    --overwrite
done
