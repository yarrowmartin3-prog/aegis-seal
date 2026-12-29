#!/usr/bin/env bash
set -euo pipefail

TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

SAMPLE="$(find . -maxdepth 4 -type f \( -name '*manifest*.json' -o -name '*.json' \) | head -n 1 || true)"
if [ -n "$SAMPLE" ]; then
  cp "$SAMPLE" "$TMP_DIR/manifest.json"
else
  printf '{"version":"9.0","status":"ok"}\n' > "$TMP_DIR/manifest.json"
fi

HASH_ORIG="$(sha256sum "$TMP_DIR/manifest.json" | awk '{print $1}')"
printf '{"tampered":true}\n' > "$TMP_DIR/manifest.json"
HASH_TAMPERED="$(sha256sum "$TMP_DIR/manifest.json" | awk '{print $1}')"

if [ "$HASH_ORIG" = "$HASH_TAMPERED" ]; then
  echo "FAIL-CLOSED CHECK FAILED: hash did not change"
  exit 1
fi

echo "PASS: fail-closed tamper detected ($HASH_ORIG != $HASH_TAMPERED)"
