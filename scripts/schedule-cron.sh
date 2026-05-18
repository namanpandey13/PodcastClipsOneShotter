#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONFIG="$ROOT/config/pipeline.config.json"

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

HOUR="$(read_config cron.hour)"
MINUTE="$(read_config cron.minute)"
LOG_FILE="$(read_config cron.log_file)"
ENTRY="$MINUTE $HOUR * * * cd $ROOT && ./scripts/run-pipeline.sh >> $ROOT/$LOG_FILE 2>&1"

case "${1:---print}" in
  --print)
    echo "$ENTRY"
    ;;
  --install)
    echo "Installing cron entry:"
    echo "$ENTRY"
    (crontab -l 2>/dev/null || true; echo "$ENTRY") | crontab -
    echo "Installed. Use crontab -l to verify."
    ;;
  *)
    echo "Usage: ./scripts/schedule-cron.sh --print|--install"
    exit 1
    ;;
esac

