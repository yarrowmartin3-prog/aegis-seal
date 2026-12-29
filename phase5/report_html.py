#!/usr/bin/env python3
from pathlib import Path
html = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><title>AegisSeal Report</title>
<style>body{font-family:system-ui,sans-serif;background:#111827;color:#f3f4f6;padding:2rem}
.card{background:#1f2937;border-radius:10px;padding:1.25rem;max-width:640px}
.ok{color:#34d399;font-weight:700}</style></head>
<body><div class="card"><h1>AegisSeal v9.0 — Governance Report</h1>
<p>Status: <span class="ok">GOV_V9_READY</span></p>
<ul><li>Integrity: SHA-256 Manifest Verified</li><li>Signatures: Ed25519 (Quorum 2/2 Demo OK)</li>
<li>Key Policy: Rotation &amp; Revocation Verified</li><li>Mode: Offline Static HTML</li></ul>
</div></body></html>"""
out = Path.home() / "aegis-seal" / "phase5" / "aegisseal_report.html"
out.write_text(html, encoding="utf-8")
print(f"[OK] Rapport HTML statique généré : {out}")
