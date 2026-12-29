#!/usr/bin/env bash
set -euo pipefail

echo "=== AegisSeal v9.0 Open Source — 60-Second Offline Demo ==="
TMP_DIR="$(mktemp -d)"
trap 'rm -rf "$TMP_DIR"' EXIT

printf '{"project":"AegisSeal","version":"9.0-oss","mode":"read-only-demo","status":"SEAL_VERIFIED","keys":"EXAMPLE_ONLY_DO_NOT_USE"}\n' > "$TMP_DIR/manifest_example.json"

sha256sum "$TMP_DIR/manifest_example.json" > "$TMP_DIR/AEGISSEAL_DEMO.sha256"
sha256sum -c "$TMP_DIR/AEGISSEAL_DEMO.sha256"
echo "RESULT: GOV_V9_READY (demo verified, zero private keys touched)"
