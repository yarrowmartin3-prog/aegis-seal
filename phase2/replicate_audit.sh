#!/usr/bin/env bash
set -euo pipefail
SRC="${1:-}"
DST="${2:-}"
if [ -z "$SRC" ] || [ -z "$DST" ] || [ ! -f "$SRC" ]; then
  echo "Usage: $0 <lia_audit.jsonl> <destination_append_only.jsonl>"
  exit 1
fi
mkdir -p "$(dirname "$DST")"
cat "$SRC" >> "$DST"
sha256sum "$DST" > "${DST}.sha256"
echo "[OK] Append-only replicated: $SRC -> $DST"
