[![AegisSeal CI](https://github.com/yarrowmartin3-prog/aegis-seal/actions/workflows/ci.yml/badge.svg)](https://github.com/yarrowmartin3-prog/aegis-seal/actions/workflows/ci.yml)

# AegisSeal — Lightweight Integrity & Governance Auditor

**AegisSeal** is a transparent, offline-first audit and governance framework designed to inspect Linux/Windows baselines in read-only mode, detect configuration drift, and seal audit evidence using Ed25519 signatures and SHA-256 manifests (`fail-closed`).

> **Honest Scope & Limitations:** AegisSeal is a lightweight integrity and governance tool / proof-of-concept. It is **not** a real-time kernel antivirus/EDR and does **not** issue official ISO/SOC 2 certifications.

## 60-Second Demo
```bash
git clone <your-repo-url> aegis-seal
cd aegis-seal
chmod +x run_demo.sh
./run_demo.sh
```

## Key Features (v9.0 Governance Envelope)
- Read-only system collection and baseline comparison
- Append-only JSONL audit chain with rotation and anomaly detection
- Ed25519 detached signatures & SBOM validation (`SEAL_VERIFIED`)
- Fail-closed governance gate with waiver TTL enforcement (`GOV_V9_READY`)
- SARIF 2.1.0 export for CI/CD integration

## Help Wanted
See `CONTRIBUTING.md` for open areas: real Windows target testing, RFC 3161 timestamping, and TPM 2.0 / PKCS#11 integration.

---

# Français
**AegisSeal** est un outil léger d'audit et de gouvernance hors ligne (*fail-closed*) qui inspecte les configurations en lecture seule, détecte les dérives et scelle les preuves via des signatures Ed25519 et des manifestes SHA-256.

> **Limites honnêtes :** AegisSeal est un outil de gouvernance et de preuve d'intégrité. Ce n'est **pas** un antivirus noyau ni une certification ISO/SOC 2 officielle.
