#!/usr/bin/env bash
set -euo pipefail

echo "This script installs local pipeline dependencies on macOS."
echo "It uses Homebrew, pip3, and npm."
echo

if ! command -v brew >/dev/null 2>&1; then
  echo "Homebrew is missing. Install it first from https://brew.sh/"
  exit 1
fi

brew install ffmpeg

if command -v pip3 >/dev/null 2>&1; then
  pip3 install -U openai-whisper
else
  echo "pip3 is missing. Install Python 3, then rerun this script."
  exit 1
fi

npm install

if [ ! -f profiles/show.json ]; then
  cp profiles/show.template.json profiles/show.json
  echo "Created profiles/show.json from template."
fi

echo
echo "Setup complete. Run ./scripts/check-prereqs.sh next."

