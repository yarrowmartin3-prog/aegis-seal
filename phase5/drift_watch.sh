#!/usr/bin/env bash
set -euo pipefail
TARGET="${1:-$HOME/aegis-seal/README.md}"
BASELINE="/tmp/aegisseal_watch.sha256"
if [ ! -f "$BASELINE" ]; then
  sha256sum "$TARGET" > "$BASELINE"
  echo "[OK] Baseline créée : $BASELINE"
  exit 0
fi
sha256sum -c "$BASELINE" && echo "[OK] Aucune dérive détectée" || (echo "[ALERT] DRIFT_DETECTED (fail-closed)" && exit 1)
