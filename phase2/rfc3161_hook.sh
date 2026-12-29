#!/usr/bin/env bash
set -euo pipefail
TARGET="${1:-}"
if [ -z "$TARGET" ] || [ ! -f "$TARGET" ]; then
  echo "Usage: $0 <fichier-a-horodater>"
  exit 1
fi
OUT_TSQ="${TARGET}.tsq"
openssl ts -query -data "$TARGET" -no_nonce -sha256 -cert -out "$OUT_TSQ"
echo "[OK] Requête RFC 3161 générée : $OUT_TSQ"
echo "Pour envoyer à une TSA publique (ex. FreeTSA) :"
echo "  curl -H \"Content-Type: application/timestamp-query\" --data-binary @${OUT_TSQ} https://freetsa.org/tsr > ${TARGET}.tsr"
