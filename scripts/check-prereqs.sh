#!/usr/bin/env bash
set -euo pipefail

missing=0

check_cmd() {
  local name="$1"
  local hint="$2"

  if command -v "$name" >/dev/null 2>&1; then
    printf "OK   %s -> %s\n" "$name" "$(command -v "$name")"
  else
    printf "MISS %s -> %s\n" "$name" "$hint"
    missing=1
  fi
}

check_cmd ffmpeg "Install with Homebrew: brew install ffmpeg"
check_cmd ffprobe "Installed with ffmpeg"
check_cmd python3 "Install Python 3"
check_cmd node "Install Node.js 20+"
check_cmd npm "Install npm with Node.js"
check_cmd whisper "Install with: pip3 install -U openai-whisper"

if [ -d node_modules ]; then
  printf "OK   node_modules -> present\n"
else
  printf "MISS node_modules -> run: npm install\n"
  missing=1
fi

if [ -f profiles/show.json ]; then
  printf "OK   profiles/show.json -> present\n"
else
  printf "MISS profiles/show.json -> run: cp profiles/show.template.json profiles/show.json\n"
  missing=1
fi

if find data/inbox -maxdepth 1 -type f \( -name "*.mp4" -o -name "*.mov" -o -name "*.m4v" -o -name "*.mp3" -o -name "*.wav" \) | grep -q .; then
  printf "OK   data/inbox -> media file found\n"
else
  printf "MISS data/inbox -> drop a raw episode file into data/inbox/\n"
  missing=1
fi

if [ "$missing" -eq 0 ]; then
  printf "\nReady for a render review run.\n"
else
  printf "\nSetup is incomplete. Fix the MISS lines above before rendering.\n"
fi

exit "$missing"
