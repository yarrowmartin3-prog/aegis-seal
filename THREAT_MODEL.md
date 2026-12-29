# AegisSeal — Threat Model & Standards Mapping

## 1. Security Objectives
- **Integrity:** Detect unauthorized modifications to monitored files, manifests, or audit logs.
- **Fail-Closed:** Refuse to validate if a signature is missing, corrupted, expired, or revoked.
- **Non-Repudiation (Roadmap):** Support 4-eyes quorum (`--quorum 2`), RFC 3161 TSA, and hardware signers.

## 2. Out of Scope (Honest Limitations)
- Real-time kernel/EDR malware blocking.
- Compromised root/kernel on the audited host during local collection.
- Official third-party certifications (ISO 27001, SOC 2).

## 3. Standards Mapping (Indicative)
| Control Area | ISO/IEC 27001:2022 | NIST CSF 2.0 | AegisSeal Mechanism |
| :--- | :--- | :--- | :--- |
| Configuration Integrity | A.8.9 | PR.PS-01 | SHA-256 manifest + baseline diff |
| Logging & Traceability | A.8.15 | DE.CM-01 | Append-only JSONL audit chain |
| Cryptographic Verification | A.8.24 | PR.DS-01 | Ed25519 detached signatures |
| Exception / Waiver TTL | A.5.12 | GV.RM-01 | Expiring waiver ledger (fail-closed) |
