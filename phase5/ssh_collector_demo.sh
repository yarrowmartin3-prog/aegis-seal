#!/usr/bin/env bash
set -euo pipefail
HOST="${1:-user@example-host}"
echo "=== AegisSeal Agentless SSH Read-Only Command ==="
echo "ssh -o BatchMode=yes -o StrictHostKeyChecking=yes -o ConnectTimeout=5 ${HOST} 'uname -a && ss -tulnp 2>/dev/null || true'"
echo "[OK] Commande prête (aucune connexion réseau lancée en mode démo)"
